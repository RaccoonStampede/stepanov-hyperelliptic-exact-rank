#!/usr/bin/env python3
"""
Self-contained multi-prime Stepanov box verification bundle (Genus 2-7).
Exact finite-field arithmetic over F_p via python-flint nmod_mat.rank() (zero floats).
Matches PREREG.md (SHA-256 a988769025d636e0e742bd2566c26b32e2d93375251c8c1f03e5e18cba0f8d6f).
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import os
import random
import sys
import time
from pathlib import Path

import flint
import numpy as np

EXPECTED_SOLVER_SHA = "b705b8cfca0305f29b4b20a509637df5b494f5e1abe1ac9a58720f37541b1fa4"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_frozen_solver(bundle_dir: Path):
    solver_path = bundle_dir / "stepanov.FROZEN-COPY.py"
    actual = sha256_file(solver_path)
    if actual != EXPECTED_SOLVER_SHA:
        raise RuntimeError(
            f"Frozen solver SHA-256 mismatch: got {actual}, expected {EXPECTED_SOLVER_SHA}"
        )
    spec = importlib.util.spec_from_file_location("stepanov_frozen", str(solver_path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def gen_rank(g: int, m: int, J: int, K: int) -> int:
    return m * (J + K) + (g - 1) * m * (m - 1) // 2 + g * (m // 2) - (m + 1) // 2


def safe_K(g: int, m: int, J: int) -> int:
    base = m * J + (g - 1) * m * (m - 1) // 2 + g * (m // 2) - (m + 1) // 2
    slack = 2 * J - m
    assert slack >= 1, f"Non-positive slack {slack} for m={m}, J={J}"
    K = max(2 * m * J + 6, (base + 4 + slack - 1) // slack)
    cap = 2 * J * K
    gn = gen_rank(g, m, J, K)
    assert cap - gn >= 4, f"cap-gen={cap-gn} < 4 for g={g}, m={m}, J={J}, K={K}"
    return K


def is_squarefree(coeffs, p: int) -> bool:
    poly = flint.nmod_poly([int(c) % p for c in coeffs], p)
    if poly.degree() < 1:
        return False
    return poly.gcd(poly.derivative()).degree() == 0


def make_generic_1(g: int, p: int):
    d = 2 * g + 1
    rng = random.Random(1000 * g + p)
    while True:
        coeffs = [rng.randrange(p) for _ in range(d)] + [1]
        if any(coeffs[1:d]) and is_squarefree(coeffs, p):
            return coeffs


def make_shifted_power(d: int, shift: int, const: int, p: int):
    poly = flint.nmod_poly([1], p)
    lin = flint.nmod_poly([(-shift) % p, 1], p)
    for _ in range(d):
        poly = poly * lin
    coeffs = [int(poly[i]) for i in range(d + 1)]
    coeffs[0] = (coeffs[0] + const) % p
    return coeffs


def flint_rank(M: np.ndarray, p: int) -> int:
    return int(flint.nmod_mat(M.tolist(), p).rank())


def flint_prefix_ranks(M: np.ndarray, offs: np.ndarray, p: int):
    ranks = []
    for k in range(len(offs) - 1):
        sub = M[: int(offs[k + 1])]
        ranks.append(int(flint.nmod_mat(sub.tolist(), p).rank()))
    return ranks


def build_plan():
    plan = []

    def add_std_curves(suite, p, g, m, s, compute_prefix=False):
        d = 2 * g + 1
        J = (m + 1) // 2 + s if (m % 2 == 1) else (m // 2 + 1 + s)
        mu_c = [1] + [0] * (d - 1) + [1]
        gen_c = make_generic_1(g, p)
        ctrl_c = [1, 1] + [0] * (d - 2) + [1]
        for label, coeffs, r_val in [
            ("mu_x^d+1", mu_c, d),
            ("generic_1", gen_c, 0),
            ("control_x^d+x+1", ctrl_c, 0),
        ]:
            pred = max(0, m - J) * max(0, r_val - J) if r_val > 0 else 0
            plan.append({
                "suite": suite,
                "p": p,
                "g": g,
                "d": d,
                "m": m,
                "s": s,
                "J": J,
                "curve": label,
                "coeffs": coeffs,
                "r_vanish": r_val,
                "pred_shortfall": pred,
                "compute_prefix": compute_prefix,
            })

    # Suite 1: Prime 157 reproduction, Genus 2-7 grid (162 cells)
    for g in [2, 3, 4, 5, 6, 7]:
        for m in [3, 5, 7]:
            for s in [0, 1, 2]:
                add_std_curves("suite1_p157_grid", 157, g, m, s, compute_prefix=False)

    # Suite 2: Prime 157 reproduction, Genus 3 & 4 deep shortfall ladders (108 cells)
    for m in [3, 5, 7]:
        for s in [0, 1, 2, 3]:
            add_std_curves("suite2_p157_ladders", 157, 3, m, s, compute_prefix=True)
    for m in [3, 5, 7, 9]:
        for s in [0, 1, 2, 3, 4, 5]:
            add_std_curves("suite2_p157_ladders", 157, 4, m, s, compute_prefix=True)

    # Suite 3A: Untouched blind primes 163, 173, 191, Genus 2-7 grid (486 cells)
    for p in [163, 173, 191]:
        for g in [2, 3, 4, 5, 6, 7]:
            for m in [3, 5, 7]:
                for s in [0, 1, 2]:
                    add_std_curves("suite3a_blind_grid", p, g, m, s, compute_prefix=False)

    # Suite 3B: Untouched blind primes 163, 173, 191, Genus 4 m=9 ladder (54 cells)
    for p in [163, 173, 191]:
        for s in [0, 1, 2, 3, 4, 5]:
            add_std_curves("suite3b_blind_g4m9", p, 4, 9, s, compute_prefix=True)

    # Suite 4: Proof-predicted generalized families on blind primes 163, 173, 191 (105 cells)
    for p in [163, 173, 191]:
        g, d, m = 4, 9, 9
        curves = [
            ("vanish_r4", [1, 0, 0, 0, 1, 0, 0, 0, 0, 1], 4),
            ("vanish_r5", [1, 0, 0, 0, 0, 1, 0, 0, 0, 1], 5),
            ("vanish_r6", [1, 0, 0, 0, 0, 0, 1, 0, 0, 1], 6),
            ("vanish_r7", [1, 0, 0, 0, 0, 0, 0, 1, 0, 1], 7),
            ("vanish_r8", [1, 0, 0, 0, 0, 0, 0, 0, 1, 1], 8),
            ("shifted_x-5", make_shifted_power(9, 5, 1, p), 9),
            ("const_c7", [7, 0, 0, 0, 0, 0, 0, 0, 0, 1], 9),
        ]
        for label, coeffs, r_val in curves:
            for s in [0, 1, 2, 3, 4]:
                J = 5 + s
                pred = max(0, m - J) * max(0, r_val - J)
                plan.append({
                    "suite": "suite4_blind_generalized",
                    "p": p,
                    "g": g,
                    "d": d,
                    "m": m,
                    "s": s,
                    "J": J,
                    "curve": label,
                    "coeffs": coeffs,
                    "r_vanish": r_val,
                    "pred_shortfall": pred,
                    "compute_prefix": False,
                })

    # Suite 5A: Even-m blind-prime check on p=163 (24 cells)
    for g in [2, 3, 4]:
        d = 2 * g + 1
        mu_c = [1] + [0] * (d - 1) + [1]
        ctrl_c = [1, 1] + [0] * (d - 2) + [1]
        for m in [4, 6]:
            for s in [0, 1]:
                J = m // 2 + 1 + s
                for label, coeffs, r_val in [("mu_x^d+1", mu_c, d), ("control_x^d+x+1", ctrl_c, 0)]:
                    pred = max(0, m - J) * max(0, r_val - J) if r_val > 0 else 0
                    plan.append({
                        "suite": "suite5a_blind_even_m",
                        "p": 163,
                        "g": g,
                        "d": d,
                        "m": m,
                        "s": s,
                        "J": J,
                        "curve": label,
                        "coeffs": coeffs,
                        "r_vanish": r_val,
                        "pred_shortfall": pred,
                        "compute_prefix": False,
                    })

    # Suite 5B: Small-prime / bad-characteristic boundary stress test (128 cells)
    for p in [13, 19, 29, 41]:
        for g in [2, 3, 4, 6]:
            d = 2 * g + 1
            mu_c = [1] + [0] * (d - 1) + [1]
            ctrl_c = [1, 1] + [0] * (d - 2) + [1]
            for m in [3, 5]:
                for s in [0, 1]:
                    J = (m + 1) // 2 + s
                    for label, coeffs, r_val in [("mu_x^d+1", mu_c, d), ("control_x^d+x+1", ctrl_c, 0)]:
                        pred = max(0, m - J) * max(0, r_val - J) if r_val > 0 else 0
                        plan.append({
                            "suite": "suite5b_small_prime_boundary",
                            "p": p,
                            "g": g,
                            "d": d,
                            "m": m,
                            "s": s,
                            "J": J,
                            "curve": label,
                            "coeffs": coeffs,
                            "r_vanish": r_val,
                            "pred_shortfall": pred,
                            "compute_prefix": False,
                        })

    assert len(plan) == 1067, f"Expected 1067 planned cells, got {len(plan)}"
    return plan


def main():
    parser = argparse.ArgumentParser(description="Run Genus 2-7 Stepanov multi-prime verification bundle.")
    parser.add_argument("--bundle-dir", default=str(Path(__file__).resolve().parent))
    args = parser.parse_args()
    bundle_dir = Path(args.bundle_dir)
    results_dir = bundle_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    st = load_frozen_solver(bundle_dir)
    plan = build_plan()
    t0 = time.time()

    records = []
    # Cache identical (p, tuple(coeffs), m, J, K) computations when suites overlap (e.g. Suite 1 & 2 on p=157)
    rank_cache = {}
    prefix_cache = {}

    for idx, item in enumerate(plan):
        p = item["p"]
        g = item["g"]
        d = item["d"]
        m = item["m"]
        s = item["s"]
        J = item["J"]
        coeffs = item["coeffs"]
        K = safe_K(g, m, J)
        cap = 2 * J * K
        gn = gen_rank(g, m, J, K)
        cap_minus_gen = cap - gn
        sqf = is_squarefree(coeffs, p)

        rec = {
            "cell_id": idx,
            "suite": item["suite"],
            "p": p,
            "g": g,
            "d": d,
            "m": m,
            "s": s,
            "J": J,
            "K": K,
            "slack": 2 * J - m,
            "K_lt_p": K < p,
            "curve": item["curve"],
            "coeffs": coeffs,
            "r_vanish": item["r_vanish"],
            "squarefree": sqf,
            "cap": cap,
            "gen": gn,
            "cap_minus_gen": cap_minus_gen,
            "pred_shortfall": item["pred_shortfall"],
        }

        if not sqf:
            rec["status"] = "SKIPPED_NOT_SQUAREFREE"
            rec["rank"] = None
            rec["shortfall"] = None
            rec["lower_bound_ok"] = None
            rec["exact_match"] = None
            rec["prefix_ranks"] = None
        else:
            key = (p, tuple(coeffs), m, J, K)
            if key not in rank_cache:
                M, offs, _, _ = st.matrix(p, coeffs, m, J=J, K=K)
                rk = flint_rank(M, p)
                rank_cache[key] = rk
                if item["compute_prefix"]:
                    prefix_cache[key] = flint_prefix_ranks(M, offs, p)
            elif item["compute_prefix"] and key not in prefix_cache:
                M, offs, _, _ = st.matrix(p, coeffs, m, J=J, K=K)
                prefix_cache[key] = flint_prefix_ranks(M, offs, p)

            rk = rank_cache[key]
            sf = gn - rk
            lb_ok = sf >= item["pred_shortfall"]
            ex_ok = sf == item["pred_shortfall"]
            rec["status"] = "PASS" if ex_ok else "MISS"
            rec["rank"] = rk
            rec["shortfall"] = sf
            rec["lower_bound_ok"] = lb_ok
            rec["exact_match"] = ex_ok
            rec["prefix_ranks"] = prefix_cache.get(key) if item["compute_prefix"] else None

        records.append(rec)
        if (idx + 1) % 150 == 0 or (idx + 1) == len(plan):
            elapsed = time.time() - t0
            print(f"[{idx+1:4d}/{len(plan)}] elapsed={elapsed:6.1f}s last={item['suite']} p={p} g={g} m={m} J={J} {item['curve']} status={rec['status']} sf={rec['shortfall']} pred={rec['pred_shortfall']}", flush=True)

    elapsed_total = round(time.time() - t0, 2)

    # Summarize per suite and overall
    suites = {}
    for r in records:
        su = r["suite"]
        st_d = suites.setdefault(su, {
            "total": 0, "squarefree": 0, "skipped_not_squarefree": 0,
            "lower_bound_pass": 0, "lower_bound_fail": 0,
            "exact_pass": 0, "exact_miss": 0,
            "min_cap_minus_gen": 10**9,
            "misses": [],
            "skipped": [],
        })
        st_d["total"] += 1
        st_d["min_cap_minus_gen"] = min(st_d["min_cap_minus_gen"], r["cap_minus_gen"])
        if not r["squarefree"]:
            st_d["skipped_not_squarefree"] += 1
            st_d["skipped"].append({
                "p": r["p"], "g": r["g"], "m": r["m"], "J": r["J"], "curve": r["curve"]
            })
        else:
            st_d["squarefree"] += 1
            if r["lower_bound_ok"]:
                st_d["lower_bound_pass"] += 1
            else:
                st_d["lower_bound_fail"] += 1
            if r["exact_match"]:
                st_d["exact_pass"] += 1
            else:
                st_d["exact_miss"] += 1
                st_d["misses"].append({
                    "p": r["p"], "g": r["g"], "m": r["m"], "J": r["J"], "K": r["K"],
                    "K_lt_p": r["K_lt_p"], "curve": r["curve"],
                    "shortfall": r["shortfall"], "pred_shortfall": r["pred_shortfall"],
                })

    summary = {
        "bundle_version": "2026-12-23",
        "solver_sha256": EXPECTED_SOLVER_SHA,
        "numpy_version": np.__version__,
        "flint_version": flint.__version__,
        "python_version": sys.version.split()[0],
        "total_cells": len(records),
        "runtime_seconds": elapsed_total,
        "suites": suites,
    }

    with (results_dir / "cells.json").open("w") as f:
        json.dump(records, f, indent=2)

    with (results_dir / "summary.json").open("w") as f:
        json.dump(summary, f, indent=2)

    csv_fields = [
        "cell_id", "suite", "p", "g", "d", "m", "s", "J", "K", "slack", "K_lt_p",
        "curve", "r_vanish", "squarefree", "cap", "gen", "cap_minus_gen",
        "pred_shortfall", "rank", "shortfall", "lower_bound_ok", "exact_match", "status"
    ]
    with (results_dir / "cells.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in records:
            w.writerow({k: r[k] for k in csv_fields})

    print(f"DONE: {len(records)} cells in {elapsed_total}s", flush=True)


if __name__ == "__main__":
    main()

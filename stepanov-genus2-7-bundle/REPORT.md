# REPORT — Multi-Prime Stepanov Box Verification Bundle (Genus 2–7)

Date: 2026-12-23 (CST)
Status: **CANDIDATE** until David locks.
Nature of evidence: **Exact finite-field algebra over $\mathbb{F}_p$** (zero floating-point operations, exact `python-flint` `nmod_mat.rank()`). **Not lab/physical evidence.**

## 1. Executive Summary
- **Bundle:** `/workspace/working-set/explore/stepanov-genus2-7-bundle-2026-12-23/`
- **Frozen Preregistration:** `PREREG.md` (SHA-256 `a988769025d636e0e742bd2566c26b32e2d93375251c8c1f03e5e18cba0f8d6f`, frozen `2026-12-23T17:54:15-06:00`, `chmod 444`)
- **Frozen Solver:** `stepanov.FROZEN-COPY.py` (SHA-256 `b705b8cfca0305f29b4b20a509637df5b494f5e1abe1ac9a58720f37541b1fa4`)
- **Total cells executed:** **1,067** across **8 primes** (`p = 157` reproduction; untouched blind primes `p = 163, 173, 191`; small-prime boundary primes `p = 13, 19, 29, 41`) in `669.25 s` under `ulimit -v 3000000`.
- **Column-cap safety:** `min(cap - gen) = 4` across all 1,067 cells (0 artificial column-cap binds).
- **Proved Algebraic Lower Bound (`shortfall >= pred_shortfall`):** **1,063 / 1,063** squarefree cells PASS (**100.0%, 0 violations**). 4 cells skipped as `SKIPPED_NOT_SQUAREFREE` (`p = 13, g = 6, mu_x^13+1`, where `p | d`).

## 2. Suite-by-Suite Pass/Fail Summary

| Suite | Primes (Blindness) | Planned | Squarefree | Skipped | Lower Bound OK | Exact Match | Exact Misses |
|---|---|---:|---:|---:|---:|---:|---:|
| **Suite 1** — Genus 2–7 Grid | `157` (reproduction) | 162 | 162 | 0 | **162 / 162** | **162 / 162** | 0 |
| **Suite 2** — Genus 3 & 4 Deep Ladders | `157` (reproduction) | 108 | 108 | 0 | **108 / 108** | **108 / 108** | 0 |
| **Suite 3A** — Genus 2–7 Blind Grid | `163, 173, 191` (**blind**) | 486 | 486 | 0 | **486 / 486** | **483 / 486** | **3** (all `p=173`, `s=0`, `sf=1`) |
| **Suite 3B** — Genus 4 `m=9` Ladder `16-9-4-1-0` | `163, 173, 191` (**blind**) | 54 | 54 | 0 | **54 / 54** | **54 / 54** | 0 |
| **Suite 4** — Proof-Predicted Families | `163, 173, 191` (**blind**) | 105 | 105 | 0 | **105 / 105** | **105 / 105** | 0 |
| **Suite 5A** — Even `m = 4, 6` | `163` (**blind**) | 24 | 24 | 0 | **24 / 24** | **24 / 24** | 0 |
| **Suite 5B** — Small-Prime Boundary | `13, 19, 29, 41` (boundary) | 128 | 124 | 4 | **124 / 124** | **120 / 124** | **4** (all `p=13 | d=13`) |
| **TOTAL** | **8 primes** | **1,067** | **1,063** | **4** | **1,063 / 1,063** | **1,056 / 1,063** | **7** |

## 3. Detailed Blind-Prime Breakdown (`p = 163, 173, 191`)

### Suite 3A — Genus 2–7 Grid by Prime and Curve Family
| Prime | `mu_x^d+1` | `generic_1` | `control_x^d+x+1` | Total |
|---:|---:|---:|---:|---:|
| `163` | **54 / 54** | **54 / 54** | **54 / 54** | **162 / 162** |
| `173` | **54 / 54** | 52 / 54 | 53 / 54 | 159 / 162 |
| `191` | **54 / 54** | **54 / 54** | **54 / 54** | **162 / 162** |
| **All 3** | **162 / 162 (100%)** | **160 / 162** | **161 / 162** | **483 / 486** |

### Suite 3B — Genus 4 `m = 9` Shortfall Ladder (`J = 5, 6, 7, 8, 9, 10`)
- `p = 157` (Suite 2): `mu_x^9+1` = **[16, 9, 4, 1, 0, 0]**; `generic_1` = `[0,0,0,0,0,0]`; `control` = `[0,0,0,0,0,0]`.
- `p = 163` (blind): `mu_x^9+1` = **[16, 9, 4, 1, 0, 0]**; `generic_1` = `[0,0,0,0,0,0]`; `control` = `[0,0,0,0,0,0]`.
- `p = 173` (blind): `mu_x^9+1` = **[16, 9, 4, 1, 0, 0]**; `generic_1` = `[0,0,0,0,0,0]`; `control` = `[0,0,0,0,0,0]`.
- `p = 191` (blind): `mu_x^9+1` = **[16, 9, 4, 1, 0, 0]**; `generic_1` = `[0,0,0,0,0,0]`; `control` = `[0,0,0,0,0,0]`.
- **Per-rung extra shortfall** (verified from `prefix_ranks` on `p = 157, 163, 173, 191`):
  - `J = 5`: `[0, 0, 0, 0, 0, 4, 4, 4, 4]` (sum = 16)
  - `J = 6`: `[0, 0, 0, 0, 0, 0, 3, 3, 3]` (sum = 9)
  - `J = 7`: `[0, 0, 0, 0, 0, 0, 0, 2, 2]` (sum = 4)
  - `J = 8`: `[0, 0, 0, 0, 0, 0, 0, 0, 1]` (sum = 1)
  - `J = 9, 10`: `[0, 0, 0, 0, 0, 0, 0, 0, 0]` (sum = 0)

### Suite 4 — Proof-Predicted Generalized Families (`g = 4, d = 9, m = 9, J = 5..9`)
**105 / 105 exact** across all 3 untouched blind primes `163, 173, 191`:

| Curve | Vanishing order `r` | Predicted `S(J=5..9)` | `p = 163` | `p = 173` | `p = 191` |
|---|---:|---|---|---|---|
| `x^9 + x^4 + 1` | 4 | `[0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0]` |
| `x^9 + x^5 + 1` | 5 | `[0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0]` |
| `x^9 + x^6 + 1` | 6 | `[4, 0, 0, 0, 0]` | `[4, 0, 0, 0, 0]` | `[4, 0, 0, 0, 0]` | `[4, 0, 0, 0, 0]` |
| `x^9 + x^7 + 1` | 7 | `[8, 3, 0, 0, 0]` | `[8, 3, 0, 0, 0]` | `[8, 3, 0, 0, 0]` | `[8, 3, 0, 0, 0]` |
| `x^9 + x^8 + 1` | 8 | `[12, 6, 2, 0, 0]` | `[12, 6, 2, 0, 0]` | `[12, 6, 2, 0, 0]` | `[12, 6, 2, 0, 0]` |
| `(x - 5)^9 + 1` | 9 (at `x_0=5`) | `[16, 9, 4, 1, 0]` | `[16, 9, 4, 1, 0]` | `[16, 9, 4, 1, 0]` | `[16, 9, 4, 1, 0]` |
| `x^9 + 7` | 9 | `[16, 9, 4, 1, 0]` | `[16, 9, 4, 1, 0]` | `[16, 9, 4, 1, 0]` | `[16, 9, 4, 1, 0]` |

## 4. Every Miss & Edge Case Reported Plainly

### A. Three Blind-Prime Zero-Slack Misses (Suite 3A, all on `p = 173`, all `shortfall = 1`)
| Prime | `g` | `m` | `J` | `K` | `K < p` | Curve | Observed `shortfall` | Predicted | Diagnosis |
|---:|---:|---:|---:|---:|---|---|---:|---:|---|
| 173 | 2 | 3 | 2 | 18 | True | `generic_1` | **1** | 0 | Zero-slack sporadic 1-short jump (matches ~2.1% rate in `G2-SPECIAL-2026-11-22`) |
| 173 | 6 | 7 | 4 | 151 | True | `generic_1` | **1** | 0 | Zero-slack sporadic 1-short jump at higher genus |
| 173 | 7 | 7 | 4 | 175 | **False** | `control_x^d+x+1` | **1** | 0 | Zero-slack AND `K = 175 > p = 173` |

All 3 misses occur exclusively at zero slack (`s = 0`, `2J - m = 1`) on non-`mu` curves, with shortfall `1` (never violating the lower bound `shortfall >= 0`). Zero misses occurred on `mu_x^d+1` across all 4 good primes (`157, 163, 173, 191`) and all 3 proof-predicted / even-`m` suites.

### B. Small-Prime / Bad-Characteristic Boundary (Suite 5B, `p = 13, 19, 29, 41`)
| Prime | Squarefree | Lower Bound OK | Exact Match | `K < p` Exact | `K >= p` Exact | Notes |
|---:|---:|---:|---:|---:|---:|---|
| `13` | 28 / 32 | 28 / 28 | 24 / 28 | 0 / 0 | 24 / 28 | 4 `mu` skipped (`13 | d=13`); 4 `control` misses at `g=6` (`sf = 12, 2, 48, 14`) because `f'(x) = 1` collapses `deg h_i = 0` |
| `19` | 32 / 32 | 32 / 32 | **32 / 32** | 4 / 4 | 28 / 28 | 0 misses |
| `29` | 32 / 32 | 32 / 32 | **32 / 32** | 14 / 14 | 18 / 18 | 0 misses |
| `41` | 32 / 32 | 32 / 32 | **32 / 32** | 18 / 18 | 14 / 14 | 0 misses |

This cleanly establishes that the **only** structural breakdown of the generic baseline `gen` at small primes is bad characteristic `p | d`, where `f'(x)` loses degree and collapses `deg h_i`.

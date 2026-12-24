# PREREG — Multi-Prime Stepanov Box Verification Bundle (Genus 2–7, Shortfall Ladders, and Proof-Predicted Vanishing-Order Families)
Date: 2026-12-23 (CST)
Status: **CANDIDATE** (exact finite-field algebra over F_p, NOT lab evidence).
Frozen BEFORE running `verify_bundle.py` or computing any rank on blind primes `p = 163, 173, 191`.

## 1. Provenance & Snapshot-Gap Disclosure
The raw verification files from the December 17, 2026 Genus 2–7 Stepanov run were lost in the December 9 box snapshot gap. No missing file is silently substituted. This bundle regenerates the full multi-prime verification from scratch using the surviving frozen REDO solver `stepanov.FROZEN-COPY.py` (SHA-256 `b705b8cfca0305f29b4b20a509637df5b494f5e1abe1ac9a58720f37541b1fa4`), reproduces the 2026-12-23 blind-prime `p = 157` run (270 cells), extends verification to three untouched blind primes (`p = 163, 173, 191`), tests newly predicted intermediate vanishing-order and shifted-origin families derived from our algebraic proof, and stress-tests even `m` and small-prime / bad-characteristic boundaries.

## 2. Exact Matrix Construction & Arithmetic
- Matrix `M` is built by `stepanov.FROZEN-COPY.py` for the hyperelliptic curve `y^2 = f(x)` over `F_p`, where `f(x)` is monic of degree `d = 2g + 1`, `c = (p - 1)//2`, and `m < p`.
- Rows of block `k` (`0 <= k < m`) are the polynomial coefficients of
  `P_k(x) = sum_{j=0}^{J-1} x^j [ f(x)^k D^k r_j(x) + sum_{i=0}^{k} C(k,i) f(x)^{k-i} h_i(x) D^{k-i} s_j(x) ]`
  with `h_0 = 1`, `h_{i+1} = (c - i) f' h_i + f h_i'`, and `deg r_j, deg s_j < K`.
- Exact finite-field rank over `F_p` is computed via `python-flint` `flint.nmod_mat(M.tolist(), p).rank()` (exact mod-`p` Gaussian elimination, zero floating-point operations).
- Column count: `cap = 2 * J * K`.
- Generic rank baseline:
  `gen(g, m, J, K) = m*(J + K) + (g - 1)*m*(m - 1)//2 + g*(m // 2) - (m + 1)//2`.
- Shortfall definition: `shortfall = gen(g, m, J, K) - rank_Fp(M)`.
- Column-cap safety rule (enforced and asserted in code for every cell):
  `K = max(2*m*J + 6, ceil((base + 4) / (2*J - m)))`
  where `base = m*J + (g - 1)*m*(m - 1)//2 + g*(m // 2) - (m + 1)//2`, guaranteeing `cap - gen >= 4` in every cell.
- Slack convention:
  - For odd `m`: `s = 0, 1, 2, ...` with `J = (m + 1)//2 + s` and `slack = 2*J - m = 1 + 2*s`.
  - For even `m`: `s = 0, 1, ...` with `J = m//2 + 1 + s` and `slack = 2*J - m = 2 + 2*s`.
- Squarefree gate: any curve failing `gcd(f, f') == 1` in `F_p[x]` is marked `SKIPPED_NOT_SQUAREFREE` and reported honestly without substitution.

## 3. Preregistered Predictions
Let `r(x_0) = ord_{x=x_0}(f(x) - f(x_0))` at a non-branch point `x_0` (`f(x_0) != 0`).
1. **Algebraic Lower Bound (Proved Theorem):** For every squarefree curve with `f(x_0) != 0` and `m < p`,
   `shortfall >= max(0, m - J) * max(0, r(x_0) - J)`.
   For `y^2 = x^d + a` (`a != 0`, `p nmid d`), `r(0) = d = 2g + 1`, so `shortfall >= S(g, m, J) = max(0, m - J) * max(0, d - J)`.
2. **Exact-Equality Conjecture (Primary Scoring Target for `mu` & Proof-Predicted Curves at Good Primes `p > K`):**
   - For `y^2 = x^d + a` (`a != 0`): `shortfall == max(0, m - J) * max(0, d - J)`.
     In particular, for Genus 4 (`d = 9`), `m = 9`, `J = 5, 6, 7, 8, 9, 10`: `shortfall == 16, 9, 4, 1, 0, 0`.
   - For `y^2 = x^9 + x^r + 1` (`r in {4, 5, 6, 7, 8}`, squarefree): `shortfall == max(0, m - J) * max(0, r - J)`.
   - For shifted `y^2 = (x - 5)^9 + 1` and `y^2 = x^9 + 7`: `shortfall == max(0, m - J) * max(0, 9 - J)`.
3. **Generic & Control Curves (`generic_1`, `control_x^d+x+1`):**
   - Predicted baseline: `shortfall == 0`.
   - Honest caveat from prior `G2-SPECIAL-2026-11-22` correction: at zero slack (`2*J - m = 1`), generic squarefree curves have an empirically observed ~1–2% rate of sporadic 1-short jumps; any such miss is counted honestly as a miss against `shortfall == 0` and diagnosed separately.

## 4. Primes & Explicit Blindness Labels
- **Previously tested (reproduction):** `p = 157` (tested 2026-12-23 in `hyperelliptic-blind-prime-157-2026-12-23`; reproduced from scratch here).
- **Untouched blind primes (> 157, never previously run in any Stepanov experiment):** `p = 163, 173, 191`.
- **Small-prime / characteristic-boundary stress-test primes (NOT blind):** `p = 13, 19, 29, 41`.

## 5. Exact Suites & Planned Cell Counts (1,067 cells total)
Curve generator for `generic_1`: first monic squarefree degree-`d` polynomial over `F_p` with `any(f[1:d])` drawn from `random.Random(1000 * g + p)`.

- **Suite 1 — Prime 157 Reproduction (Genus 2–7 Grid): 162 cells**
  - `p = 157`; `g in {2,3,4,5,6,7}`; `m in {3,5,7}`; `s in {0,1,2}`; curves: `mu_x^d+1`, `generic_1`, `control_x^d+x+1`.
  - Count: `6 * 3 * 3 * 3 = 162`.
- **Suite 2 — Prime 157 Reproduction (Genus 3 & 4 Deep Shortfall Ladders): 108 cells**
  - `p = 157`; `g = 3` (`m in {3,5,7}`, `s in {0,1,2,3}`, 3 curves -> 36 cells) + `g = 4` (`m in {3,5,7,9}`, `s in {0,1,2,3,4,5}`, 3 curves -> 72 cells).
  - Rung prefix ranks computed for all 108 cells.
  - Count: `36 + 72 = 108`. (Suites 1 + 2 = `270` cells on `p = 157`.)
- **Suite 3A — Untouched Blind Primes (Genus 2–7 Multi-Prime Grid): 486 cells**
  - `p in {163, 173, 191}`; `g in {2,3,4,5,6,7}`; `m in {3,5,7}`; `s in {0,1,2}`; 3 curves (`mu_x^d+1`, `generic_1`, `control_x^d+x+1`).
  - Count: `3 * 6 * 3 * 3 * 3 = 486`.
- **Suite 3B — Untouched Blind Primes (Genus 4 `m = 9` Shortfall Ladder `16-9-4-1-0`): 54 cells**
  - `p in {163, 173, 191}`; `g = 4` (`d = 9`); `m = 9`; `s in {0,1,2,3,4,5}` (`J in {5,6,7,8,9,10}`); 3 curves (`mu_x^9+1`, `generic_1`, `control_x^9+x+1`).
  - Rung prefix ranks computed for all 54 cells.
  - Count: `3 * 6 * 3 = 54`.
- **Suite 4 — Proof-Predicted Generalized Families on Untouched Blind Primes: 105 cells**
  - `p in {163, 173, 191}`; `g = 4` (`d = 9`); `m = 9`; `s in {0,1,2,3,4}` (`J in {5,6,7,8,9}`).
  - 7 curves: `vanish_r4` (`x^9+x^4+1`), `vanish_r5` (`x^9+x^5+1`), `vanish_r6` (`x^9+x^6+1`), `vanish_r7` (`x^9+x^7+1`), `vanish_r8` (`x^9+x^8+1`), `shifted_x-5` (`(x-5)^9+1`), `const_c7` (`x^9+7`).
  - Count: `3 * 7 * 5 = 105`.
- **Suite 5A — Even-`m` Check on Untouched Blind Prime `p = 163`: 24 cells**
  - `p = 163`; `g in {2,3,4}`; `m in {4,6}`; `s in {0,1}` (`J = m//2 + 1 + s`); 2 curves (`mu_x^d+1`, `control_x^d+x+1`).
  - Count: `3 * 2 * 2 * 2 = 24`.
- **Suite 5B — Small-Prime / Bad-Characteristic Boundary Stress Test (NOT blind): 128 cells**
  - `p in {13, 19, 29, 41}`; `g in {2,3,4,6}` (`d in {5,7,9,13}`, including `p = 13 | d = 13` at `g = 6`); `m in {3,5}`; `s in {0,1}`; 2 curves (`mu_x^d+1`, `control_x^d+x+1`).
  - Count: `4 * 4 * 2 * 2 * 2 = 128`.

**Total planned cells: 1,067.**

## 6. Pass/Fail Criteria (No Post-Hoc Tuning)
- **Lower-bound theorem check:** 100% of squarefree cells across ALL suites (1–5B) MUST satisfy `shortfall >= S_pred`. Any single violation refutes the theorem or indicates a code bug.
- **Exact-equality check (Suites 1, 2, 3A, 3B, 4, 5A):** every squarefree cell is scored strictly as `PASS` iff `shortfall == S_pred`, else `MISS`. Every miss (including any sporadic generic/control 1-short jump at zero slack) is reported in full without filtering.
- **Suite 5B boundary check:** reports squarefree skips (e.g., `p = 13 | d = 13`), lower-bound pass rate, and exact-equality rate separately for `K < p` vs `K >= p`.
- All computations run under `ulimit -v 3000000`.

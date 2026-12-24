# PROVENANCE — Genus 2–7 Stepanov Multi-Prime Verification Bundle

Date: 2026-12-23 (CST)
Status: **CANDIDATE** (exact finite-field algebra over F_p, NOT lab evidence).

## 1. Snapshot-Gap Disclosure (No Silent File Substitution)
The raw verification scripts and output files from the December 17, 2026 Genus 2–7 Stepanov run were lost in the December 9 box snapshot gap. No missing December 17 file has been fabricated or silently substituted.

Instead, this bundle regenerates the entire multi-prime verification from scratch using:
1. The surviving frozen REDO Stepanov matrix builder `stepanov.FROZEN-COPY.py` (copied unchanged, SHA-256 verified at runtime).
2. A new pre-registered protocol `PREREG.md` frozen into `FROZEN-PREREG.sha256` (`chmod 444`) at `2026-12-23T17:54:15-06:00` BEFORE any verification code was written or executed.
3. A standalone exact-arithmetic runner `verify_bundle.py` using `python-flint` `nmod_mat.rank()` (zero floating-point operations).

## 2. Surviving Reference Files & Verified SHA-256 Checksums
All surviving reference files inspected prior to writing `PREREG.md`:

| SHA-256 | Path | Role |
|---|---|---|
| `b705b8cfca0305f29b4b20a509637df5b494f5e1abe1ac9a58720f37541b1fa4` | `/workspace/working-set/explore/hyperelliptic-blind-prime-157-2026-12-23/stepanov.FROZEN-COPY.py` | Frozen REDO Stepanov matrix builder (copied unchanged into this bundle) |
| `f2b4bf4b98293a604dfe00fd60c9f47c91051d0d1f26d7b94479261365d1f9e8` | `/workspace/working-set/explore/hyperelliptic-blind-prime-157-2026-12-23/PREREG.md` | Prior clean `p = 157` preregistration (270 cells, `cap - gen >= 4`) |
| `e392d177dffce8cf1a7da2c6fc34b69b36f1416ff57bf6a3ca171aeee9be1884` | `/workspace/working-set/explore/hyperelliptic-blind-prime-157-2026-12-23/RESULTS.md` | Prior clean `p = 157` result (270/270 exact) |
| `30bdd3cf73464acf2bfad04fc2ba0a325472ceb5871e34d4d11134ca473773f5` | `/workspace/working-set/explore/hyperelliptic-blind-primes-2026-12-23/PREREG.md` | Earlier `p = 149, 151` preregistration (before `cap - gen >= 4` fix) |
| `55ee97453963b2e900f9298b44d29f0a31da93a589985cedb42cbc232b550e96` | `/workspace/working-set/explore/hyperelliptic-blind-primes-2026-12-23/RESULTS.md` | Earlier `p = 149, 151` result documenting the 88 zero-slack column-cap misses |
| `2e41028efc1ff79aada16bac159bec365b4543d4144265b0f469f6808952bc67` | `/workspace/working-set/candidates/G2-SPECIAL-2026-11-22/RESULT.md` | Genus-2 special-curve pilot (`x^5 + a` 144/144, generic 4/192 misses at `m=3, J=2`) |
| `f20baa28d737f668b927a3233dd927ecf2b86acfe105bda66b2b0adeb033a2f5` | `/workspace/working-set/candidates/G2-SPECIAL-2026-11-22/CORRECTION-2026-11-22-generic-exact.md` | Sidecar correction noting ~2.1% 1-short misses on generic genus-2 curves at `m=3, J=2` |
| `558efb712c9fff57801749b445c0fcd731126d3fb236c8379ac1036ad9cd72da` | `/workspace/working-set/explore/HIGHER-GENUS-ARTIN-2026-11-26/REPORT.md` | Prior exploratory genus-2 & Artin-Schreier jump-locus diagnostics |

## 3. Pre-Run Freeze Integrity
- `PREREG.md` SHA-256: `a988769025d636e0e742bd2566c26b32e2d93375251c8c1f03e5e18cba0f8d6f`
- `stepanov.FROZEN-COPY.py` SHA-256: `b705b8cfca0305f29b4b20a509637df5b494f5e1abe1ac9a58720f37541b1fa4`
- Frozen in `FROZEN-PREREG.sha256` at `2026-12-23T17:54:15-06:00` (`chmod 444`) prior to writing or running `verify_bundle.py`.
- Blindness audit: `grep` over `/workspace/working-set/explore/` confirmed that primes `163`, `173`, and `191` had never been run in any prior Stepanov experiment.

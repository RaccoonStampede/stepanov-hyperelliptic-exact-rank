# Genus 2–7 Stepanov Multi-Prime Verification Bundle (2026-12-23)

Self-contained, exact finite-field reproducible verification bundle for the Genus 2–7 Stepanov auxiliary-polynomial condition matrix, the shortfall ladder $S(g, m, J) = \max(0, m - J)\max(0, d - J)$ (including Genus 4 `16-9-4-1-0`), and the proved generalized vanishing-order formula $\max(0, m - J)\max(0, r - J)$.

Status: **CANDIDATE** (exact finite-field algebra over $\mathbb{F}_p$, not lab evidence).

## Environment
- Python: `3.13.5`
- `numpy`: `2.5.5`
- `python-flint`: `0.9.0` (exact `flint.nmod_mat.rank()` and `flint.nmod_poly.gcd()`, zero floats)
- Runtime: `669.25 s` (~11.2 min) for all 1,067 cells under `ulimit -v 3000000`.

## Exact Reproduction Command
```bash
cd /workspace/working-set/explore/stepanov-genus2-7-bundle-2026-12-23
sha256sum -c FROZEN-PREREG.sha256
ulimit -v 3000000
python3 -B verify_bundle.py
sha256sum -c SHA256SUMS
```

## File Manifest
- `PREREG.md` — Pre-registered protocol (frozen before execution, `chmod 444`).
- `FROZEN-PREREG.sha256` — Pre-run SHA-256 freeze of `PREREG.md` and `stepanov.FROZEN-COPY.py` (`chmod 444`).
- `stepanov.FROZEN-COPY.py` — Frozen REDO Stepanov matrix builder (`b705b8cf...1fa4`, `chmod 444`).
- `verify_bundle.py` — Standalone exact-arithmetic multi-prime verification runner (1,067 cells).
- `PROVENANCE.md` — Snapshot-gap disclosure and verified hashes of all surviving reference files.
- `PROOF-AND-LITERATURE.md` — Complete algebraic proof of the lower bound, conjectured equality & honest gaps, and explicit tie to Stepanov (1969/1970), Bombieri (1973), Schmidt (1976), and Riemann–Roch.
- `REPORT.md` — Full multi-prime results, tables, and honest reporting of all misses and skips.
- `results/cells.json` — Raw per-cell JSON records for all 1,067 cells (including `prefix_ranks` for Suites 2 and 3B).
- `results/cells.csv` — Tabular CSV export of all 1,067 cells.
- `results/summary.json` — Structured per-suite summary JSON.
- `SHA256SUMS` — SHA-256 checksums for all scripts, prereg, docs, and raw results.

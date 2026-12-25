## Program Overview

- **Paper 1** (this repository, manuscript `FFA-26-910`): the large-column regime $K \ge K_{\min}$.
- **Paper 2** ([stepanov-hyperelliptic-small-k](https://github.com/RaccoonStampede/stepanov-hyperelliptic-small-k)): the small-$K$ regime $1 \le J \le m$, $K < K_{\min}$.

# Exact Rank of Stepanov's Auxiliary-Polynomial Matrix for Hyperelliptic Curves

**Exact rank questions for Stepanov's auxiliary-polynomial matrix for hyperelliptic curves: universal Weierstrass redundancies, local-flatness shortfall ladders, and a multi-prime verification, with protocol fixed in advance, in genus 2–7**

**Author:** David Hudson (Independent researcher, Yoakum, Texas) — <Davidhudson.weg@gmail.com>

## Overview

Stepanov's elementary method (1969, 1970), later streamlined by Bombieri (1973) and Schmidt (1976), bounds the number of points of a curve over a finite field by constructing a nonzero auxiliary polynomial. That argument only needs an upper bound on the rank of the associated linear system. This paper studies the **exact** rank of that system for hyperelliptic curves $y^2 = f(x)$ of genus $g \ge 1$ over $\mathbb{F}_p$, $p$ odd, for the Stepanov condition matrix $M$ with parameters $1 \le J < m < p$ and $K \ge 1$.

Main results proved in the paper:

- **Universal Weierstrass redundancies.** The $2g+2$ Weierstrass points impose $D_{\mathrm{univ}}(g,m) = (2g+2)\sum_{k<m}\lfloor k/2\rfloor$ independent row relations, giving the bound $\mathrm{rank} M \le \mathrm{gen}(g,m,J,K)$, a Weierstrass-corrected generic baseline.
- **Local vanishing-order theorem.** A non-branch point $x_0$ with $r = \mathrm{ord}_{x_0}(f - f(x_0))$ forces $\max(0, m-J)\max(0, r-J)$ further independent row relations. This produces the shortfall ladder $16, 9, 4, 1, 0$ for $y^2 = x^9 + a$ with $m = 9$, $J = 5, \dots, 9$.
- **Local Padé-flatness theorem.** A generalization giving a $K$-independent extra relation whenever $(f(x_0+u)/f(x_0))^{(p-1)/2}$ admits an $(\alpha, \alpha)$ Padé approximant with $\alpha = m - 1 - J$. It explains all three misses at the blind prime $p = 173$ and refutes the universal pointwise form of the exact-rank conjecture for $2J - m = 1$, $m \ge 5$.
- **Exact equality for $J = 1$.** $\mathrm{rank} M = \min(2JK, \mathrm{gen})$ is proved unconditionally for $J = 1$. For $J \ge 2$ the paper formulates a Zariski-generic conjecture and identifies the obstruction as a functional diagonal-Wronskian problem.

**Verification with protocol fixed in advance.** An exact finite-field computation over $1{,}067$ cells and $8$ primes, including the previously untouched blind primes $163$, $173$ and $191$, confirms the proved lower bound in $1{,}063/1{,}063$ squarefree cells. The protocol (`PREREG.md`) and the matrix builder (`stepanov.FROZEN-COPY.py`) were fixed and hashed before the run.

## Repository layout

```
.
├── README.md
├── LICENSE
├── paper/
│   ├── paper.tex      # Submission manuscript (LaTeX source, amsart)
│   └── paper.pdf      # Compiled manuscript (23 pages)
└── stepanov-genus2-7-bundle/
    ├── README.md              # Bundle notes and file manifest
    ├── PREREG.md              # Protocol fixed in advance
    ├── FROZEN-PREREG.sha256   # Pre-run SHA-256 freeze of PREREG.md and stepanov.FROZEN-COPY.py
    ├── stepanov.FROZEN-COPY.py
    ├── verify_bundle.py       # Exact-arithmetic multi-prime verification (1,067 cells)
    ├── PROVENANCE.md
    ├── PROOF-AND-LITERATURE.md
    ├── REPORT.md
    ├── results/
    │   ├── cells.json
    │   ├── cells.csv
    │   └── summary.json
    └── SHA256SUMS             # SHA-256 checksums of the bundle files
```

## Building the paper

```bash
cd paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

## Verifying the computation

Requirements: Python 3.13, `numpy`, and `python-flint` 0.9.0 (exact `flint.nmod_mat.rank()` and `flint.nmod_poly.gcd()`). The full run takes roughly 11 minutes.

```bash
cd stepanov-genus2-7-bundle && sha256sum -c FROZEN-PREREG.sha256 && python3 -B verify_bundle.py && sha256sum -c SHA256SUMS
```

## License

MIT License. Copyright (c) 2026 David Hudson. See [LICENSE](LICENSE).

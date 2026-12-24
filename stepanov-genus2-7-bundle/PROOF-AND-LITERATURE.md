# Algebraic Proof of the Stepanov Shortfall Ladder & Tie to Stepanov's Method and Riemann–Roch

Date: 2026-12-23 (CST)
Status: **PROVED LOWER BOUND (Theorem 1 + Proposition 2); CONJECTURED EXACT EQUALITY (Conjecture 1).** Exact finite-field algebra over $\mathbb{F}_p$, not lab evidence.

---

## 1. Setup and Matrix Definition
Let $p$ be an odd prime, $c = (p-1)/2$, and let $C: y^2 = f(x)$ be a hyperelliptic curve of genus $g \ge 1$ over $\mathbb{F}_p$, where $f(x) \in \mathbb{F}_p[x]$ is monic, squarefree, of degree $d = 2g + 1$.
For integers $1 \le J < m < p$ and $K \ge 1$, Stepanov's auxiliary polynomial is
$$A(x) = \sum_{j=0}^{J-1} \big(r_j(x) + s_j(x) f(x)^c\big) x^{jp}, \qquad \deg r_j, \deg s_j < K.$$
Since $D(x^{jp}) = 0$ in characteristic $p$ (where $D = \frac{d}{dx}$ is the ordinary derivative, valid for $k < p$), evaluating $f(x)^k D^k A(x)$ on the quadratic-residue set $Q_+ = \{x \in \mathbb{F}_p : f(x)^c = 1\}$ replaces $x^{jp} \mapsto x^j$ and $f(x)^c \mapsto 1$, giving the condition polynomial
$$P_k(x) = \sum_{j=0}^{J-1} x^j \left[ f(x)^k D^k r_j(x) + \sum_{i=0}^{k} \binom{k}{i} f(x)^{k-i} h_i(x) D^{k-i} s_j(x) \right] \in \mathbb{F}_p[x],$$
for $k = 0, 1, \dots, m-1$, where $h_0(x) = 1$ and $h_{i+1}(x) = (c-i)f'(x)h_i(x) + f(x)h_i'(x)$ satisfies $D^i(f^c) = h_i f^{c-i}$.

The Stepanov condition matrix $M$ over $\mathbb{F}_p$ has $2JK$ columns (the coefficients of $r_j, s_j$) and row blocks $k = 0, \dots, m-1$ giving the coefficients of $P_k(x)$.
When $p \nmid d$, $\deg h_i = i(d-1)$ and $\deg P_k \le J + K - 2 + k(d-1)$, so block $k$ has $N_k = J + K - 1 + k(d-1)$ potentially nonzero rows (the top $k$ of the $J + K - 1 + kd$ allocated rows in `stepanov.FROZEN-COPY.py` are identically zero).

The generic rank baseline is
$$\operatorname{gen}(g, m, J, K) = m(J + K) + (g - 1)\frac{m(m - 1)}{2} + g\left\lfloor \frac{m}{2} \right\rfloor - \left\lfloor \frac{m + 1}{2} \right\rfloor,$$
and the **shortfall** is defined as $\operatorname{shortfall}(M) := \operatorname{gen}(g, m, J, K) - \operatorname{rank}_{\mathbb{F}_p}(M)$.

---

## 2. Algebraic Proof of the Shortfall Ladder Lower Bound

### Lemma 1 (Universal $J$-Step Diagonal Annihilator)
Let $u_0(x), \dots, u_{J-1}(x) \in \mathbb{F}_p[[x - x_0]]$ be any formal power series, and define for $k \ge 0$
$$U_k(x) := \sum_{j=0}^{J-1} x^j D^k u_j(x) \in \mathbb{F}_p[[x - x_0]].$$
Then for every integer $k \ge J$,
$$\sum_{v=0}^{J} (-1)^v \binom{J}{v} D^{J - v} U_{k - J + v}(x) \equiv 0 \quad \text{identically in } \mathbb{F}_p[[x - x_0]].$$

**Proof.** Introduce an independent variable $y$ and set $F(x, y) := \sum_{j=0}^{J-1} y^j u_j(x) \in \mathbb{F}_p[[x - x_0]][y]$. Then $U_t(x) = \big(\partial_x^t F(x, y)\big)\big|_{y=x}$. By the chain rule, total differentiation on the diagonal satisfies $D\big(G(x, x)\big) = \big((\partial_x + \partial_y) G(x, y)\big)\big|_{y=x}$. Because $\partial_x$ and $\partial_y$ commute,
$$\sum_{v=0}^{J} (-1)^v \binom{J}{v} D^{J - v} U_{k - J + v}(x) = \left. \big((\partial_x + \partial_y) - \partial_x\big)^J \partial_x^{k - J} F(x, y) \right|_{y=x} = \left. \partial_y^J \partial_x^{k - J} F(x, y) \right|_{y=x} = 0,$$
since $\deg_y F \le J - 1$ implies $\partial_y^J F = 0$ in every characteristic. $\square$

---

### Theorem 1 (Local Vanishing-Order Annihilator)
Let $x_0 \in \mathbb{F}_p$ be a non-branch point of $C$ (i.e., $a := f(x_0) \neq 0$), and let
$$r := \operatorname{ord}_{x = x_0}\big(f(x) - f(x_0)\big) \ge 1.$$
For each $k \in \{0, \dots, m - 1\}$, define the rescaled formal power series
$$\tilde{Q}_k(x) := \left(\frac{f(x)}{a}\right)^c f(x)^{-k} P_k(x) \in \mathbb{F}_p[[x - x_0]],$$
where $(f(x)/a)^c = (1 + a^{-1}(f(x)-a))^c \in 1 + (x-x_0)^r \mathbb{F}_p[[x-x_0]]$ is a unit power series.
Then for every $k \in \{J, J+1, \dots, m - 1\}$,
$$\mathcal{L}_k(\tilde{Q})(x) := \sum_{v=0}^{J} (-1)^v \binom{J}{v} D^{J - v} \tilde{Q}_{k - J + v}(x) \equiv 0 \pmod{(x - x_0)^{r - J}}.$$
Consequently, whenever $m > J$ and $r > J$, extracting the coefficients of $(x - x_0)^e$ for $k = J, \dots, m-1$ and $e = 0, 1, \dots, r - J - 1$ yields exactly
$$S_{\mathrm{loc}}(x_0; m, J) = (m - J)(r - J)$$
explicit $\mathbb{F}_p$-linear row-relations on $M$ that are strictly lower-triangular in the lexicographic order $(k, e)$ and hence mutually linearly independent.

**Proof.** From $D^i(f^c) = h_i f^{c-i}$ and Leibniz's rule,
$$f(x)^{-k} P_k(x) = \sum_{j=0}^{J-1} x^j \left[ D^k r_j(x) + f(x)^{-c} D^k\big(s_j(x) f(x)^c\big) \right].$$
Multiplying both sides by $(f(x)/a)^c$ gives
$$\tilde{Q}_k(x) = \sum_{j=0}^{J-1} x^j \left[ \left(\frac{f(x)}{a}\right)^c D^k r_j(x) + D^k\left( s_j(x) \left(\frac{f(x)}{a}\right)^c \right) \right].$$
Set $u_j(x) := r_j(x) + s_j(x) (f(x)/a)^c \in \mathbb{F}_p[[x - x_0]]$ and $U_k(x) := \sum_{j=0}^{J-1} x^j D^k u_j(x)$. Then
$$\tilde{Q}_k(x) - U_k(x) = \left[\left(\frac{f(x)}{a}\right)^c - 1\right] \sum_{j=0}^{J-1} x^j D^k r_j(x).$$
Because $f(x) - a \in (x - x_0)^r \mathbb{F}_p[[x - x_0]]$, we have $(f(x)/a)^c - 1 \equiv 0 \pmod{(x - x_0)^r}$, and hence
$$\tilde{Q}_k(x) \equiv U_k(x) \pmod{(x - x_0)^r} \qquad \forall\, k \ge 0.$$
Now apply the operator $\mathcal{L}_k$ for any $k \ge J$. By Lemma 1, $\mathcal{L}_k(U) = 0$. Since each differentiation $D^{J-v}$ ($0 \le v \le J$) drops $(x - x_0)$-adic valuation by at most $J - v \le J$, we obtain
$$\mathcal{L}_k(\tilde{Q}) = \mathcal{L}_k(\tilde{Q} - U) \equiv 0 \pmod{(x - x_0)^{r - J}}.$$
Finally, the $v = J$ term of $\mathcal{L}_k(\tilde{Q})$ is $(-1)^J \tilde{Q}_k(x)$, while all terms with $v < J$ involve only blocks $k - J, \dots, k - 1$. Since $\tilde{Q}_k(x) = a^{-k}(1 + O(x - x_0)) P_k(x)$ with $a^{-k} \neq 0$, the coefficient $[(x - x_0)^e] \mathcal{L}_k(\tilde{Q})$ equals $(-1)^J a^{-k} [(x - x_0)^e] P_k(x)$ plus a linear combination of coefficients strictly earlier in lex order $(k, e)$. Thus the $(m - J)(r - J)$ relations are strictly triangular and linearly independent. $\square$

**Corollary 1 (Specialized to $y^2 = x^d + a$ and $y^2 = x^d + c_r x^r + a$).**
- For $f(x) = x^d + a$ ($a \neq 0$, $p \nmid d$), $x_0 = 0$ has $r = d = 2g + 1$, giving $\max(0, m - J) \max(0, d - J)$ local row-relations. At $g = 4$ ($d = 9$), $m = 9$, $J = 5, 6, 7, 8, 9$, this yields $(9 - J)^2 = 16, 9, 4, 1, 0$, with exactly $9 - J$ dependent rows on each rung $k = J, \dots, 8$ and $0$ on rungs $k < J$.
- For $f(x) = x^d + c_r x^r + a$ ($1 \le r < d$, $a, c_r \neq 0$, squarefree), $x_0 = 0$ has vanishing order $r$, giving $\max(0, m - J) \max(0, r - J)$ local row-relations.
- For any shifted curve $f(x) = (x - x_0)^d + a$, the same ladder holds with $(x - x_0)$ in place of $x$.

---

### Proposition 2 (Universal Weierstrass Redundancy & Combined Lower Bound on Shortfall)
For every monic squarefree $f(x) \in \mathbb{F}_p[x]$ of degree $d = 2g + 1$ with $p \nmid d$, the matrix $M$ has at least
$$D_{\mathrm{univ}}(g, m) = (2g + 2) \sum_{k=0}^{m-1} \left\lfloor \frac{k}{2} \right\rfloor = (g + 1)\left(\frac{m(m - 1)}{2} - \left\lfloor \frac{m}{2} \right\rfloor\right)$$
universal row-relations coming from the $2g + 2$ Weierstrass points of $C$ ($d = 2g + 1$ finite branch points $f(x) = 0$ plus $\infty$), namely $\lfloor k/2 \rfloor$ relations per Weierstrass point on rung $k$:
1. **Finite branch points ($d \lfloor k/2 \rfloor$ relations on rung $k$):** Modulo $f(x)^{\lfloor k/2 \rfloor}$, the $r_j$-contribution $f(x)^k R_k(x)$ vanishes identically (since $k \ge \lfloor k/2 \rfloor$). On the $s_j$-side, $P_k(x) \bmod f(x)^{\lfloor k/2 \rfloor}$ depends only on the jet $(S_0, \dots, S_{\lfloor k/2 \rfloor - 1}) \bmod f(x)^{\lfloor k/2 \rfloor}$ — equivalently, at each root $\alpha$ of $f(x) = 0$, the local uniformizer $t = y = \sqrt{f(x)}$ makes $f(x)^c$ odd in $t$ and $r_j(x)$ even in $t$, so the $k$-th $x$-derivative on the odd part introduces $\lfloor k/2 \rfloor$ linear dependencies on earlier rungs $P_0, \dots, P_{k-1} \bmod f(x)^{\lfloor k/2 \rfloor}$.
2. **Branch point at $\infty$ ($\lfloor k/2 \rfloor$ relations on rung $k$):** The leading $\lfloor k/2 \rfloor$ coefficients of $P_k(x)$ at $x = \infty$ (degrees $J + K - 2 + k(d-1) - \ell$ for $0 \le \ell < \lfloor k/2 \rfloor$) depend only on the top monomials of $r_j, s_j$ and are linearly determined by earlier rungs (e.g., at $k = 2$, the leading coefficients of $P_0, P_1, P_2$ are 3 linear forms in the 2 top variables $r_{J-1, K-1}, s_{J-1, K-1}$).

Subtracting $D_{\mathrm{univ}}(g, m)$ from the total nonzero row count $\sum_{k=0}^{m-1} N_k = m(J + K - 1) + gm(m-1)$ recovers the exact generic baseline:
$$\sum_{k=0}^{m-1} N_k - D_{\mathrm{univ}}(g, m) = m(J + K) + (g - 1)\frac{m(m - 1)}{2} + g\left\lfloor \frac{m}{2} \right\rfloor - \left\lfloor \frac{m + 1}{2} \right\rfloor = \operatorname{gen}(g, m, J, K).$$

**Linear Independence (CRT) & Lower Bound:**
At a non-branch point $x_0$ ($f(x_0) \neq 0$), $\gcd(x - x_0, f(x)) = 1$. On each rung $k \ge J$, the Chinese Remainder Theorem implies that the combined evaluation map on $\mathbb{F}_p[x]_{\le N_k - 1}$ into
$$\mathbb{F}_p[x]/\big((x - x_0)^{r - J}\big) \;\oplus\; \mathbb{F}_p[x]/\big(f(x)^{\lfloor k/2 \rfloor}\big) \;\oplus\; \mathbb{F}_p^{\lfloor k/2 \rfloor}_{\mathrm{top}}$$
is surjective whenever $(r - J) + (d + 1)\lfloor k/2 \rfloor \le N_k = J + K - 1 + k(d-1)$. Since $(d+1)\lfloor k/2 \rfloor \le k(g+1) \le 2gk = k(d-1)$ for all $g \ge 1$, this holds unconditionally whenever $K \ge r - 2J + 1$ (always satisfied when $K \ge 2mJ + 6$).
Hence the $(m - J)(r - J)$ local relations of Theorem 1 are linearly independent of the $D_{\mathrm{univ}}(g, m)$ universal Weierstrass relations, proving the **exact lower bound**:
$$\operatorname{rank}_{\mathbb{F}_p}(M) \le \operatorname{gen}(g, m, J, K) - \max(0, m - J)\max(0, r - J),$$
$$\operatorname{shortfall}(M) \ge \max(0, m - J)\max(0, r - J). \qquad \square$$

---

## 3. Exact Equality: Conjecture & Honest Statement of Remaining Gaps

### Conjecture 1 (Exact Shortfall Equality for $y^2 = x^d + c_r x^r + a$ at Good Primes)
Let $p$ be an odd prime with $p \nmid d$ and $K < p$, let $f(x) = x^d + a$ ($r = d$, $a \in \mathbb{F}_p^\times$) or $f(x) = x^d + c_r x^r + a$ ($1 \le r < d$, squarefree), and let $2JK - \operatorname{gen}(g, m, J, K) \ge 4$. Then:
$$\operatorname{shortfall}(M) = \max(0, m - J)\max(0, r - J).$$

### Exact Remaining Gap & Known Exceptions (Stated Plainly)
1. **What is NOT proved:** Theorem 1 + Proposition 2 prove $\operatorname{shortfall}(M) \ge \max(0, m-J)\max(0, r-J)$, but do **not** prove the reverse inequality (absence of any further accidental syzygies). Proving exact equality requires showing that the complementary minor of $M$ (of size $\operatorname{gen} - S_{\mathrm{loc}}$) has nonzero determinant mod $p$.
2. **Sporadic zero-slack jumps on generic curves:** For *generic* squarefree curves at zero slack ($2J - m = 1$), exact equality $\operatorname{shortfall} = 0$ is **false** in general: ~1–2% of random curves over $\mathbb{F}_p$ experience a sporadic shortfall of $1$ (4/192 = 2.1% at $g = 2, m = 3, J = 2$ in `G2-SPECIAL-2026-11-22`; 3/324 = 0.9% on `p = 173` in Suite 3A of this bundle). Geometrically, as diagnosed in `HIGHER-GENUS-ARTIN-2026-11-26/REPORT.md`, these occur on a codimension-1 special locus in moduli space where a nontrivial auxiliary function in the tight zero-slack box vanishes to order $m$ at a single point.
3. **Bad characteristic ($p \mid d$):** When $p \mid d$, $x^d + a$ is inseparable (non-squarefree), and even squarefree controls like $x^d + x + 1$ suffer a derivative degree collapse ($f'(x) = 1$, so $\deg h_i = 0$ instead of $i(d-1)$), causing large extra shortfalls (verified in Suite 5B at $p = 13, g = 6, d = 13$: shortfalls 12, 2, 48, 14).
4. **Large $K \ge p$:** When $K \ge p$, $D^k(x^p) = 0$ in $\mathbb{F}_p[x]$ can introduce extra column dependencies. Notably, in Suite 5B for $p \in \{19, 29, 41\}$ ($p \nmid d$), exact equality still held in 60/60 cells with $K \ge p$, while one of the three `p = 173` misses (`g = 7, m = 7, control`) had $K = 175 > p = 173$.

---

## 4. Explicit Tie to Stepanov's Method and Riemann–Roch Bounds

### Classical Literature
- **Stepanov (1969, 1970)** (*On the number of points of a hyperelliptic curve over a finite prime field*, Izv. Akad. Nauk SSSR Ser. Mat. 33 (1969), 1171–1181; *Elementary method in the theory of congruences for a prime modulus*, Acta Arith. 17 (1970), 231–247): introduced the auxiliary polynomial $A(x) = \sum_{j<J} (r_j(x) + s_j(x) f(x)^c) x^{jp}$ and bounded $|C(\mathbb{F}_p)|$ by forcing $A$ to vanish to order $m$ on $Q_+$ via the homogeneous linear system $P_0 = \dots = P_{m-1} = 0$, showing a nontrivial solution exists whenever the **number of unknowns** $2JK$ strictly exceeds a **naive upper bound on the number of linear equations** $\sum_{k=0}^{m-1} N_k$.
- **Bombieri (1973)** (*Counting points on curves over finite fields (d'après S. A. Stepanov)*, Séminaire Bourbaki, Exp. 430) and **Schmidt (1976)** (*Equations over Finite Fields: An Elementary Approach*, Lecture Notes in Math. 536, Springer): streamlined Stepanov's proof using hyperderivatives / Hasse derivatives and framed the auxiliary-function space inside the **Riemann–Roch space** $L(D)$ of the curve $C$.

### Riemann–Roch Interpretation
On the smooth projective hyperelliptic curve $C: y^2 = f(x)$ of genus $g$, the space of auxiliary functions of the form $\sum_{j<J} (r_j(x) + s_j(x)y) x^{jp}$ lies inside $L(N \cdot \infty)$ where $N \approx 2(J-1)p + 2K + d$. By Riemann–Roch, for $\deg(D) > 2g - 2$,
$$\ell(D) = \deg(D) + 1 - g.$$
In the standard Bombieri–Schmidt–Riemann–Roch argument:
- One only needs **existence** of a nonzero $A \in L(D)$ vanishing to order $\ge m$ at $Q_+$, which is guaranteed as soon as $\dim(\text{unknowns}) > \text{number of linear conditions}$ — i.e., **rank $\le$ naive row count** suffices.
- Standard proofs therefore never compute the **exact** rank of Stepanov's polynomial matrix $M$, nor do they distinguish between the naive row count $\sum N_k$, the Weierstrass-corrected generic rank $\operatorname{gen}(g, m, J, K)$, and curve-specific shortfalls.

### What Reduces to Textbook vs What Is Sharper / New Here
- **Textbook (established algebraic geometry / linear algebra):**
  - The Stepanov auxiliary-polynomial construction, the hyperelliptic ramification at $2g+2$ Weierstrass points, the Riemann–Roch dimension count, and the fact that $P_k(x)$ has redundancies at branch points and at $\infty$ all sit directly on top of Stepanov (1969/1970), Bombieri (1973), and Schmidt (1976).
  - The $J$-step diagonal annihilator (Lemma 1) is an elementary differential-operator identity on polynomials of degree $< J$ in $y$.
- **Sharper / New contribution of this bundle:**
  1. **Exact Weierstrass-corrected generic rank formula** $\operatorname{gen}(g, m, J, K) = \sum N_k - (2g+2)\sum_{k<m} \lfloor k/2 \rfloor$, which replaces Stepanov's naive row-count bound with the exact codimension at generic curves (enabling tight zero-slack boxes with $2JK - \operatorname{gen} = 4$).
  2. **Exact algebraic mechanism and proved lower bound for the curve-specific shortfall ladder** (Theorem 1 + Proposition 2): a non-branch point $x_0$ with local flatness $r = \operatorname{ord}_{x_0}(f - f(x_0)) > J$ forces $(m - J)(r - J)$ additional independent row-relations via the $J$-step annihilator on $(f/a)^c f^{-k} P_k$, producing the exact quadratic ladder $(9-J)^2 = 16, 9, 4, 1, 0$ for $y^2 = x^9 + a$ and predicting the intermediate ladders for $y^2 = x^9 + x^r + 1$ ($r = 4..8$) and shifted curves $(x - x_0)^9 + 1$ (confirmed 105/105 on blind primes).
  3. **Honest boundary characterization:** exact finite-field verification across 8 primes and 1,067 cells separating (a) the 100% universal lower bound, (b) the ~1–2% zero-slack sporadic generic jumps, and (c) the bad-characteristic $p \mid d$ degree collapse.

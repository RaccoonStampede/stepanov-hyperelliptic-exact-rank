"""stepanov (REDO 2026-11-21, NEW code) — Stepanov's auxiliary-polynomial condition matrix for y^2 = f(x) over F_p.
A(x) = sum_{j<J} (r_j(x) + s_j(x) g(x)) x^{jp}, g = f^c, c = (p-1)/2, deg r_j, s_j < K.
Condition block k (k < m): f^k * D^k A with x^{jp} -> x^j (D = ordinary derivative, valid for k < p), written as polynomial rows.
Columns: r_{j,a} at j*K+a, s_{j,a} at J*K + j*K + a. Block k has J+K-1+k*d rows (naive count; k of them are identically 0)."""
import math, numpy as np
def pmul(a, b, p): return np.convolve(np.asarray(a, np.int64), np.asarray(b, np.int64)) % p
def padd(a, b, p):
    n = max(len(a), len(b)); o = np.zeros(n, np.int64); o[:len(a)] += a; o[:len(b)] += b; return o % p
def pder(a, p):
    return (np.asarray(a[1:], np.int64) * np.arange(1, len(a), dtype=np.int64)) % p if len(a) > 1 else np.zeros(1, np.int64)
def ppow(a, e, p):
    r = np.array([1], np.int64); b = np.asarray(a, np.int64) % p
    while e:
        if e & 1: r = pmul(r, b, p)
        b = pmul(b, b, p); e >>= 1
    return r
def deg(a):
    nz = np.nonzero(np.asarray(a) % 1 == 0 and a)[0] if False else np.nonzero(a)[0]; return int(nz[-1]) if len(nz) else -1
def ff(a, k, p):
    v = 1
    for i in range(k): v = v * (a - i) % p
    return v
def params(p, d, m):
    K = (p - d + 1) // 2
    J = (m * (K - 1) + d * m * (m - 1) // 2) // (2 * K - m) + 1
    rows = sum(J + K - 1 + k * d for k in range(m)); return K, J, rows, 2 * J * K
def matrix(p, coeffs, m, J=None, K=None):
    f = np.array(coeffs, np.int64) % p; d = len(f) - 1; c = (p - 1) // 2
    K0, J0, _, _ = params(p, d, m); K = K or K0; J = J or J0
    fp = pder(f, p); fk = [np.array([1], np.int64)]
    for k in range(1, m): fk.append(pmul(fk[-1], f, p))
    h = [np.array([1], np.int64)]
    for i in range(m - 1): h.append(padd(((c - i) % p) * pmul(fp, h[i], p) % p, pmul(f, pder(h[i], p), p), p))
    offs = np.cumsum([0] + [J + K - 1 + k * d for k in range(m)])
    M = np.zeros((offs[-1], 2 * J * K), np.int64)
    for a in range(K):
        for k in range(m):
            PR = None
            if a >= k:
                PR = np.zeros(a - k + 1, np.int64); PR[-1] = ff(a, k, p); PR = pmul(fk[k], PR, p)
            PS = np.zeros(1, np.int64)
            for i in range(k + 1):
                e = a - (k - i)
                if e < 0: continue
                mono = np.zeros(e + 1, np.int64); mono[-1] = math.comb(k, i) % p * ff(a, k - i, p) % p
                PS = padd(PS, pmul(pmul(fk[k - i], h[i], p), mono, p), p)
            for j in range(J):
                if PR is not None: M[offs[k] + j: offs[k] + j + len(PR), j * K + a] = PR
                M[offs[k] + j: offs[k] + j + len(PS), J * K + j * K + a] = PS
    return M, offs, J, K
def eliminate(M, p):
    """row echelon mod p (column-ordered). returns (echelon matrix, pivot columns)."""
    A = M.copy() % p; r = 0; piv = []; nr, nc = A.shape
    for c in range(nc):
        if r >= nr: break
        nz = np.nonzero(A[r:, c])[0]
        if not len(nz): continue
        i = r + nz[0]
        if i != r: A[[r, i]] = A[[i, r]]
        A[r] = A[r] * pow(int(A[r, c]), p - 2, p) % p
        b = r + 1 + np.nonzero(A[r + 1:, c])[0]
        if len(b): A[b] = (A[b] - np.outer(A[b, c], A[r])) % p
        piv.append(c); r += 1
    return A[:r], piv
def rank(M, p): return len(eliminate(M, p)[1])
def prefix_ranks(M, offs, p):
    """rank of each row-block prefix = number of pivot columns of M^T below offs[k+1]."""
    _, piv = eliminate(M.T.copy(), p); piv = np.array(piv)
    return [int(np.sum(piv < offs[k + 1])) for k in range(len(offs) - 1)]
def null_vector(M, p):
    E, piv = eliminate(M, p); nc = M.shape[1]; free = [c for c in range(nc) if c not in set(piv)]
    if not free: return None, len(piv)
    x = np.zeros(nc, np.int64); x[free[0]] = 1
    for i in range(len(piv) - 1, -1, -1):
        c = piv[i]; x[c] = (-(E[i, c + 1:] @ x[c + 1:])) % p
    return x, len(piv)
def build(p, coeffs, m):
    f = np.array(coeffs, np.int64) % p; d = len(f) - 1; c = (p - 1) // 2
    M, offs, J, K = matrix(p, coeffs, m); x, rk = null_vector(M, p)
    out = dict(p=p, d=d, m=m, J=J, K=K, rows=int(offs[-1]), cols=2 * J * K, rank=rk)
    if x is None: out.update(ok=False); return out
    assert not np.any((M @ x) % p), "null vector check failed"
    r = x[:J * K].reshape(J, K); s = x[J * K:].reshape(J, K); g = ppow(f, c, p)
    xs = np.arange(p, dtype=np.int64); fv = np.zeros(p, np.int64)
    for ci in f[::-1]: fv = (fv * xs + ci) % p
    sq = np.zeros(p, bool); sq[(np.arange(1, p) ** 2) % p] = True
    Sp, Sm, Z = xs[(fv != 0) & sq[fv]], xs[(fv != 0) & ~sq[fv]], int(np.sum(fv == 0))
    res = {}
    for sign, S in ((1, Sp), (-1, Sm)):
        A = np.zeros(1, np.int64)
        for j in range(J):
            term = padd(r[j], (sign * pmul(s[j], g, p)) % p, p)
            A = padd(A, np.concatenate([np.zeros(j * p, np.int64), term]), p)
        dA = deg(A); van = True; Bp = A.copy()
        for k in range(m):
            v = np.zeros(len(S), np.int64)
            for ci in Bp[::-1]: v = (v * S + ci) % p
            if np.any(v): van = False; break
            Bp = pder(Bp, p)
        res[sign] = (dA, van)
    ok = res[1][0] >= 0 and res[-1][0] >= 0 and res[1][1] and res[-1][1]
    capp, capm = res[1][0] // m, res[-1][0] // m
    up = 2 * capp + Z; lo = 2 * (p - Z - capm) + Z
    out.update(ok=ok, Z=Z, N_aff=2 * len(Sp) + Z, degA_plus=res[1][0], degA_minus=res[-1][0],
               B=max(up - p, p - lo) if ok else None)
    return out

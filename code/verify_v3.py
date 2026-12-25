#!/usr/bin/env python3
"""Checks for "Erdős #50, version 3" (tube bound log log(1/t)/log(1/t)).

Run:  python3 -I verify_v3.py            (all checks, about one minute)
      python3 -I verify_v3.py --sabotaje  (must FAIL: exit code 1)

What is checked, with the section of the note it supports:
  C1  Lemma 2 (tail): the exponential moment E exp(e^k R_k / 2) is computed
      exactly with all primes up to 10^7, plus the bound on the remaining tail;
      it must be at most e^{2(e-1)}.
  C2  Lemma 4 (optional stopping, (*)): exact enumeration of all 2^15
      configurations of the primes <= 47; P(B_N(beta), Z >= lam) is compared with
      (beta+1/2)/(lam+beta+1/2) on a grid.
  C3  Lemma 5 (bit flip): the identity
        P(B_K, B_q=1, Z in I) = P(B_K, B_q=0, Z+log q in I) / (q-1)
      is checked exactly by the same enumeration.
  C4  Mertens constants: max |M(y) - log y| and the window sum
        (K/2) * sum_{log q in J, log q > K} 1/(q-1) - |J|
      with real primes up to e^16; both must be bounded by the C_1 used.
  C5  Lemmas 5-6 with the constants of the text (C_1 = 2,
      N_1 = ceil(64(beta + 2 C_1)) + 12, D_0 = 90 + 256 C_1): checks N_1 <= D_0 a and
      iterates the worst case P(N) = min(1, 35a/N + P(N//2)/4) up to N = 10^6.
  C6  Order of magnitude (evidence, not proof): Monte Carlo with real primes up
      to e^16, exact Bernoulli(1/p) sampling; prints N P(B_N)/(beta+1/2).

--sabotaje replaces the factor 1/(q-1) by 1/q in C3; the check must then fail.
"""
import math
import sys
from fractions import Fraction
from itertools import product

import numpy as np

SABOTAJE = "--sabotaje" in sys.argv
OK = True


def report(name, ok, detail):
    global OK
    OK = OK and ok
    print(f"[{'OK' if ok else 'FALLO'}] {name}: {detail}")


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i:: i] = False
    return np.nonzero(s)[0]


# ---------------------------------------------------------------- C1 (tail)
def check_tail(P):
    bound = 2 * (math.e - 1)
    worst = 0.0
    for k in range(1, 13):
        lam = math.exp(k) / 2
        q = P[P > math.exp(k)].astype(float)
        a = -np.log1p(-1.0 / q)
        log_mgf = float(np.sum(np.log1p((np.exp(lam * a) - 1.0) / q)))
        # primes above 10^7: (e^{lam a_p}-1)/p <= (e-1) e^k / p^2, summed over n > 10^7
        log_mgf += (math.e - 1) * math.exp(k) / 1e7
        worst = max(worst, log_mgf)
    report("C1 cola", worst <= bound,
           f"max_k log E exp(e^k R_k/2) = {worst:.4f} <= 2(e-1) = {bound:.4f}")


# ------------------------------------------------------- C2/C3 (enumeration)
def check_enumeration(primes):
    """Exact model on the given primes: configuration c has probability
    w(c)/Q with Q = prod p and w(c) = prod_{B_p = 0} (p - 1), an integer."""
    n = len(primes)
    cfg = np.arange(2 ** n)
    bits = (cfg[:, None] >> np.arange(n)[None, :]) & 1          # bit i <-> primes[i]
    w = [1] * (2 ** n)
    for c in range(2 ** n):
        v = 1
        for i, p in enumerate(primes):
            if not (c >> i) & 1:
                v *= p - 1
        w[c] = v
    Q = math.prod(primes)
    assert sum(w) == Q
    logs = np.log(np.array(primes, dtype=float))
    inc = (bits - 1.0 / np.array(primes)) * logs
    Z = np.cumsum(inc, axis=1)                                     # Z(p_j)
    runmin = np.minimum.accumulate(np.minimum(Z, 0.0), axis=1)     # min over Z(1)=0, ..., Z(p_j)

    def total(mask):
        return sum(w[c] for c in np.nonzero(mask)[0])

    # C2: optional stopping (*), exact rationals
    worst, viol = 0.0, 0
    for beta in (0.0, 0.5, 1.0, 2.0, 3.0):
        for lam in (0.25, 0.5, 1.0, 2.0, 4.0, 8.0):
            lhs = Fraction(total((runmin[:, -1] >= -beta) & (Z[:, -1] >= lam)), Q)
            a = Fraction(beta) + Fraction(1, 2)          # beta, lam are dyadic: exact
            rhs = a / (Fraction(lam) + a)
            worst = max(worst, float(lhs / rhs))
            viol += lhs > rhs
    report("C2 parada opcional (*)", viol == 0,
           f"2^{n} configuraciones exactas, max P/cota = {worst:.3f}, violaciones = {viol}")

    # C3: bit flip identity P(B_K, B_q=1, Z in I) = P(B_K, B_q=0, Z + log q in I)/(q-1)
    viol, ncases = 0, 0
    for cut in (7, 13, 23):
        iK = sum(1 for p in primes if p <= cut) - 1                # last index <= cut
        for beta in (0.5, 1.5):
            BK = runmin[:, iK] >= -beta
            for iq, q in enumerate(primes):
                if q <= cut:
                    continue
                for lo, hi in ((-beta, 0.0), (-beta, 1.0), (0.0, 2.0), (-beta, 3.0)):
                    zN = Z[:, -1]
                    left = total(BK & (bits[:, iq] == 1) & (zN >= lo) & (zN < hi))
                    zs = zN + math.log(q)
                    right = total(BK & (bits[:, iq] == 0) & (zs >= lo) & (zs < hi))
                    ncases += 1
                    d = q if SABOTAJE else q - 1
                    viol += left * d != right
    report("C3 volteo de bit", viol == 0,
           f"{ncases} casos exactos (cortes 7, 13, 23; 2 betas; 4 ventanas), discrepancias = {viol}")


# ------------------------------------------------------------- C4 (Mertens)
def check_mertens(P, C1=2.0):
    logp = np.log(P.astype(float))
    M = np.cumsum(logp / P)
    # sup over y in [2, max]: M is constant on [p_j, p_{j+1}), log y increases
    hi = np.max(np.abs(M - logp))                      # at y = p_j
    nxt = np.append(logp[1:], math.log(float(P[-1])))
    hi = max(hi, float(np.max(np.abs(M - nxt))))       # just before p_{j+1}
    report("C4a Mertens bilateral", hi <= C1,
           f"max |M(y) - log y| = {hi:.4f} <= C_1 = {C1} para y <= {P[-1]}")
    # window sum: (K/2) * sum_{u < log q <= u + l, log q > K} 1/(q-1) - l <= 2 C_1
    inv = np.cumsum(1.0 / (P - 1.0))
    worst = -1e9
    for K in range(2, 16):
        for l in (0.5, 1.0, 2.0, 4.0, 8.0):
            for u in np.arange(K, 16 - l + 1e-9, 0.25):
                i0 = np.searchsorted(logp, u, side="right")
                i1 = np.searchsorted(logp, u + l, side="right")
                s = (inv[i1 - 1] - (inv[i0 - 1] if i0 > 0 else 0.0)) if i1 > i0 else 0.0
                worst = max(worst, K / 2 * s - l)
    report("C4b ventana", worst <= 2 * C1,
           f"max (K/2) sum 1/(q-1) - l = {worst:.4f} <= 2 C_1 = {2 * C1}")


# ----------------------------------------------------------- C5 (induction)
def check_induction(C1=2.0):
    """Lemmas 5-6 with the constants of the text:
    N1 = ceil(64 (beta + 2 C1)) + 12 and D0 = 90 + 256 C1."""
    D0 = 90 + 256 * C1
    worst = 0.0
    ok = True
    for beta in (0.0, 0.5, 2.0, 10.0, 50.0):
        a = beta + 0.5
        N1 = math.ceil(64 * (beta + 2 * C1)) + 12
        ok = ok and N1 <= D0 * a and N1 >= 12
        Pw = [1.0] * (10 ** 6 + 1)
        for N in range(1, 10 ** 6 + 1):
            Pw[N] = 1.0 if N < N1 else min(1.0, 35 * a / N + Pw[N // 2] / 4)
            r = Pw[N] * N / (D0 * a)
            worst = max(worst, r)
            ok = ok and r <= 1 + 1e-12
    report("C5 induccion", ok,
           f"C_1 = {C1}, D_0 = {D0:.0f}, N_1 <= D_0 a; peor caso hasta N=10^6: "
           f"max P*(N) N/(D_0 a) = {worst:.4f} <= 1")


# ------------------------------------------------------------- C6 (evidence)
def monte_carlo(P, samples=200_000, seed=20261223):
    rng = np.random.default_rng(seed)
    logp = np.log(P.astype(float))
    cumL = np.cumsum(np.log1p(-1.0 / P))          # log prod_{p <= p_i} (1 - 1/p)
    M = np.cumsum(logp / P)                       # M(p_i)
    negL = -cumL                                  # increasing
    Ns = list(range(4, 17, 2))
    betas = (1.0, 2.0, 4.0)
    # min Z over [1, e^N] for each sample and each N, via the chosen primes
    minZ = {N: np.zeros(samples) for N in Ns}
    lam = np.zeros(samples)                       # Lambda of chosen primes so far
    cur = np.full(samples, -1)                    # index of last chosen prime
    base = np.zeros(samples)                      # cumL at cur
    alive = np.ones(samples, dtype=bool)
    endidx = {N: np.searchsorted(logp, N, side="right") - 1 for N in Ns}
    while alive.any():
        idx = np.nonzero(alive)[0]
        u = rng.random(idx.size)
        target = -(base[idx] + np.log1p(-u))     # first i with -cumL[i] >= target
        nxt = np.searchsorted(negL, target, side="left")
        for N in Ns:
            e = endidx[N]
            inside = cur[idx] <= e        # segment (cur, nxt) starts inside [1, e^N]
            # Z decreases between chosen primes: its minimum on the segment is
            # at the prime just before the next chosen one, or at e^N
            j = np.minimum(nxt, e + 1) - 1
            zmin = lam[idx] - np.where(j >= 0, M[np.maximum(j, 0)], 0.0)
            sel = idx[inside]
            minZ[N][sel] = np.minimum(minZ[N][sel], zmin[inside])
        stop = nxt > endidx[Ns[-1]]
        go = idx[~stop]
        lam[go] += logp[nxt[~stop]]
        cur[go] = nxt[~stop]
        base[go] = cumL[nxt[~stop]]
        alive[idx[stop]] = False
    print("C6 evidencia (Monte Carlo, primos reales hasta e^16, "
          f"{samples} trayectorias): N P(B_N(beta))/(beta+1/2)")
    print("     N " + "".join(f"  beta={b:<4}" for b in betas))
    for N in Ns:
        row = "".join(f"  {N * np.mean(minZ[N] >= -b) / (b + 0.5):9.3f}" for b in betas)
        print(f"   {N:3d} {row}")


def main():
    P = primes_upto(10 ** 7)
    check_tail(P)
    check_enumeration([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47])
    P16 = P[P <= math.exp(16)]
    check_mertens(P16)
    check_induction()
    if not SABOTAJE:
        monte_carlo(P16)
    print("TODO OK" if OK else "HAY FALLOS")
    sys.exit(0 if OK else 1)


if __name__ == "__main__":
    main()

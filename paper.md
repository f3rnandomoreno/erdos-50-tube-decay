# Erdős Problem #50: the tube around the bounded-density set of the distribution of $\varphi(n)/n$ has $\nu$-mass $\ll\log\log(1/t)/\log(1/t)$ (partial result)

**Fernando Moreno Ruiz** · 23 December 2026 · partial result

## Main claim

Let $B_p$ ($p$ prime) be independent random variables with $\mathbb P(B_p=1)=1/p=1-\mathbb P(B_p=0)$. Put $a_p=\log\frac{p}{p-1}$ and $S=\sum_p B_p a_p$, and let $\nu$ be the law of $S$. Write $W_r(s)=(s-r,s+r)$, and for a set $F$ write $F_t=\{s:\operatorname{dist}(s,F)<t\}$.

**Theorem 1 (tube decay).** Fix $Y>0$ and $r_0>0$, and let
$$F=F_{Y,r_0}=\{s\in\mathbb R:\ \nu(W_r(s))\le 2Yr\ \text{ for all } r\in(0,r_0]\}.$$
There exist $C,t_0>0$ such that
$$\nu(F_t)\le C\,\frac{\log\log (1/t)}{\log (1/t)}\qquad\text{for all } 0<t<t_0 .$$

**Corollary 2 (gauge).** For $\gamma>1$ let $h_\gamma(r)=r\log(1/r)\,/\,(\log\log(1/r))^{\gamma}$ for $0<r<e^{-e}$. Then for every $\gamma>1$:

- (a) $\mathcal H^{h_\gamma}(E^+)=0$, where $E^+=\{s:\ 0<\liminf_{r\to0}\nu(W_r(s))/2r\le\limsup_{r\to0}\nu(W_r(s))/2r<\infty\}$.
- (b) $\mathcal H^{h_\gamma}(\mathcal X)=0$. Here $f(c)$ is the natural density of $\{n:\varphi(n)<cn\}$, and $\mathcal X$ is the set of $x\in[0,1]$ for which some $y>0$ satisfies `HasDerivWithinAt f y (Icc 0 1) x`. This is the notion of derivative in the Formal Conjectures statement `erdos_50` [FC50].

In particular $\mathcal H^{g}(E^+)=\mathcal H^{g}(\mathcal X)=0$ for $g(r)=r(\log 1/r)^\beta$ and every $\beta<1$.

The proof uses only Mertens' estimates, a cylinder lemma, optional stopping for one martingale, and a bit-flip comparison. It takes about two pages (§4).

**Status.** This is a partial result. It does **not** decide Problem #50.

1. *(Rigorous.)* A set can be $\mathcal H^{g}$-null and still be non-empty: every countable set is $\mathcal H^g$-null for every gauge $g$. So no bound of this kind can exclude a single point with finite positive derivative.
2. *(Heuristic.)* Read in branching terms, Theorem 1 bounds the number of level-$k$ dyadic windows meeting a fixed piece of $E^+$ by $C\,2^k\log k/k$. This suggests a mean offspring close to $2$ per window, and branching processes with such means can survive.

**What is new and what is not.**

- *Not new.*
  - **Qualitative decay.** $\nu(F_t)\to0$ follows from the singularity of $\nu$ (Erdős 1939). The set $F$ is closed, singularity gives $\nu(F)=0$, and so $\nu(F_t)\downarrow0$.
  - **The barrier idea** (Lemma 3): an upper density bound forces the partial sums $\Lambda(y)=\sum_{p\le y}B_p\log p$ to stay above $\log y-O(\log\log)$. It is in Italiano [It, `power_gain.md`, §2], at a single scale.
  - **The structure of Lemma 5.** Splitting according to whether a prime is selected in a block is the scheme of [It, §§3 and 6]. When none is selected, the barrier forces $Z$ to be large. When one is, a bit flip [It, eq. (8)] and a window sum apply. [It] bounds the first case with second moments and two-sided density bounds. Here the large values of $Z$ are bounded by optional stopping $(*)$, which needs only the lower barrier.
  - **The link with integers with dense divisors.** On the barrier event, the product of the selected primes has $e^{\beta+C_1}$-dense divisors (Remark 4.7.3). Combined with Saias's theorem [Sa97], this gives a bound of the same type with a higher power of $\log\log$.
  - **The cylinder lemma** (Lemma 1) is a variant of [T-AA, Lemme 4] and [B420, Lemma 1].
- *New, to our knowledge* (our search of the literature was limited).
  - **A bound for sets with only an upper density bound.** No bound of any explicit rate for $\nu\big((F_{Y,r_0})_t\big)$ seems to be in the literature. [It] needs two-sided bounds with a fixed tolerance, and its proof uses them essentially.
  - **The rate** of Theorem 1, $\log\log/\log$, with a self-contained proof that does not use the dense-divisor estimates.
  - **Corollary 2(a)** for $E^+$.
  - **Corollary 2(b)**, without the Guth–Maynard theorem.
  - **Relation to [It].** If the claims of [It] are confirmed, they imply Corollary 2(b) with a larger gauge, but neither Theorem 1 nor Corollary 2(a).
- *Credit.* The argument of §4.3–4.5 was found by an AI referee during the review of an earlier draft (see the AI-use statement). That draft proved a weaker rate by another route.

## 1. Relation to known results

- **Erdős [E39]** proved that $\nu$ is purely singular, so $f'=0$ almost everywhere and $\mathcal H^1(E^+)=0$. Conversely, Corollary 2(a) gives back the singularity of $\nu$ (Remark 4.7). We do not claim that this route is simpler.
- **Erdős [E74]** proved, for $\sigma(n)/n$, a uniform modulus of continuity $\ll 1/\log(1/r)$ for windows of length $r$, and stated it for $\varphi(n)/n$. In our notation this reads $\nu(W_r(s))\ll1/\log(1/r)$ for every $s$. He also asked in print whether the derivative of the distribution function of $\sigma(n)/n$ can take values other than $0$ and $\infty$. These results bound single windows, not the tube of $F$.
- **Toulmonde [T-AA]** proves the cylinder inequality (Lemme 4, §2.4), studies the modulus of continuity, and records Erdős's and Diamond–Rhoads' results (Théorème B).
- **Toulmonde [T-JNT]** proves uniform lower bounds for the increments: $G(t+\varepsilon t)-G(t)\gg H(\delta)F(\varepsilon)$ with $F(\varepsilon)=\varepsilon^{(2-\vartheta)/(1-\vartheta)}/\log(1/\varepsilon)$ and $\vartheta=0.525$. He conjectures a zero right derivative at every point of $E$.
  - Neither [T-AA] nor [T-JNT] treats Hausdorff measures of exceptional sets.
- **backlands420 [B420]** (EPD submission nup4rk, VERIFIED) proves that in every open subinterval of $(0,1)$, the irrational points with $D^+f=\infty$ have Hausdorff dimension $1$. This is complementary: the "infinite" set is large, while the bounded-density set has a thin tube.
- **Italiano [It]** (Zenodo 10.5281/zenodo.25532435, v1.1.0, EPD submission tagwck, UNVERIFIED; v1.0.0 is Zenodo 10.5281/zenodo.25507948, submission snbhaw, also UNVERIFIED).
  - It works with strata on which both one-sided densities lie in $[(1-\varepsilon_0)D,(1+\varepsilon_0)D]$ at all small scales.
  - It claims a tube decay $O(T^{-1-\delta})$ for such strata, with a non-effective $\delta>0$, and the gauge $r(\log 1/r)^{1+\delta/2}$ for the points with finite positive derivative. The proof uses Guth–Maynard.
  - Its §2 contains the barrier of our Lemma 3, at a single scale, from the upper bound alone.
  - Its §§3 and 6 use the same partition as our Lemma 5(b)–(c), and its eq. (8) is the bit flip of Lemma 5(c).
- **Integers with dense divisors** (Tenenbaum [Ten86], Saias [Sa97]). An integer whose prime factors $p_1\le p_2\le\cdots$ (with multiplicity) satisfy $p_j\le z\prod_{i<j}p_i$ for all $j$ is said to have $z$-dense divisors: the ratio of consecutive divisors is at most $z$ [Sa97, (4)].
  - Saias [Sa97, Théorème 1] proved that their number up to $x$ is $\asymp x\log z/\log x$ for $x\ge z\ge2$.
  - Remark 4.7.3 explains how they appear here. The proof of Theorem 1 does not use them.
- **EPD working report [EPD50]** (Erdős Problem a Day, `/report/50`, July 2026) gives a dense continuum of points with $D^+f=\infty$ and a cylinder lemma.

## 2. Inputs

**(R) Probabilistic representation** (Schoenberg; Erdős–Wintner; see [T-AA, §2.4, (16)–(17)]). We have $f(c)=\mathbb P(e^{-S}<c)$ for $c\in[0,1]$, and $f$ is continuous and strictly increasing on $[0,1]$. Hence $\nu$ has no atoms, and $f(x)=1-\nu((-\infty,\log(1/x)])$ for $x\in(0,1]$.

**Prime estimates** (Mertens 1874; see e.g. [Ten95]). The constants $c_M$ and $C_1\ge1$ are absolute.

- **(M0)** $\prod_{p\le x}(1-1/p)\ge c_M/\log x$ for $x\ge2$.
- **(M)** $\big|\sum_{p\le y}\frac{\log p}{p}-\log y\big|\le C_1$ for $y\ge1$. This is the two-sided form, and both sides are used.

  By (M), for every interval $J$ of length $\ell$,
  $$\sum_{\log p\in J}\frac{\log p}{p}\le \ell+2C_1 .$$
  Numerically $C_1=2$ suffices for $y\le e^{16}$ (§6, C4).

**Elementary facts.**

- $1/p<a_p\le 2/p$, and $(\log p)/p\le(\log 3)/3<1/2$.
- $\sum_{n>X}n^{-2}\le 2/X$ for $X\ge1$.
- $e^u-1\le(e-1)u$ for $u\in[0,1]$.

Let $\Omega_1$ be the almost sure event on which $S<\infty$.

## 3. Notation

For $y\ge1$:

- $\Lambda(y)=\sum_{p\le y}B_p\log p$;
- $M(y)=\sum_{p\le y}(\log p)/p$;
- $Z(y)=\Lambda(y)-M(y)=\sum_{p\le y}(B_p-1/p)\log p$.

$Z$ changes only at primes, and $Z(y)=0$ for $y<2$.

For $\beta\ge0$ and $N\ge0$, the **barrier event** is
$$B_N(\beta)=\{Z(y)\ge-\beta\ \text{ for all } 1\le y\le e^N\},\qquad P_\beta(N)=\mathbb P(B_N(\beta)).$$
Clearly $B_N(\beta)\subset B_K(\beta)$ for $K\le N$.

For an integer $k\ge1$:

- $m_k=\prod_{p\le e^k}p^{B_p}$, which is squarefree with $\log m_k=\Lambda(e^k)$;
- $A_m=\sum_{p\mid m}a_p=\log(m/\varphi(m))$;
- $R_k=\sum_{p>e^k}B_pa_p$, so that $S=A_{m_k}+R_k$ on $\Omega_1$.

## 4. Proofs

### 4.1 Cylinders

**Lemma 0.** For $0<\eta\le 1/2$, $\mathbb P(S<\eta)\ge c_1/\log(1/\eta)$, with $c_1=c_M/7$.

*Proof.*
1. Let $Q=\lceil 4/\eta\rceil$ and $T_{>Q}=\sum_{p>Q}B_pa_p$. Then $\mathbb E\,T_{>Q}\le\sum_{n>Q}2/n^2\le 2/Q\le\eta/2$, so $\mathbb P(T_{>Q}<\eta)\ge1/2$ by Markov's inequality.
2. The event $\{B_p=0\ \forall p\le Q\}$ is independent of $T_{>Q}$. By (M0) its probability is at least $c_M/\log Q$.
3. On the intersection of the two events, $S=T_{>Q}<\eta$.
4. Finally, $\log Q\le\log(5/\eta)\le 3.33\log(1/\eta)$. $\square$

**Lemma 1 (cylinder; variant of [T-AA, Lemme 4] and [B420, Lemma 1]).** For every squarefree $m$ and every $0<\eta\le1/2$,
$$\nu\big((A_m,A_m+\eta)\big)\ge \frac{c_1}{m\log(1/\eta)}.$$

*Proof.*
1. The event $\{B_p=1\ \forall p\mid m\}$ has probability $1/m$. It is independent of $S'=\sum_{p\nmid m}B_pa_p$.
2. On that event, $S=A_m+S'$ with $S'>0$ almost surely.
3. Since $S'\le S$, we have $\mathbb P(S'<\eta)\ge\mathbb P(S<\eta)$. Apply Lemma 0. $\square$

### 4.2 The tail

**Lemma 2.** For every integer $k\ge1$ and every $x>0$,
$$\mathbb P\big(R_k>x e^{-k}\big)\le e^{2(e-1)}e^{-x/2}.$$

*Proof.*
1. Put $\lambda=e^k/2$. For $p>e^k$ we have $\lambda a_p\le e^k/p<1$, so $e^{\lambda a_p}-1\le(e-1)e^k/p$.
2. By independence,
$$\mathbb E\,e^{\lambda R_k}=\prod_{p>e^k}\Big(1+\frac{e^{\lambda a_p}-1}{p}\Big)\le\exp\Big((e-1)e^k\sum_{n>e^k}n^{-2}\Big)\le e^{2(e-1)}.$$
3. Markov's inequality applied to $e^{\lambda R_k}$ finishes the proof. $\square$

### 4.3 The barrier

Fix $Y,r_0>0$, put $r_1=\min(r_0/4,\,1/4)$, and let $0<t<e^{-e}$. Put
$$L=\log(1/t),\qquad n=\lfloor L\rfloor,\qquad x=8\log L,\qquad G=\bigcap_{k=1}^{n}\{R_k\le xe^{-k}\}.$$
By Lemma 2, $\mathbb P(G^c)\le n\,e^{2(e-1)}L^{-4}\le 32\,L^{-3}$.

**Lemma 3 (barrier).** Let
$$\beta=\log L+\log x+\log(1/r_1)+\log^+\!\frac{8Y}{c_1}+1+C_1 .$$
If $L\ge e^{1/8}$, $\omega\in\Omega_1\cap G$ and $S(\omega)\in F_t$, then $\omega\in B_n(\beta)$.

*Proof.*
1. **Choice of $s_0$.** Since $\operatorname{dist}(S,F)<t$, there is $s_0\in F$ with $|S-s_0|<t$.
2. **Setup for one $k$.** Let $1\le k\le n$ with $r:=xe^{-k}\le r_1$.
   - Since $k\le L$, we have $e^{-k}\ge t$. Since $x\ge1$, we also have $t\le r$.
   - On $G$, $R_k\le r$. Hence $|A_{m_k}-s_0|\le R_k+|S-s_0|<2r$.
   - So $(A_{m_k},A_{m_k}+2r)\subset W_{4r}(s_0)$.
3. **Applying Lemma 1.** Use Lemma 1 with $\eta=2r\le1/2$, the condition $4r\le r_0$, and $s_0\in F$:
$$\frac{c_1}{m_k\log(1/2r)}\le\nu(W_{4r}(s_0))\le 8Yr .$$
   Since $\log(1/2r)<\log(1/r)\le k$, this gives
$$\Lambda(e^k)=\log m_k\ge k-\log x-\log k-\log^+\tfrac{8Y}{c_1}.$$
4. **Small $k$.** If instead $r>r_1$, then $k<\log(x/r_1)$, and trivially $\Lambda(e^k)\ge0>k-\log x-\log(1/r_1)$.
5. **Combining.** In both cases, and trivially for $k=0$, we get $\Lambda(e^k)\ge k-b$ for $0\le k\le n$, with $b=\beta-1-C_1$ (use $\log k\le\log L$).
6. **From integers to reals.** For $1\le y\le e^n$ let $k=\lfloor\log y\rfloor$. Then $\Lambda(y)\ge\Lambda(e^k)\ge\log y-1-b$, and $M(y)\le\log y+C_1$ by (M). So $Z(y)\ge-\beta$. $\square$

Consequently
$$\nu(F_t)\le\mathbb P\big(B_n(\beta)\big)+\mathbb P(G^c)\le P_\beta(n)+32L^{-3}.\tag{4.1}$$

### 4.4 Optional stopping

**Lemma 4.** For $\beta\ge0$, $N\ge0$ and $\lambda>0$,
$$\mathbb P\big(B_N(\beta),\ Z(e^N)\ge\lambda\big)\le\frac{\beta+1/2}{\lambda+\beta+1/2}\le\frac{\beta+1/2}{\lambda}.\tag{$*$}$$

*Proof.*
1. **The martingale.** List the primes $p_1<p_2<\cdots$ and let $\mathcal F_j=\sigma(B_{p_1},\dots,B_{p_j})$. Then $Z_j=Z(p_j)$, with $Z_0=0$, is an $(\mathcal F_j)$-martingale. Its increments $(B_{p_j}-1/p_j)\log p_j$ have mean $0$ and are $\ge-(\log p_j)/p_j>-1/2$.
2. **Stopping.** Let $\tau=\min\{j:Z_j<-\beta\}$ and $J=\pi(e^N)$. The stopped variable $Z_{J\wedge\tau}$ satisfies $\mathbb E\,Z_{J\wedge\tau}=0$ and $Z_{J\wedge\tau}\ge-\beta-1/2$.
3. **On the barrier event.** On $B_N(\beta)$ we have $\tau>J$, so $Z_{J\wedge\tau}=Z(e^N)$. Since $Z_{J\wedge\tau}+\beta+1/2\ge0$ everywhere,
$$(\lambda+\beta+1/2)\,\mathbb P\big(B_N(\beta),Z(e^N)\ge\lambda\big)\le\mathbb E\big[Z_{J\wedge\tau}+\beta+1/2\big]=\beta+1/2.\qquad\square$$

### 4.5 The recurrence

**Lemma 5.** Let $\beta\ge0$ and $N_1=\lceil 64(\beta+2C_1)\rceil+12$. For every integer $N\ge N_1$, with $K=\lfloor N/2\rfloor$,
$$P_\beta(N)\le\frac{35(\beta+1/2)}{N}+\frac{P_\beta(K)}{4}.$$

*Proof.* Split $B_N(\beta)$ into three events.

**(a) $Z(e^N)\ge N/32$.** By $(*)$ this has probability $\le32(\beta+1/2)/N$.

**(b) No prime $q\in(e^K,e^N]$ has $B_q=1$.**
1. Then $\Lambda(e^K)=\Lambda(e^N)$.
2. On $B_N(\beta)$, $\Lambda(e^N)=Z(e^N)+M(e^N)\ge N-\beta-C_1$, by (M).
3. Hence $Z(e^K)\ge N-\beta-C_1-(K+C_1)\ge N/2-\beta-2C_1\ge N/3$, because $N\ge6\beta+12C_1$.
4. Since $B_N(\beta)\subset B_K(\beta)$, $(*)$ at level $K$ bounds this case by $3(\beta+1/2)/N$.

**(c) $Z(e^N)\in I:=[-\beta,N/32)$ and some $q\in(e^K,e^N]$ has $B_q=1$.**
1. **Union bound.** We have $B_N(\beta)\subset B_K(\beta)$, and the event $B_K(\beta)$ depends only on $(B_p)_{p\le e^K}$. So
$$\mathbb P(\mathrm c)\le\sum_{e^K<q\le e^N}\mathbb P\big(B_K(\beta),\,B_q=1,\,Z(e^N)\in I\big).$$
2. **Flipping $B_q$.** Fix $q$. Flipping $B_q$ from $1$ to $0$ lowers $Z(e^N)$ by exactly $\log q$, does not change $B_K(\beta)$, and changes the probability by the factor $\frac{1-1/q}{1/q}=q-1$. Hence
$$\mathbb P\big(B_K(\beta),B_q=1,Z(e^N)\in I\big)=\frac{1}{q-1}\,\mathbb P\big(B_K(\beta),B_q=0,Z(e^N)+\log q\in I\big).$$
3. **Summing over $q$.** Summing and dropping the condition $B_q=0$,
$$\mathbb P(\mathrm c)\le\mathbb E\Big[\mathbf 1_{B_K(\beta)}\sum_{\substack{\log q\in I-Z(e^N)\\ \log q>K}}\frac1{q-1}\Big].$$
   For each $\omega$, the inner sum runs over $\log q$ in an interval of length $\ell=\beta+N/32$ and above $K$. There $\frac1{q-1}\le\frac2q\le\frac2K\frac{\log q}{q}$. So by (M) the inner sum is at most $\frac2K(\ell+2C_1)$.
4. **The factor $1/4$.** Since $K\ge(N-1)/2$ and $N\ge64(\beta+2C_1)+11$, we get $\frac2K(\beta+N/32+2C_1)\le\frac14$. Hence $\mathbb P(\mathrm c)\le P_\beta(K)/4$.

**Conclusion.** Adding (a), (b) and (c) gives the claim. $\square$

**Lemma 6 (induction).** Let $D_0=90+256C_1$. For every $\beta\ge0$ and every integer $N\ge1$,
$$P_\beta(N)\le D_0\,\frac{\beta+1/2}{N}.$$

*Proof.* Put $a=\beta+1/2$.
1. **The constants.** $N_1\le64\beta+128C_1+13$, so $N_1\le D_0a$. Also $N_1\ge12$ and $D_0\ge80$.
2. **Small $N$.** If $N<N_1$, then $P_\beta(N)\le1<N_1/N\le D_0a/N$.
3. **Large $N$, by strong induction.** For $N\ge N_1$, Lemma 5 and the bound for $K=\lfloor N/2\rfloor\ge(N-1)/2$ give
$$P_\beta(N)\le\frac{35a}{N}+\frac{D_0a}{2(N-1)}\le\frac{D_0a}{N},$$
   since $D_0(N-2)\ge70(N-1)$ for $N\ge12$ and $D_0\ge80$. $\square$

### 4.6 Proof of Theorem 1 and Corollary 2

**Theorem 1.**
1. For $L$ large, depending on $Y$ and $r_0$, we have $\beta\le2\log L$ and $n\ge L/2$.
2. By (4.1) and Lemma 6,
$$\nu(F_t)\le\frac{2D_0(2\log L+1/2)}{L}+\frac{32}{L^3}\le C\,\frac{\log\log(1/t)}{\log(1/t)}.\qquad\square$$

**Corollary 2(a).**
1. **Monotonicity of the gauge.** With $\ell=\log(1/r)$, $h_\gamma'(r)=(\log\ell)^{-\gamma}\big(\ell-1+\gamma/\log\ell\big)>0$ for $\ell>e$. So $h_\gamma$ is increasing on $(0,e^{-e})$, and $h_\gamma(r)\to0$ as $r\to0$.
2. **Decomposition.** For rational $y,Y>0$ and integers $k,M'\ge1$, let
$$E'=\{s\in[0,M']:\ 2yr\le\nu(W_r(s))\le2Yr\ \forall r\le1/k\}.$$
   Then $E'\subset F_{Y,1/k}$. Since $\nu$ is carried by $[0,\infty)$, $E^+\subset[0,\infty)$, and $E^+$ is contained in the countable union of the sets $E'$.
3. **Packing.** Take a maximal $2t$-separated set $\{s_i\}_{i\le N_t}\subset E'$; it is finite, since $E'$ is bounded.
   - The windows $W_t(s_i)$ are disjoint and lie in $(F_{Y,1/k})_t$.
   - For $t\le1/k$, each has mass $\ge2yt$ by the lower bound in $E'$.
   - By Theorem 1, $N_t\le C\log L/(2ytL)$.
4. **Covering.** By maximality, the intervals $[s_i-2t,s_i+2t]$ cover $E'$. For small $t$, $\log\frac1{4t}\le L$ and $\log\log\frac1{4t}\ge\frac12\log L$, so
$$\mathcal H^{h_\gamma}_{4t}(E')\le N_t\,h_\gamma(4t)\le\frac{2C}{y}\,2^{\gamma}\,(\log L)^{1-\gamma}\longrightarrow0\qquad(\gamma>1).$$
5. **Conclusion.** By countable subadditivity, $\mathcal H^{h_\gamma}(E^+)=0$. $\square$

The lower bound $2yr$ in $E'$ is needed. Without it the packing step fails: for example, $F_{Y,r_0}\supset(-\infty,-r_0)$, a set of $\nu$-mass $0$ and positive length.

**Corollary 2(b).**
1. The endpoints $\{0,1\}$ form a finite set, which is $\mathcal H^{h_\gamma}$-null.
2. At an interior point $x\in\mathcal X$, the derivative within $[0,1]$ is the ordinary derivative.
3. By (R), $G(s):=\nu((-\infty,s])=1-f(e^{-s})$, so $G'(\log\frac1x)=x\,f'(x)\in(0,\infty)$. Since $\nu$ has no atoms, $\nu(W_r(s))=G(s+r)-G(s-r)$. Therefore $\log\frac1x\in E^+$.
4. The map $s\mapsto e^{-s}$ is $1$-Lipschitz on $[0,\infty)$, and $h_\gamma$ is increasing. Hence $\mathcal H^{h_\gamma}(\mathcal X\cap(0,1))\le\mathcal H^{h_\gamma}(E^+)=0$. $\square$

The final statement ("in particular") holds because $r(\log1/r)^\beta\le h_\gamma(r)$ for small $r$ when $\beta<1$.

### 4.7 Remarks

1. **Singularity.**
   - Write $\nu=f_{ac}\,ds+\nu_s$. By Lebesgue's differentiation theorem, $\nu(W_r(s))/2r\to f_{ac}(s)$ at Lebesgue-almost every $s$, so $\{f_{ac}>0\}\subset E^+$ up to a null set.
   - Corollary 2(a) gives $\mathcal H^1(E^+)=0$, hence $f_{ac}=0$ almost everywhere.
   - This is not claimed to be new.
2. **Limits of this proof.**
   - The proof bounds $\nu(F_t)$ by $\mathbb P(B_n(\beta))$ with a barrier of depth $\beta\asymp\log L$. This depth comes from the factor $\log(1/\eta)$ in Lemma 1 and from the tail $x$.
   - Numerically $\mathbb P(B_N(\beta))\asymp(\beta+1/2)/N$ (§6, C6), so this reduction cannot give better than $\log\log(1/t)/\log(1/t)$.
   - Removing the $\log\log$ would need a barrier of bounded depth. Going below the gauge $r\log(1/r)$ would need information on how the density condition acts at each individual scale.
   - We have no theorem to either effect, and these remarks say nothing about the true size of $\nu(F_t)$.
3. **Dense divisors.**
   - On $B_N(\beta)$, let $q\le e^N$ be a selected prime.
   - Letting $y\uparrow q$ in $Z(y)\ge-\beta$ and using (M) gives $\sum_{p<q,\,B_p=1}\log p\ge\log q-\beta-C_1$. That is, $q\le e^{\beta+C_1}\prod_{p<q,\,B_p=1}p$.
   - So $\prod_{p\le e^N,\,B_p=1}p$ has $e^{\beta+C_1}$-dense divisors in the sense of [Ten86, Sa97].
   - Saias's upper bound for their number, together with the law $\mathbb P(\prod_{p\le e^N,B_p=1}p=m)=\prod_{p\le e^N}(1-1/p)/\varphi(m)$, also bounds $\mathbb P(B_N(\beta))$.
   - We found the route of §4.4–4.5 to give the better power of $\log\log$, and it is self-contained.

## 5. What this does not claim

- **It does not decide Problem #50** (Status, point 1).
- **The branching reading** is heuristic.
- **No claim about the true order of $\nu(F_t)$**, only an upper bound.
- **The constants are not explicit.** $C_1$ is Mertens' constant; $D_0$ is explicit in terms of $C_1$.

## 6. Code

Run `python3 -I code/verify_v3.py`. It needs Python ≥ 3.10 and NumPy and takes a few seconds. It prints one line per check and ends with `TODO OK`, exit code 0. Running it with `--sabotaje` replaces the factor $1/(q-1)$ by $1/q$ in C3; the script must then fail with exit code 1.

| Check | Supports | What it does |
|---|---|---|
| C1 | Lemma 2 | Computes $\log\mathbb E\,e^{e^kR_k/2}$ exactly over the primes up to $10^7$, plus a bound for the rest; result $\le0.366$, against the bound $2(e-1)$. |
| C2 | Lemma 4 | Exact rational enumeration of all $2^{15}$ configurations of the primes $\le47$; checks $(*)$ on a grid of $(\beta,\lambda)$. |
| C3 | Lemma 5(c) | The bit-flip identity, exactly, in the same model: 208 cases, 104 of them non-trivial. |
| C4 | (M) and Lemma 5(c) | $\max_{y\le e^{16}}\lvert M(y)-\log y\rvert=1.332$ and the window sum, with real primes. |
| C5 | Lemmas 5–6 | With the constants of the text ($C_1=2$, $N_1=\lceil64(\beta+2C_1)\rceil+12$, $D_0=90+256C_1$), checks $N_1\le D_0(\beta+1/2)$ and iterates the worst case of the recurrence exactly up to $N=10^6$. |
| C6 | Remark 4.7.2 (evidence only) | Monte Carlo with real primes up to $e^{16}$, 200 000 paths. $N\,P_\beta(N)/(\beta+1/2)$ stays between $0.88$ and $1.16$. |

The probabilistic steps (Lemmas 1–5) are proved in §4. The code tests them on finite models and on real primes; it does not replace the proofs.

## 7. Lean

`lean/RecurrenceBound.lean` (Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) proves the deterministic core of Lemmas 5–6, with no `sorry`. The theorems are:

- `case_b`: the arithmetic of case (b);
- `case_c`: the factor $\le1/4$ of case (c);
- `recurrence`: the assembly of the three cases;
- `rec_bound`: the strong induction of Lemma 6.

`lake env lean Auditoria.lean` prints `[propext, Classical.choice, Quot.sound]` for each.

The probabilistic inputs are hypotheses of these theorems and are **not** formalized: $(*)$, the bit-flip identity, Mertens' estimate, Lemmas 1–3, and the packing argument. See `lean/README.md` and `lean/compilacion.txt`.

## 8. Suggested first check

Lemma 5(c), the bit flip and the window sum, then Lemma 3. Everything else is standard.

## References

- **[B420]** backlands420, *The points where Schoenberg's function has infinite upper right Dini derivative have full Hausdorff dimension in every interval*, Erdős Problem a Day submission nup4rk (22 Dec 2026), verdict VERIFIED.
- **[E39]** P. Erdős, On the smoothness of the asymptotic distribution of additive arithmetical functions, *Amer. J. Math.* 61 (1939), 722–725.
- **[E74]** P. Erdős, On the distribution of numbers of the form $\sigma(n)/n$ and on some related questions, *Pacific J. Math.* 52 (1974), 59–65.
- **[EPD50]** Erdős Problem a Day, *Erdős problem #50 — working report*, `/report/50` (July 2026).
- **[Er95]** P. Erdős, Some of my favourite problems in number theory, combinatorics, and geometry, *Resenhas IME-USP* 2 (1995), 165–186 (problem on p. 171; \$250).
- **[FC50]** Formal Conjectures, `ErdosProblems/50.lean`, theorem `erdos_50`.
- **[It]** F. Italiano, *A uniform power gain for fixed-tolerance strata (Erdős 50)*, Zenodo 10.5281/zenodo.25532435, v1.1.0 (Erdős Problem a Day submission tagwck, UNVERIFIED). Earlier version: Zenodo 10.5281/zenodo.25507948, v1.0.0 (submission snbhaw, UNVERIFIED). We cite `proofs/power_gain.md`, §2 and eq. (8).
- **[Sa97]** E. Saias, Entiers à diviseurs denses 1, *J. Number Theory* 62 (1997), 163–191, doi:10.1006/jnth.1997.2057. Théorème 1 (p. 165) and identity (4) (p. 167); consulted in the original.
- **[T-AA]** V. Toulmonde, Module de continuité de la fonction de répartition de $\varphi(n)/n$, *Acta Arith.* 121 (2006), 367–402.
- **[T-JNT]** V. Toulmonde, Sur les variations de la fonction de répartition de $\varphi(n)/n$, *J. Number Theory* 120 (2006), 1–12, doi:10.1016/j.jnt.2005.10.015.
- **[Ten86]** G. Tenenbaum, Sur un problème de crible et ses applications, *Ann. Sci. École Norm. Sup.* (4) 19 (1986), 1–30. Cited through [Sa97].
- **[Ten95]** G. Tenenbaum, *Introduction à la théorie analytique et probabiliste des nombres*, Soc. Math. France, 1995.

## AI-use statement

The mathematics, code and Lean in this submission were produced by AI agents under the direction of Fernando Moreno Ruiz. All agents were Anthropic Claude models run through Claude Code: a coordinating session (Claude Opus 5.5) and subagents run with the Claude Code `opus` or `sonnet` model settings.

- **Earlier drafts.** Subagents drafted and cross-examined two earlier proofs with weaker rates. One went through a theorem of Saias on integers with dense divisors.
- **Origin of the present proof.** An independent referee subagent (`sonnet` setting) found the present proof of Theorem 1 while reviewing the second draft.
- **Checks.** The coordinating session checked the proof step by step. A second, independent `sonnet` subagent read it adversarially and wrote its own numerical tests. Its remarks are incorporated: the two-sided form of (M), and the lower density bound in the packing step.
- **Code and Lean.** The coordinating session wrote `verify_v3.py` and `RecurrenceBound.lean`.
- **What Fernando did.** He asked for a prize problem to be selected and worked on, and supplied copies of [T-JNT] and [Sa97].
- **No human review.** No human mathematician has reviewed the proofs.

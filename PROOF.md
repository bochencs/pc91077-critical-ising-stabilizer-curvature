# PC-091077. The full critical Ising curvature

## 1. Result and reduction

The answer is yes. For even $N$ in the question,
\[
 b_N\longrightarrow \frac{c_*}{2},\qquad
 c_N=4b_{2N}-2b_N\longrightarrow c_* .
\]

We use the finite determinant reduction of Zhang and Cui [ZC, §§2–5].
Their growing-band result is sufficient once we have the tail bound below.
We also give a separate proof of convergence on fixed bands.
This removes the need for growing-degree Pfaffian estimates.

Write $x=(x_1,\ldots,x_N)$, $V_{ik}=x_i^k$ for $0\le k<N$,
$\Delta=\det V$, and $Z_N=(2N)!/2^N$.
Take product uniform measure on the circle or on the $2N$-th roots of unity.
Weight it by $|\Delta|^4/Z_N$.
Write $\mathbb E_c,\mathbb E_g$ for these two expectations.
The circle normalization follows from [JM, (4.9)].
The grid normalization is the same since $|\Delta|^4$ has each frequency
between $-2N+2$ and $2N-2$. Repeated points have weight zero.
Thus forgetting order gives the grid law in [ZC].

Put $\bar k=N-1-k$, $d_k=1+\min(k,\bar k)$,
\[
 L=V^{-1}\operatorname{diag}(x_i^N)V,\qquad
 t_k=\frac1{4N}\cot\frac{\pi(k+1/2)}N .
\]
On the grid $L_{\bar k,\bar l}=\overline{L_{kl}}$.
Our main estimate is
\[
 \mathbb E_g|L_{kl}|^2\le C\frac{\log(2+M)}{\sqrt M},
 \qquad M=\max(d_k,d_l).
 \tag{1}
\]
All constants in (1) are absolute. This estimate covers both pairs of ends
and the middle, uniformly in the size of the system.

For a band $I_K=\{k:d_k\le K\}$ let $T$ have diagonal $t_k$ there
and zero elsewhere. The exact formula from [ZC, §4] reads
\[
 b_N^{(K)}=-2\operatorname{tr}T^2
 -8\mathbb E_g(\operatorname{tr}LT)^2
 +2\mathbb E_g\operatorname{tr}((LT)^2).
 \tag{2}
\]
Here $b_N=b_N^{(N/2)}$ and the coefficient convention is half the second derivative.

Indeed, after removing constant factors the fourth-power sum uses
$R=\det(\cos\Theta-iL\sin\Theta)$.
The diagonal angles are odd, with $\Theta'(0)=T$.
Reversing indices after complex conjugation shows $R$ is real.
The shift $x_i\mapsto e^{\pi i/N}x_i$ negates every $L_{kk}$.
Expanding $\log\mathbb E_g R^4$ gives (2).

By (1), Cauchy–Schwarz and $|t_k|\le C/d_k$, the omitted part of
$\operatorname{tr}LT$ has $L^2$ norm at most
$C K^{-1/4}\sqrt{\log(2+K)}$. The full norm is bounded uniformly.
For the last term of (2), the absolute sum over omitted pairs is at most
\[
 C\sum_{m>K}\frac{\log(2+m)}{m^{3/2}}\sum_{j\le m}\frac1j.
\]
The first term has error $O(1/K)$. Consequently
\[
 \sup_{N\ {\rm even},\,N\ge 2K}
 |b_N-b_N^{(K)}|
 \le C K^{-1/4}\sqrt{\log(2+K)} .
 \tag{3}
\]
In this supremum we keep $N\ge4$. In particular any $K\to\infty$ with
$K\le N/2$ gives the same limit as the full band.

## 2. An exact formula for the two possible frequency shifts

Write $\Delta^\pm_{kl}$ for the determinant replacing column $k$ of $V$
by $(x_i^{l\pm N})_i$, and set $F_\pm=\Delta\Delta^\pm_{kl}$.
Expanding the replaced column gives
\[
 F_\pm=\sum_i x_i^{\pm N}A_i,\qquad
 A_i=(-1)^{i+k+1}x_i^l \Delta\det V_{\widehat i,\widehat k}.
\]
Each exponent of each $A_i$ lies in $[0,2N-2]$.
The $A_i$ are homogeneous of the same total degree.

Denote unweighted product $L^2$ norms by $\|\cdot\|_g,\|\cdot\|_c$.
Then
\[
 Z_N\mathbb E_g|L_{kl}|^2=\|F_+\|_g^2
 =\|F_+\|_c^2+\|F_-\|_c^2-\sum_i\|A_i\|_c^2 .
 \tag{4}
\]
Cramer's rule proves the first equality. To prove the second, consider
$x_i^N x_j^{-N} A_i\overline{A_j}$ for $i\ne j$.
Every grid-surviving frequency vanishes off $i,j$.
Its two remaining components lie in $\{0,2N\}$ and $\{0,-2N\}$, respectively.
They sum to zero by homogeneity. The zero vector contributes the continuous
integral. The vector $2N(\mathbf e_i-\mathbf e_j)$ contributes the continuous
integral with $N$ replaced by $-N$ in the two prefactors.
The diagonal terms have only their zero frequency and occur twice in the
two circle norms. Subtracting one copy gives (4).

Reflecting every exponent $a$ of $\Delta^-_{kl}$ to $N-1-a$ preserves its
pointwise modulus and gives $|\Delta^+_{\bar k,\bar l}|$.
Thus it suffices to bound two ordinary circle norms, except for a logarithm
that we refine in §5.

## 3. Circle norms in the Jack basis

For a homogeneous symmetric function $H$ of degree $D$, let
$\|H\|_{\mathcal G}^2$ be its mean square when the power sums $p_j$
are independent centered circular complex Gaussians with
$\mathbb E|p_j|^2=j/2$. This is the scalar product [JM, (4.1)] with
$\alpha=1/2$, by the elementary complex Gaussian moments.

For $0\le D<2N$ we claim
\[
 \mathbb E_c |H(x)|^2\le C\|H\|_{\mathcal G}^2
 \begin{cases}
 \sqrt{N/(N-D+1)},&D\le N,\\
 N/\sqrt{2N-D+1},&N<D<2N.
 \end{cases}
 \tag{5}
\]
Indeed [JM, (4.3), Lemma 4.2] diagonalize both forms in the same
Jack basis. Terms with more than $N$ rows vanish on the circle with
$N$ particles. On the remaining partitions $\lambda$, the ratio of the
two squared norms is
\[
 \prod_{(i,j)\in\lambda}\frac{N+(j-1)/2-i+1}{N+j/2-i}.
\]
A column of height $h$ contributes at most
$u(h)=\prod_{i=1}^h(N-i+1)/(N-i+1/2)$.
The successive ratios $u(h+1)/u(h)$ increase.
Transferring one box from a shorter nonempty column to a taller nonfull
one can only increase the resulting product of upper bounds.
Hence it is at most $u(D)$ for $D\le N$ and $u(N)u(D-N)$ otherwise.
The bound $u(h)\le C\sqrt{N/(N-h+1)}$ follows by summing logarithms,
using $-\log(1-1/(2j))=1/(2j)+O(j^{-2})$. This proves (5).

For fixed degree these ratios tend to one on all partitions.
Different degrees are orthogonal by rotation.
In particular the moments of any fixed polynomial in the positive and
negative power sums converge, with $p_{-j}=\overline{p_j}$,
to their Gaussian moments.

## 4. Gaussian estimate for a hook

Let $P(u)=\prod_i(1-u x_i)$, interpreted in symmetric functions as
$\exp(-\sum_{j\ge1}p_j u^j/j)$. Define
\[
 H_{qp}=[u^q v^p]\frac{1-P(u)/P(v)}{u-v},
 \qquad q,p\ge0,\quad D=q+p+1.
\]
The quotient $\Delta^+_{kl}/\Delta$ is $H_{N-1-k,l}$.
For example, dividing $z^{N+l}$ by
$z^NP(1/z)$ gives quotient $\sum_{j=0}^l z^{l-j}[v^j]P(v)^{-1}$.
The coefficient of $z^k$ in the remainder is
$-\sum_{i=q+1}^D [u^iv^{D-i}]P(u)/P(v)$ for $q=N-1-k$.
The sum over all $i$ is zero, so this equals the sum over $0\le i\le q$
with a positive sign, precisely $H_{qp}$.

We prove
\[
 \|H_{qp}\|_{\mathcal G}^2
 \le C\frac{\log(2+\min(p,q))}{\sqrt{(q+1)(p+1)}} .
 \tag{6}
\]
The sign change $p_j\mapsto-p_j$ preserves the Gaussian law and sends
$H_{qp}$ to $-H_{pq}$. Assume $q\le p$.

Set $a_j=[x^j](1-x)^{-1/2}$ and $b_j=[x^j](1-x)^{1/2}$.
We have $a_j\le C/\sqrt{j+1}$, $a_j$ decreasing, and
$b_j<0$, $|b_j|\le C j^{-3/2}$ for $j\ge1$.
The Gaussian expectation of $P(u)/P(v)$ times its coefficientwise
conjugate at $(U,V)$ equals
\[
 \frac{\sqrt{(1-uV)(1-vU)}}{\sqrt{(1-uU)(1-vV)}} .
\]
Extract both sums over $0\le i\le q$. Group terms according to the powers
$k,l$ of $uU,vV$ in the denominator expansion. The result is
\[
 \|H_{qp}\|_{\mathcal G}^2
 =\sum_{k=0}^q a_k\sum_{l=0}^{D-k}a_l
 \sum_{\substack{u'+v'=D-k-l\\0\le u',v'\le q-k}} b_{u'}b_{v'} .
 \tag{7}
\]
Write $s=q-k$, $d=D-k-l$. For $d\le s$ the inner sum is
$\mathbf 1_{d=0}-\mathbf 1_{d=1}$.
When $s\ge1$ these contributions together are nonpositive, since $a_l$
decreases. When $s=0$ they give just $a_q a_{p+1}$ including the outer weight.

The remaining nonzero terms have $d=s+h$ with $1\le h\le s$.
Then $l=p+1-h$ and the inner sum is at most $C s^{-3/2}h^{-1/2}$.
Indeed both indices are at least $h$ and one is at least $s/2$.
Summing the bound for the other index gives $C h^{-1/2}$.
Also
\[
 \sum_{h=1}^s a_{p+1-h}h^{-1/2}
 \le C\sqrt{s/(p+1)} .
\]
For $s\le(p+1)/2$ bound each $a_{p+1-h}$ directly.
Otherwise split the sum at $(p+1)/2$ and bound it by a constant.
Thus the remaining terms in (7) are bounded by
$C(p+1)^{-1/2}\sum_{s=1}^q a_{q-s}/s$.
Splitting at $q/2$ proves (6).

## 5. Proof of the uniform estimate

By reflection it suffices to consider two cases.

First suppose $k,l<N/2$. The two circle quotients in (4) correspond to
$(q,p)=(N-1-k,l),(k,N-1-l)$ with degrees $N+l-k,N+k-l$.
Combining (5) and (6) gives the upper bound
\[
 C\log(2+M)\left[
 \frac1{\sqrt{(l+1)(1+(k-l)_+)}}
 +\frac1{\sqrt{(k+1)(1+(l-k)_+)}}
 \right].
\]
Both products under the roots are at least $M$.

Now suppose $k=\bar a$, $l=b$ with $a,b<N/2$. Then $M=1+\max(a,b)$.
The first quotient has $(q,p)=(a,b)$ and degree $a+b+1<N$.
Its squared norm is at most $C\log(2+M)/\sqrt M$, since
$(1+\min(a,b))(N-a-b)\ge cN$.
For this inequality use $N-a-b\ge N/4$ if the smaller index is below $N/4$,
and $N-a-b\ge2$ otherwise.
The reflected quotient has $(q,p)=(N-1-a,N-1-b)$ and degree $2N-1-a-b$.
Its squared norm is at most $C\log(2+N)/\sqrt M$.
This proves (1) for $M\ge N^{1/3}$, and already suffices for a polynomially
growing cutoff as in [ZC].

For smaller $M$ we work with $F_+$ directly. Split it into $F_0+F_1$,
according as all exponents are below $2N$ or at least one is $\ge2N$.
Only one coordinate can reach $2N$, since only one row uses the replaced column.
The possible high exponents are $2N,\ldots,2N+b-1$.
For a given frequency vector modulo $2N$, a high coordinate must have
residue below $b$. There are at most $b$ other coordinates with such residues
in any contributing monomial. Indeed their exponents already lie below $b$,
and their powers from $\Delta$ form a subset of $\{0,\ldots,b-1\}$ without repetition.
Thus at most $b+1$ exponent vectors from $F_1$ can fold to any one frequency.
By Parseval and Cauchy–Schwarz,
\[
 \|F_+\|_g^2\le 2\|F_+\|_c^2+2(b+1)\|F_1\|_c^2 .
 \tag{8}
\]
For a fixed high coordinate $x_i$, expand as in §2.
The cofactor of the replaced column on the remaining $N-1$ variables is,
up to sign, their Vandermonde times their elementary symmetric function $e_a$.
This follows by expanding $\prod_{j\ne i}(x_i-x_j)$ in the ordinary Vandermonde.
The other Vandermonde contributes its top $b$ coefficients, giving $e_h$
for $0\le h<b$. Hence, with circle expectation at size $N-1$,
\[
 Z_N^{-1}\|F_1\|_c^2
 =\frac{NZ_{N-1}}{Z_N}\sum_{h=0}^{b-1}\mathbb E_{c,N-1}|e_a e_h|^2 .
 \tag{9}
\]
The prefactor is $1/(2N-1)$. For $M<N^{1/3}$, (5) at size $N-1$
costs a bounded factor, since the degree is $a+h\le2N^{1/3}$ for large $N$.
The Gaussian squared norm is at most one. Indeed it is
$\sum_{i\le\min(a,h)} a_{a-i}a_{h-i}a_i^2$ by expanding the four pair factors.
Use $a_j\le1$ and $\sum_{i=0}^a a_{a-i}a_i=1$.
Here $a_j$ denotes the binomial coefficient from §4.
The extra term in (8), divided by $Z_N$, is therefore
$O(M^2/N)=O(M^{-1})$. This completes (1), enlarging constants at bounded $N$.

## 6. Fixed modes on the grid

We include a proof independent of the quantitative comparison in [ZC, §6].
Write $e=\prod_i x_i$. If $P_0$ is any fixed polynomial in finitely many
$p_{\pm j}=\sum_i x_i^{\pm j}$ and $r\in\{0,2,-2\}$, then
\[
 \mathbb E_g(e^rP_0)=\mathbb E_c(e^rP_0)+O_{P_0}(1/N).
 \tag{10}
\]

To see this, pair $U=\Delta^2 e^rP_0$ with $V_0=\Delta^2$ in unweighted
product measure. Their frequencies lie in $[-d,2N-2+d]^N$ for a fixed
integer $d\ge2$. Call a monomial exceptional if some exponent lies
outside $[2d,2N-2-2d]$. The grid pairing and the circle pairing can
differ only between exceptional monomials on both sides. In fact two
distinct exponents in the larger range congruent modulo $2N$ are both
near endpoints.

The number of exponent vectors folding to a given residue vector is bounded
by a constant depending only on $d$, for large $N$.
In every monomial the exponent vector is a sum of two permutations of
$0,\ldots,N-1$ plus shifts of magnitude at most $d$.
An exceptional coordinate must use an entry of the first permutation within
$3d$ of one of its ends. There are only $O(d)$ such coordinates.
Every coordinate with two possible lifts in the larger range is exceptional
in every lift. Thus the total number of lifts on the support is $2^{O(d)}$.

For either polynomial the squared circle norm of the exceptional part is
$O_{P_0}(NZ_{N-1})$. For one specified coordinate expand
$\prod_{j\ne i}(x_i-x_j)^2$ and the fixed polynomial in powers of $x_i$.
The finitely many extreme coefficients, after removing the remaining
Vandermonde squared, are finite sums of fixed power-sum polynomials in
the other variables times powers of their product. Indeed the leading
coefficients use bounded-degree elementary symmetric functions and the
trailing ones use their inverses in the variables, up to a common monomial.
Their squared norms under the $(N-1)$-particle circle law are bounded by §3.
Sum over the $N$ choices of the coordinate.
Parseval and the bounded multiplicity just proved give the same order on the
grid. Cauchy–Schwarz in the two pairings, divided by $Z_N$, proves (10).

By rotation the circle expectation on the right of (10) vanishes for
$r=\pm2$ at large $N$. For $r=0$ it converges to the Gaussian moment by §3.

## 7. Identification of the limit

We spell out the last step to fix the signs and the exchanged indices
in [ZC, §§5, 11–12]. Write
\[
 C(u,v)=\frac{\bar P(u)}{P(v)(1-uv)},\qquad
 B(u,v)=\frac{1-\bar P(u)/\bar P(v)}{u-v},
\]
where bars on series conjugate coefficients. Subscripts denote coefficients.
Interpolation as in §4 gives $L_{kl}=(-1)^{N+1}e C_{kl}$.
Also $L_{k,\bar l}=B_{kl}$ since on the grid
$x_i^{N+\bar l}=x_i^{-1-l}$ and $B(u,v)$ interpolates $1/(u-v)$
in $u$ at all $x_i$. Every fixed coefficient of $B,C$ is a fixed polynomial
in the signed power sums.

For fixed $K$ apply (10) to (2) and use $t_k\to w_k=1/[2\pi(2k+1)]$
at the low end. Same-end terms carry $e^{\pm2}$ and disappear. The other
terms give
\[
 \lim_{N\to\infty} b_N^{(K)}
 =-4\sum_{k<K}w_k^2
  +16\sum_{k,l<K} w_k w_l S_{kl}
  -4\sum_{k,l<K} w_k w_l J_{kl},
\]
where $S_{kl}=\mathcal G(C_{kk}\overline{C_{ll}})$ and
$J_{kl}=\mathcal G(B_{kl}\overline{B_{lk}})$.
The series after removing $K$ converge absolutely by (1) and Cauchy–Schwarz,
or by (6) and the expression for $S_{kl}$ below.
Equation (3) identifies their sum with $\lim b_N$.

For clarity, set $A=\sqrt{(1-r^2)(1-t^2)}$, $D=|1-rt e^{i\phi}|$,
and average over uniform $\phi$.
Gaussian pairing gives
\[
 S_{kl}=\sum_{i\le\min(k,l)} a_{k-i}a_{l-i}a_i^2,\qquad
 \sum_{k,l\ge0} S_{kl}r^{2k}t^{2l}=\left\langle\frac1{AD}\right\rangle .
\]
For $B(u,v)\overline B(U,V)$ the paired kernel is $1/[a(a+b)]$ with
$a^2=(1-uU)(1-vV)$, $b^2=(1-uV)(1-vU)$ and roots starting at one.
Indeed the numerator before dividing by $(u-v)(U-V)$ is $b/a-1$.
At $(u,v,U,V)=(re^{i\phi},t,t,re^{-i\phi})$, averaging extracts the
exchanged coefficients since the two pairs have equal total degrees.
Thus
\[
 \sum_{k,l\ge0} J_{kl}r^{2k}t^{2l}
 =\left\langle\frac1{D(D+A)}\right\rangle .
\]
These identities hold inside the unit bidisk by the binomial expansions
and removable divided differences. Absolute summability with weights
$w_k w_l$ permits termwise integration over $0<r,t<1$.
Using $2\pi w_k=\int_0^1 r^{2k}\,dr$ and
$\langle D^{-2}\rangle=(1-r^2t^2)^{-1}$, we obtain
\[
 2\lim_{N\to\infty} b_N
 =\frac{2}{\pi^2}\int_0^1\!\!\int_0^1
 \left\langle
 \frac4{AD}-\frac1{D(D+A)}-\frac1{D^2}
 \right\rangle dr\,dt=c_* .
\]
The last equality follows by subtracting the fractions.
This proves the requested limit for the coefficient taken at each finite size.

## References

[ZC] Xinglang Zhang and Zhiqing Cui, *Critical Ising magic: a growing band of modes*,
proposal and partial result for PC-091077, §§2–5 and 11–12.

[JM] Tiefeng Jiang and Sho Matsumoto, *Moments of traces of circular beta-ensembles*,
Annals of Probability **43** (2015), 3279–3336,
arXiv:1102.4123v2, equations (4.1), (4.3), (4.9) and Lemma 4.2.


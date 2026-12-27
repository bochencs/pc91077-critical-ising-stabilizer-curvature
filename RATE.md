# A finite-size error bound for PC91077

Use [the full-band proof](PROOF.md), especially (1), (3)–(7), with the same notation throughout. Its version d920642c4657 agrees with the independent analytic check, including the two-sided exceptional projection in its §6. I checked the [problem statement](https://openrsi.foundation/openrsi-physics/data/commons/p/4553.json) under PC-091077. In particular both coefficients in the following estimate are taken before the size limit.

For all even \(N\ge4\),
\[
 |b_N-c_*/2|+|c_N-c_*|\le C N^{-1/6}\sqrt{\log(2N)} .               \tag{R1}
\]
This argument uses no estimate from the growing-band theorem in the original proposal.

## 1. Replacing the grid

Take \(K=\lfloor N^{2/3}\rfloor\), restricting to \(N\) large so that \(2K\le N/2\). For \(k,l<K\), write
\[
 u=k+1,\quad v=l+1,\quad M=\max(u,v),\quad m=\min(u,v),\quad
 \ell_y=\log(2y),\quad B(y)=y^{-1/4}\sqrt{\ell_y}.
\]
Use the following three polynomials or Laurent polynomials in the paired integrals,
\[
 X_{kl}=F^+_{kl},\qquad Y_{kl}=F^-_{\bar k,\bar l},
 \qquad Z_{kl}=F^+_{\bar k,l}.
\]
Here \(F^\pm_{kl}=\Delta\Delta^\pm_{kl}\) as in §2 of the full-band proof. Normalize all inner products and squared norms by \(Z_N\). Use subscripts \(g,c\) for grid and circle. Each polynomial has both norms at most \(C B(M)\). For the grid use (1) there. For the circle apply (5)–(6) there to the hook \((q,p)=(N-1-k,l)\) for \(X,Y\) after reflection of \(Y\), and \((q,p)=(k,l)\) for \(Z\).

For a polynomial \(A\) let \(A_0\) consist of its frequencies in \([0,2N-1]^N\). Put
\[
 \delta(A)=\|A-A_0\|_g+\|A-A_0\|_c .
\]
We claim that for all three choices, with indices in the displayed order,
\[
 \delta(A)\le C N^{-1/2} v^{3/4}u^{-1/4}\sqrt{\ell_m}.             \tag{R2}
\]
For \(X,Z\), a coordinate exceeding the box has exponent \(2N+j\) with \(0\le j<l\), and can occur only in the row using the replaced column. Its coefficient is the complementary Vandermonde squared times elementary symmetric functions \(e_{l-1-j}\) and \(e_{N-1-k}\) or \(e_k\), up to sign. On the circle in \(N-1\) variables \(|e_{N-1-k}|=|e_k|\). For \(Y\), conjugation followed by multiplication by \(\prod_i x_i^{2N-2}\) gives \(X\) up to sign. Its frequencies below zero correspond to \(X\) frequencies at least \(2N-1\), one layer more than for \(X\). After conjugation and this translation they run from \(2N-1\) to \(2N+l-1\). Their projected norms use the same coefficients, now with \(0\le l-1-j\le l\). The projection for \(Y\) has no high positive frequencies.

For \(0\le h\le l\) we have
\[
 \mathbb E_{c,N-1}|e_h e_k|^2
 \le C\sum_{i\le\min(h,k)} a_{h-i}a_{k-i}a_i^2
 \le \frac{C\ell_m}{\sqrt{u(h+1)}}.                               \tag{R3}
\]
The first inequality is JM comparison (5) at degree \(h+k\le2K\). In the last sum, split at half the smaller index \(s=\min(h,k)\). The first portion costs a harmonic sum divided by \(\sqrt{u(h+1)}\). For the second, put \(t=\max(h,k)\) and \(j=s-i\). Use \((1+t-s+j)(1+s)\ge(1+t)(1+j)\), then sum \(1/(1+j)\). This proves (R3).

Summing over coordinates and \(h\) gives
\(\|A-A_0\|_c^2\le C \ell_m\sqrt{v/u}/N\)
because \(NZ_{N-1}/Z_N=1/(2N-1)\). At most \(l+2\) preimages can fold to any single frequency among the selected terms. For \(X,Z\) this follows from the permutation argument of §5. For \(Y\), use the reflected projection above. The high coordinate is the unique possible special row in each lift and has residue in \(\{2N-1,0,\ldots,l-1\}\). No ordinary row can have exponent \(2N-1\), and at most \(l\) ordinary rows have exponent below \(l\). Once the special row is specified, the lift is unique. Cauchy and Parseval now give (R2).

Pairings with both factors projected to the box agree on the grid and circle. For either \(A,D\) from this list,
\[
 |\langle A,D\rangle_g-\langle A,D\rangle_c|
 \le \delta(A)(\|D\|_g+\|D\|_c)+2\|A\|_c\delta(D).                  \tag{R4}
\]
Indeed first replace \(A\), then \(D\), using \(\|A_0\|_g=\|A_0\|_c\le\|A\|_c\).

Take the inner product linear in its first argument. The grid expectations of \(L_{kk}\overline{L_{ll}}\), \(L_{kk}L_{ll}\), \(L_{kl}L_{lk}\), and \(L_{k,\bar l}\overline{L_{l,\bar k}}\) are exactly the four pairings
\[
 (X_{kk},X_{ll}),\quad (X_{kk},Y_{ll}),\quad
 (X_{kl},Y_{lk}),\quad (Z_{lk},Z_{kl}).
\]
Here \(Y_{kl}\) uses the negative shift before reflection, so on the grid \(Y_{kl}=\Delta^2\overline{L_{kl}}\). The circle pairings containing \(Y\) in this list vanish because the degrees differ by \(2N\).

The first two pairings in (R4), summed with weights \(1/(uv)\), cost at most
\[
 C N^{-1/2}\left(\sum_{u\le K}u^{-1/2}\sqrt{\ell_u}\right)
              \left(\sum_{v\le K}v^{-1}B(v)\right)
 \le C\sqrt{K\ell_K/N}.
\]
For the last two pairings the pointwise cost is at most
\(C N^{-1/2}M^{1/2}m^{-1/4}\sqrt{\ell_M\ell_m}\).
The weighted sum obeys the same bound. The angle weights satisfy \(|t_k|\le C/u\). Thus the full grid replacement costs \(O(\sqrt{K\ell_K/N})\).

## 2. The first-order correction in the circle norm

For holomorphic symmetric functions \(A,D\) homogeneous of degree \(j\le2K\), now use the weighted circle inner product. Put \(\gamma=1+1/(2N)\). The Jack multipliers in the full-band proof §3 differ from \(\gamma^j\) by at most \(Cj^2/N^2\). Indeed each factor is \(1+1/(2N+h-2i)\) at box \((i,h)\), with \(i,h\le j\). Each differs from \(\gamma\) by \(O(j/N^2)\), and all partial products are bounded. No partition in this range has more than \(N\) rows. Diagonalization gives
\[
 |\mathbb E_c A\overline D-\gamma^j\mathcal G(A\overline D)|
 \le C(j/N)^2\|A\|_{\mathcal G}\|D\|_{\mathcal G}.                 \tag{R5}
\]
For \((Z_{lk},Z_{kl})\) the two functions after dividing by \(\Delta^2\) are ordinary hooks of degree \(k+l+1\). Replacing the weighted circle pairing by its Gaussian value therefore costs \(O(K/N)\) per pair by (R5), (6) of the full proof and \(\gamma^{2K}-1=O(K/N)\).

For \((X_{kk},X_{ll})\) there is an extra cancellation. On the circle divide by \(\Delta^2\), cancel the common factor \((-1)^{N+1}e\), and use
\[
 C_{kk}=\sum_{i=0}^k D_i,\qquad
 D_i=(-1)^i\overline{e_i}\,h_i ,
\]
where \(h_i\) is the complete homogeneous symmetric function. In \(D_i\overline{D_j}\), the two holomorphic factors to compare are \(h_i e_j\) and \(e_i h_j\), of degree \(i+j\). Both have squared Gaussian norm
\[
 \sum_{r\le\min(i,j)} a_{i-r}a_{j-r}b_r^2
 \le C((i+1)(j+1))^{-1/2}.                                         \tag{R6}
\]
The sum follows by Gaussian pairing, with \(b_r=[x^r]\sqrt{1-x}\). The estimate follows from \(a_{i-r}\le C\sqrt{(1+r)/(1+i)}\) and summability of \((1+r)b_r^2\). Consequently (R5) gives
\[
 \left|\mathbb E_c C_{kk}\overline{C_{ll}}
       -\mathcal G\!\left[
         \left(\sum_{i=0}^k\gamma^i D_i\right)
         \overline{\left(\sum_{j=0}^l\gamma^j D_j\right)}\right]\right|
 \le C(K/N)^2\sqrt{uv}.                                            \tag{R7}
\]
For each \(k<K\),
\[
 \sum_{i=0}^k\gamma^iD_i-C_{kk}
 =(\gamma^k-1)C_{kk}
     -(\gamma-1)\sum_{i<k}\gamma^i C_{ii}.
\]
The Gaussian \(L^2\) norms of \(C_{ii}\) are bounded, by (R3)'s elementary sum or the limiting identity for \(S_{ii}\). Thus this difference has Gaussian norm \(O(K/N)\). This step avoids paying the sum of absolute cross errors at first order.

For \(uv\le N^{5/6}\), (R7) costs \(O(N^{-1/4})\) per pair. For \(uv>N^{5/6}\), bound both original pairings directly by \(C B(u)B(v)\) from §1 and the bound for \(S_{ii}\). The cost there is \(O(N^{-5/24}\log(2N))\) per pair. Summing both regions and the \(Z\) terms with \(1/(uv)\) gives
\[
 O\!\left((N^{-1/4}+N^{-5/24}\log(2N)+K/N)\log^2(2N)\right)
 =o\!\left(N^{-1/6}\sqrt{\log(2N)}\right).                          \tag{R8}
\]

## 3. Completion

The low-band coefficients satisfy
\(
 t_k=w_k(1+O(K^2/N^2))
\)
uniformly by Taylor's formula for \(x\cot x\), where \(w_k=1/(2\pi(2k+1))\). Their replacement costs \(O((K/N)^2\log^2(2K))\) using the bounded moments. Equations (R4)–(R8) compare the finite truncated coefficient with the Gaussian truncated sum from the full-band proof §7. Both discarded tails are \(O(K^{-1/4}\sqrt{\ell_K})\). For the Gaussian one, take the fixed-cutoff limit in the uniform finite estimate (3) there. Equivalently sum the bounds from (1) there by Cauchy after taking limits of the individual moments. Combining these estimates proves the assertion for \(b_N\). The identity \(c_N=4b_{2N}-2b_N\) proves the rest of (R1).

# PC-91077: Full Critical Ising Stabilizer Curvature and Finite-Size Error Bounds

Complete solution to OpenPhysics Commons problem **PC-91077** (*Does the critical Ising stabilizer curvature converge to the boundary integral when differentiated at finite size?*).

## Main Results

1. **Affirmative resolution of PC-91077 (`PROOF.md`, Part I of `paper.pdf`)**:
   - For the periodic transverse-field Ising ring $H_N = -\sum_{j=0}^{N-1}(Z_j + e^{-x/N} X_j X_{j+1})$ at even $N \ge 4$ in the $\prod_j Z_j = +1$ sector, the full-Pauli-sum finite-size curvature $c_N = [x^2](2M_N(x) - M_{2N}(2x)) = 4b_{2N} - 2b_N$ satisfies
     $$\lim_{N \to \infty} b_N = \frac{c_*}{2}, \qquad \lim_{N \to \infty} c_N = c_* = \frac{2}{\pi^2}\int_0^1\int_0^1\int_0^{2\pi}\left(\frac{3}{AD} + \frac{1}{A(A+D)} - \frac{1}{D^2}\right)\frac{d\phi}{2\pi}\,dr\,dt.$$
   - Establishes an exact doubled-grid frequency-shift identity $\|F_+\|_g^2 = \|F_+\|_c^2 + \|F_-\|_c^2 - \sum_i \|A_i\|_c^2$, reducing discrete ensemble second moments to two continuous circle norms in the Jack basis / Gaussian hook model, yielding $\mathbb{E}_g |L_{kl}|^2 \le C \log(2+M)/\sqrt{M}$ uniformly across all mode pairs and the uniform tail bound $\sup_{N \ge 2K} |b_N - b_N^{(K)}| \le C K^{-1/4}\sqrt{\log(2+K)}$.
   - Also gives a fixed-band convergence proof without growing-degree Pfaffian estimates.
2. **Explicit finite-size error bound (`RATE.md`, Part II of `paper.pdf`)**:
   - Quantifies the finite-size convergence rate of $b_N - c_*/2$ and $c_N - c_*$.

## Verification

The verification script uses only the Python 3 standard library (tested on Python 3.9.6 and Python 3.15.1):

```bash
python3 scripts/check.py
```

Observed output: `Grid norm identities 54` and `Gaussian hook norms 210` (exact integer/rational checks of the doubled-grid identity and Gaussian hook norms).

## Repository Contents

- `paper.pdf` / `paper/main.tex` — Complete compiled manuscript (Parts I–II).
- `PROOF.md` — Complete proof of $b_N \to c_*/2$ and $c_N \to c_*$.
- `RATE.md` — Explicit finite-size convergence rate supplement.
- `scripts/check.py` — Exact integer/rational verification of grid norm identities and Gaussian hook norms.
- `AI_TRAJECTORY.md` & `trace/session_trace.jsonl` — Sanitized AI derivation and verification trace.
- `CITATION.cff`, `SHA256SUMS` — Citation metadata and SHA-256 manifest.

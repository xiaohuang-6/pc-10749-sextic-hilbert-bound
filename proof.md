# Improved Sextic Lower Bound for the Planar Polynomial Hilbert Number

**Problem:** PC-010749 (Second part of Hilbert's sixteenth problem)

**Result type:** Rigorous, self-contained improvement of the asymptotic and finite-degree sextic lower bound for $H(n)$ (and nested limit cycles).

## Main Theorem

Let $H(n)$ denote the supremum of the number of limit cycles (isolated nonconstant periodic orbits, each geometric image counted once) over all real planar polynomial vector fields $\dot{x} = P(x,y)$, $\dot{y} = Q(x,y)$ of total degree $\max(\deg P, \deg Q) \le n$. Cycles are *nested* if their bounded complementary components are strictly ordered by inclusion.

**Theorem 1.** For every integer $n \ge 108$, put $k = \lfloor n / 108 \rfloor \ge 1$. There exists a real planar polynomial vector field of exact degree $n$ with at least
$$
N(n) = (12k^2 - 1)(8424k^4 - 2) = 101\,088\,k^6 - 8424\,k^4 - 24\,k^2 + 2
$$
nested hyperbolic limit cycles. Each counted cycle intersects a common open vertical ray transversely in a single point, and the first-return map is defined and real analytic across the entire closed segment between the extreme intersections. In particular,
$$
\liminf_{n \to \infty} \frac{H(n)}{n^6} \ge \frac{101\,088}{108^6} = \frac{13}{204\,073\,344} > 6.3702587 \times 10^{-8}.
$$

**Comparison with prior bounds.**
- Lundberg (`arXiv:2612.01169v1`, Dec. 2026, Theorem 1) proved $\liminf_{n\to\infty} H(n)/n^4 \ge 12^{-4}$.
- The Lean-verified sextic construction in `github.com/agerko1729/hilbert-16-sextic` (`paper/v2/hilbert-sextic.tex`, Dec. 2026, Theorem 1.1) proved that for every $n \ge 58$, with $b_0 = 2\lfloor n/58\rfloor$, there is a degree-$n$ field with at least $N_{\mathrm{old}}(n) = (b_0^2 - 1)b_0^4$ nested hyperbolic limit cycles, giving $\liminf_{n\to\infty} H(n)/n^6 \ge 29^{-6} = 1/594\,823\,321 < 1.681172 \times 10^{-9}$.
- Theorem 1 improves the asymptotic sextic leading constant by the exact factor
  $$
  \frac{13 \cdot 29^6}{204\,073\,344} = \frac{7\,732\,703\,173}{204\,073\,344} > 37.89178449,
  $$
  equivalently replacing the effective base $29$ by $(204\,073\,344/13)^{1/6} < 15.82366773$. Moreover, $N(n) > N_{\mathrm{old}}(n)$ holds for **every** integer $n \ge 108$: for $108 \le n \le 215$ we have $N(n) = 92\,642$ while $b_0 \le 6$ gives $N_{\mathrm{old}}(n) \le 45\,360$; for $n \ge 216$ ($k \ge 2$) we have $b_0 \le 2n/58 < (108/29)(k+1)$ and $N(n) \ge (47/4)(134782/16) k^6 > 98\,980\,k^6$, while $N_{\mathrm{old}}(n) < (108/29)^6 (1 + 1/k)^6 k^6 \le (108/29)^6 (3/2)^6 k^6 < 30\,780\,k^6$.
- Proposition `prop:balance` of `hilbert-sextic.tex` proved that its unmodified $(g, W, \mathcal{D})$ family (with $M = m$, even $W$, degree-$(2D_P+1)$ polynomial $S_R$, and uniform weighted degree) cannot exceed $n^6 / (16 \cdot 66^3) \approx 2.174 \times 10^{-7}$ (and $n^6/66^3$ for arbitrary $W$). The bound here is achieved while keeping the entire proof self-contained via four structural improvements:
  1. **Decoupled pole/infinity degrees $(m, M)$ and sharp trace exponent $K = Mq - 1$** (odd for even $M$), reducing the trace degree from $1 + \lfloor K/m\rfloor$ to $\deg P_K \le q$ and decoupling the interval count ($m-1$) from the degree at infinity ($M \approx 4.5m$).
  2. **Non-even sign polynomial $W$ of exact degree $4m + M - 7$** (versus even $W$ of degree $\le 6m$ at $M = m$, or $4m + 2M$ when decoupled), proved via the exact count of $4m + M - 6$ strictly separated sign clusters across all $m - 1$ energy intervals.
  3. **Degree-$(q+4)$ rational turn perturbation $S_R(t)/E(t)^2$ with $S_R(0) = 0$**, which both cancels the $E(t)^2$ factor from the clearing denominator $\mathcal{D}$ in the turn term (saving degree $4m$) and halves the numerator degree from $2q + 1$ to $q + 4$. The proof uses a generic linear perturbation $g_c(t) = g(t) + c t$ whose monodromy group is the full symmetric group $S_{2m+M}$, Laurent-series column-echelon elimination at $\infty$ modulo the 3-dimensional kernel $\operatorname{span}\{E^2, N_c E, N_c^2\}$, and generalized Vandermonde invertibility.
  4. **Sharp Newton-polygon degree balancing under the shear $(x, y) = (t, t^b + \kappa z)$** with $b = 6k$, $m = 12k^2$, $M = 54k^2$, $q = 156k^2$, tracking $\Phi_b(t^p z^s) = p/b + bs$ per factor (including the exact $(b-1)$ remainder and $x^{b-1}$ Jacobian factor), yielding total degree $\le 108k - 3 < n$ for all $k \ge 1$.

Every lemma needed for Theorem 1 is proved completely below. We follow the reversible-passage and polynomial-shear framework of `hilbert-sextic.tex` (with its polynomial-shear origin in Lundberg `arXiv:2612.01169v1`, Lemma 6), supplying self-contained proofs throughout.

---

## 1. Rational function, sign polynomial, trace, and monodromy

Fix integers $m \ge 2$, $M \ge 2$ even, and $q \ge 2$. Set
$$
K = Mq - 1.
$$
Since $M$ is even, $K$ is odd and $K \ge 3$. Put $N_{\mathrm{sc}} = 2m + M$.

**Proposition 1 (Separated-scale rational function and sign polynomial).** There exist a real rational function $g_c(t) = N_c(t)/E(t)$, a real polynomial $W(t)$ of degree $4m + M - 7$, and pairwise disjoint compact intervals $I_1, \dots, I_{m-1} \subset (0, m)$ with the following properties:
1. $E(t) = \prod_{j=1}^m (t^2 + p_j^2)$ with distinct $p_j > 0$, $\deg N_c = 2m + M$, $\gcd(N_c, E) = 1$, and $g_c(t) = c_M t^M (1 + O(t^{-1}))$ as $|t| \to \infty$ with $c_M > 0$. Moreover, $g_c(0) = m > \max \mathcal{I}$, where $\mathcal{I} = \bigcup_{i=1}^{m-1} I_i$.
2. For every $s \in \mathcal{I}$, the equation $g_c(t) = s$ has exactly $2m + M - 2$ simple real roots $a$, all satisfying $0 < |a| < 1$, and one simple nonreal conjugate pair $w(s), \overline{w(s)}$.
3. On the closed segment joining $a$ to $a^K$, the polynomial $W$ has the strict constant sign $-\operatorname{sgn} g_c'(a)$ for every $s \in \mathcal{I}$ and every real root $a$ of $g_c(t) = s$.
4. The complete fiber trace
   $$
   P_K(s) := \sum_{g_c(a) = s} g_c'(a) a^{K+1}
   $$
   (counted with multiplicity) is a real polynomial of degree at most $q$. On the interior of each $I_i$, the auxiliary function
   $$
   \mathcal{M}(s) := \sum_{\substack{g_c(a) = s \\ a \in \mathbb{R}}} g_c'(a) a^{K+1} - P_K(s) = -2 \operatorname{Re}\bigl(g_c'(w(s)) w(s)^{K+1}\bigr)
   $$
   has at least $K - 1$ simple zeros.
5. Every finite critical point of $g_c$ is simple, and distinct finite critical points have distinct critical values.

*Proof.* For $0 < \lambda < \frac{1}{2\sqrt{m+2}}$, define $N_{\mathrm{sc}} = 2m + M$ strictly increasing positive scales
$$
(\ell_1, A_1, \ell_2, A_2, \dots, \ell_m, A_m, L_1, \dots, L_M) = (q_1, \dots, q_{N_{\mathrm{sc}}}), \qquad q_r = \lambda^{2(K+2)^{N_{\mathrm{sc}} - r}}.
$$
For every $1 \le r < N_{\mathrm{sc}}$,
$$
\frac{q_r}{q_{r+1}^K} = \lambda^{2(K+2)^{N_{\mathrm{sc}} - r} - 2K(K+2)^{N_{\mathrm{sc}} - r - 1}} = \lambda^{4(K+2)^{N_{\mathrm{sc}} - r - 1}} \le \lambda^4 \xrightarrow[\lambda \downarrow 0]{} 0,
$$
and $L_M = \lambda^2 < \frac{1}{4(m+2)}$. Put $p_j = \sqrt{\ell_j A_j}$ (note $p_1 < \dots < p_m$ since $\ell_j < A_j < \ell_{j+1}$) and define
$$
h_j(t) = \frac{p_j^2 + A_j t}{t^2 + p_j^2}, \qquad Q(t) = \prod_{k=1}^M \Bigl(1 - \frac{t}{L_k}\Bigr), \qquad g(t) = \sum_{j=1}^m h_j(t) + Q(t) - 1.
$$
At $t = \pm i p_j$, the numerator $p_j^2 \pm i A_j p_j$ is nonzero (its real part is $p_j^2 > 0$), so $g$ has $2m$ distinct simple nonreal poles $\pm i p_j$, denominator $E(t) = \prod_{j=1}^m (t^2 + p_j^2)$, numerator degree $2m + M$, and leading asymptotics $g(t) = c_M t^M (1 + O(t^{-1}))$ with $c_M = \prod_{k=1}^M L_k^{-1} > 0$ (since $M$ is even). Also $g(0) = m$.

*Complex conjugate pair and $\mathcal{M}$ (at $c = 0$).* For each $1 \le i \le m - 1$, set
$$
r_i = \sqrt{A_i \ell_{i+1}}, \qquad e_i = \sqrt{A_i / \ell_{i+1}}, \qquad \Theta = \Bigl[\frac{\pi}{2K}, \, \pi - \frac{\pi}{2K}\Bigr],
$$
and $s_i(\theta) = m - i + 2e_i \cos\theta$, $I_i = s_i(\Theta)$. Since $e_i = \sqrt{A_i/\ell_{i+1}} \to 0$, for small $\lambda$ we have $I_i \subset (m - i - 1/4, m - i + 1/4) \subset (0, m)$, so $I_1, \dots, I_{m-1}$ are pairwise disjoint compact subsets of $(0, m)$ with $\max \mathcal{I} < m - 3/4 < g(0)$.

Note $r_i e_i = A_i$ and $r_i / e_i = \ell_{i+1}$. On the compact annulus $\mathcal{A}_0 = \{1/2 \le |\zeta| \le 2\}$, consider $G_i(\zeta) = (g(r_i \zeta) - (m - i))/e_i$:
- For $j < i$: $|h_j(r_i \zeta)| = O(A_j / r_i)$, so $|h_j(r_i \zeta)|/e_i = O(A_j / A_i) \to 0$.
- For $j = i$: $h_i(r_i \zeta)/e_i = (\ell_i/r_i + \zeta)/(\zeta^2 + \ell_i/\ell_{i+1}) \to \zeta^{-1}$.
- For $j = i+1$: $(h_{i+1}(r_i \zeta) - 1)/e_i = (\zeta - (r_i/A_{i+1})\zeta^2)/(1 + (A_i/A_{i+1})\zeta^2) \to \zeta$.
- For $j > i+1$: $(h_j(r_i \zeta) - 1)/e_i = ((\ell_{i+1}/\ell_j)\zeta - (r_i \ell_{i+1}/p_j^2)\zeta^2)/(1 + (r_i^2/p_j^2)\zeta^2) \to 0$.
- For $Q$: $(Q(r_i \zeta) - 1)/e_i = O(r_i / (e_i L_1)) = O(\ell_{i+1} / L_1) \to 0$.

Thus $G_i(\zeta) \to \zeta^{-1} + \zeta$ uniformly on $\mathcal{A}_0$ as $\lambda \downarrow 0$, and hence with all derivatives on $\{3/4 \le |\zeta| \le 5/4\}$ by Cauchy's integral formula. Let $\delta_0 = \frac{1}{2}\sin(\pi/(2K)) \in (0, 1/4]$ (equal to $1/4$ when $K = 3$). For $\theta \in \Theta$, the open disks $D(e^{\pm i\theta}, \delta_0)$ are disjoint and contained in $\{3/4 < |\zeta| < 5/4\}$. On $\partial D(e^{\pm i\theta}, \delta_0)$,
$$
|\zeta^{-1} + \zeta - 2\cos\theta| = \frac{|\zeta - e^{i\theta}||\zeta - e^{-i\theta}|}{|\zeta|} \ge \frac{\delta_0(2\sin\theta - \delta_0)}{5/4} \ge \frac{12}{5}\delta_0^2.
$$
Hence for all sufficiently small $\lambda$, Rouché's theorem gives a unique simple root $\zeta_i(\theta) \in D(e^{i\theta}, \delta_0)$ of $G_i(\zeta) = 2\cos\theta$ (and its conjugate $\overline{\zeta_i(\theta)} \in D(e^{-i\theta}, \delta_0)$). Thus $w_0(s_i(\theta)) = r_i \zeta_i(\theta)$ is a simple nonreal root of $g(t) = s_i(\theta)$. Since $G_i'(\zeta) \to 1 - \zeta^{-2}$ uniformly on $\{3/4 \le |\zeta| \le 5/4\}$ and $|1 - e^{-2i\theta}| = 2\sin\theta \ge 4\delta_0 > 0$, the implicit function theorem implies $\zeta_i(\theta) \to e^{i\theta}$ in $C^1(\Theta)$ as $\lambda \downarrow 0$.

Since $g'(r_i \zeta_i)(r_i \zeta_i)^{K+1} = e_i r_i^K G_i'(\zeta_i)\zeta_i^{K+1}$, the function $\mathcal{M}_0(s) = -2\operatorname{Re}(g'(w_0(s)) w_0(s)^{K+1})$ satisfies
$$
\frac{\mathcal{M}_0(s_i(\theta))}{4 e_i r_i^K} = -\frac{1}{2}\operatorname{Re}\bigl(G_i'(\zeta_i(\theta)) \zeta_i(\theta)^{K+1}\bigr) \xrightarrow[\lambda \downarrow 0]{C^1(\Theta)} -\frac{1}{2}\operatorname{Re}\bigl(e^{i(K+1)\theta} - e^{i(K-1)\theta}\bigr) = \sin\theta \sin(K\theta).
$$
Let $f(\theta) = \sin\theta \sin(K\theta)$ on $\Theta$. Its zeros in $\Theta$ are precisely $\theta_r = r\pi/K$ for $r = 1, \dots, K - 1$ (all in the interior of $\Theta$). On each subinterval $[\theta_r - \pi/(4K), \theta_r + \pi/(4K)] \subset \Theta$, we have $|\cos(K\theta)| \ge 1/\sqrt{2}$, $|\sin(K\theta)| \le 1/\sqrt{2}$, and $\sin\theta \ge \sin(3\pi/(4K)) \ge 3/(2K)$ (using $\sin x \ge 2x/\pi$ on $[0, \pi/2]$), so
$$
K \sin\theta |\cos(K\theta)| \ge \frac{3}{2\sqrt{2}} > 1 \ge |\cos\theta \sin(K\theta)|,
$$
hence $|f'(\theta)| \ge \frac{3}{2\sqrt{2}} - \frac{1}{\sqrt{2}} = \frac{1}{2\sqrt{2}} > 0$. Outside these subintervals, $|\sin(K\theta)| \ge 1/\sqrt{2}$ and $\sin\theta \ge \sin(\pi/(2K))$, so $|f(\theta)| \ge \frac{1}{\sqrt{2}}\sin(\pi/(2K)) > 0$. Thus for small $\lambda$, $\mathcal{M}_0(s_i(\theta))$ has exactly $K - 1$ zeros on $\Theta$, all in $\operatorname{int}(\Theta)$ and all simple (and since $s_i'(\theta) = -2e_i \sin\theta < 0$, all $K - 1$ zeros of $\mathcal{M}_0$ in $\operatorname{int}(I_i)$ are simple).

*Real roots and sign polynomial $W$.* Fix $1 \le i \le m - 1$ and $s \in I_i = [m - i - 2e_i, m - i + 2e_i]$. We locate $2m + M - 2$ distinct real roots of $g(t) = s$ in pairwise disjoint compact subintervals of $(-1, 1) \setminus \{0\}$, uniformly for all sufficiently small $\lambda$. In each interval below, every neglected summand $h_r$ (or $h_r - 1$) and $Q - 1$ tends to $0$ in $C^1$ in the rescaled coordinate $u$ as $\lambda \downarrow 0$ (using $q_r / q_{r+1} \to 0$ and the exact formulas for $h_r$ and $Q$):
- For $1 \le j \le i - 1$ on $J_j^- = [-2A_j, -A_j/(2m)]$ ($t = -A_j u$, $u \in [1/(2m), 2]$): $g(-A_j u) - s = -1/u + (i - j) + o(1)$ in $C^1$. Since $i - j \in [1, m-2]$, there is a unique simple root $a \in J_j^-$ (near $-A_j/(i-j)$) with $g'(a) < 0$. Because $K$ is odd and $|a| < 1$, we have $a < a^K < 0$, so the segment $[a, a^K]$ lies in $\widehat{J}_j^- := [-2A_j, -A_j^K/(2m)^K]$.
- For $1 \le j \le i$ on $K_j^- = [-2m\ell_j, -\ell_j/2]$ ($t = -\ell_j u$, $u \in [1/2, 2m]$): $g(-\ell_j u) - s = (1 - u) + (i - j) + o(1)$ in $C^1$. Since $i - j + 1 \in [1, m - 1] \subset (1/2, 2m)$, there is a unique simple root $a \in K_j^-$ with $g'(a) > 0$, and $[a, a^K] \subset \widehat{K}_j^- := [-2m\ell_j, -\ell_j^K/2^K]$.
- For $j = i + 1$ on $J_{i+1}^+ = [A_{i+1}/(2m), 2A_{i+1}]$ ($t = A_{i+1} u$, $u \in [1/(2m), 2]$): $g(A_{i+1} u) - s = 1/u - 1 + o(1)$ in $C^1$, giving a unique simple root $a \in J_{i+1}^+$ (near $A_{i+1}$) with $g'(a) < 0$, and $[a^K, a] \subset \widehat{J}_{i+1}^+ := [A_{i+1}^K/(2m)^K, 2A_{i+1}]$.
- For $i + 2 \le j \le m$ on $K_j^+ = [\ell_j/2, 2m\ell_j]$ ($t = \ell_j u$, $u \in [1/2, 2m]$): $g(\ell_j u) - s = (1 + u) - (j - i) + o(1)$ in $C^1$. Since $j - i - 1 \in [1, m - 2] \subset (1/2, 2m)$, there is a unique simple root $a \in K_j^+$ with $g'(a) > 0$, and $[a^K, a] \subset \widehat{K}_j^+ := [\ell_j^K/2^K, 2m\ell_j]$.
- For $i + 2 \le j \le m$ on $J_j^+ = [A_j/(2m), 2A_j]$ ($t = A_j u$, $u \in [1/(2m), 2]$): $g(A_j u) - s = 1/u - (j - i) + o(1)$ in $C^1$. Since $1/(j - i) \in [1/(m-1), 1/2] \subset (1/(2m), 2)$, there is a unique simple root $a \in J_j^+$ with $g'(a) < 0$, and $[a^K, a] \subset \widehat{J}_j^+ := [A_j^K/(2m)^K, 2A_j]$.
- On $\mathcal{L}_1^- = [-2mL_1, -L_1/2]$ ($t = -L_1 u$, $u \in [1/2, 2m]$): $Q(-L_1 u) - 1 = (1 + u)(1 + O(L_1/L_2)) - 1 = u + o(1)$ in $C^1$, so $g(-L_1 u) - s = u - (m - i) + o(1)$ in $C^1$. Since $m - i \in [1, m - 1] \subset (1/2, 2m)$, there is a unique simple root $a \in \mathcal{L}_1^-$ with $g'(a) < 0$, and $[a, a^K] \subset \widehat{\mathcal{L}}_1^- := [-2mL_1, -L_1^K/2^K]$.
- For $2 \le k \le M$ on $\mathcal{L}_k^+ = [L_k/2, 2L_k]$ ($t = L_k u$, $u \in [1/2, 2]$): let $\Pi_k = \prod_{r=1}^{k-1} (-L_k / L_r)$. Then $|\Pi_k| \to \infty$ and $\operatorname{sgn} \Pi_k = (-1)^{k-1}$. Dividing by $\Pi_k$ gives $(g(L_k u) - s)/\Pi_k = u^{k-1}(1 - u) + o(1)$ in $C^1([1/2, 2])$. On $[1/2, 2] \setminus [1 - 1/(2k), 1 + 1/(2k)]$ we have $|u^{k-1}(1 - u)| \ge 2^{-k}/k > 0$, while on $[1 - 1/(2k), 1 + 1/(2k)]$ the derivative $u^{k-2}((k-1) - ku) \le -\frac{1}{2}u^{k-2} < 0$. Hence there is a unique simple root $a \in \mathcal{L}_k^+$ (near $L_k$) with $\operatorname{sgn} g'(a) = \operatorname{sgn}(-\Pi_k) = (-1)^k$, and $[a^K, a] \subset \widehat{\mathcal{L}}_k^+ := [L_k^K/2^K, 2L_k]$.

The total count of these real roots is $2(i-1) + 1 + 1 + 2(m-i-1) + 1 + (M-1) = 2m + M - 2$. Together with the conjugate pair $w_0(s), \overline{w_0(s)}$, these account for all $2m + M = \deg g$ complex roots of $g(t) = s$ (counting multiplicity), so no other roots exist.

Across all $1 \le i \le m - 1$, the intervals enclosing $[a, a^K]$ (or $[a^K, a]$) that occur are precisely:
- Negative side (left to right toward $0$, $2m - 2$ intervals):
  $$
  \widehat{\mathcal{L}}_1^-,\; \widehat{K}_{m-1}^-,\; \widehat{J}_{m-2}^-,\; \widehat{K}_{m-2}^-,\; \dots,\; \widehat{J}_1^-,\; \widehat{K}_1^-.
  $$
- Positive side (left to right away from $0$, $2m + M - 4$ intervals):
  $$
  \widehat{J}_2^+,\; \widehat{K}_3^+,\; \widehat{J}_3^+,\; \dots,\; \widehat{K}_m^+,\; \widehat{J}_m^+,\; \widehat{\mathcal{L}}_2^+,\; \widehat{\mathcal{L}}_3^+,\; \dots,\; \widehat{\mathcal{L}}_M^+.
  $$
(For $m = 2$, the negative list is $\widehat{\mathcal{L}}_1^-, \widehat{K}_1^-$ and the positive list is $\widehat{J}_2^+, \widehat{\mathcal{L}}_2^+, \dots, \widehat{\mathcal{L}}_M^+$.) Since $q_r / q_{r+1}^K \to 0$ as $\lambda \downarrow 0$ and $2mL_M = 2m\lambda^2 < 1$ for small $\lambda$, we have $2m q_r < q_{r+1}^K / (2m)^K$ for every $r$, so all $4m + M - 6$ compact intervals are strictly contained in $(-1, 1) \setminus \{0\}$ and pairwise disjoint in the listed left-to-right order (note $\widehat{K}_1^- \subset (-1, 0)$ and $\widehat{J}_2^+ \subset (0, 1)$). The required sign $-\operatorname{sgn} g'(a)$ on these $4m + M - 6$ intervals strictly alternates $+, -, +, -, \dots, +, -$ (ending with $-$ at $\widehat{\mathcal{L}}_M^+$ since $M$ is even). Fix one point $z_\ell$ in the open gap between consecutive intervals ($\ell = 1, \dots, 4m + M - 7$) and set
$$
W(t) = -\prod_{\ell=1}^{4m + M - 7} (t - z_\ell).
$$
Since $4m + M - 7$ is odd, $W(t) > 0$ for $t < z_1$ (on $\widehat{\mathcal{L}}_1^-$) and flips sign at each $z_\ell$, matching $-\operatorname{sgn} g'(a)$ strictly on every one of the $4m + M - 6$ intervals. Fix $\lambda > 0$ sufficiently small that all conclusions above hold simultaneously.

*Generic linear perturbation $g_c$.* For $c \in \mathbb{R}$, define $g_c(t) = g(t) + ct = N_c(t)/E(t)$, where $N_c(t) = N_0(t) + c t E(t)$. Since $M \ge 2$, we have $\deg N_c = 2m + M$, $g_c(t) = c_M t^M (1 + O(t^{-1}))$ as $|t| \to \infty$, $g_c(0) = m$, and the poles $\pm i p_j$ remain simple with $\gcd(N_c, E) = 1$.

We claim that for all but finitely many $c \in \mathbb{C}$, every finite critical point of $g_c$ is simple and distinct finite critical points have distinct critical values. First, a finite point $t \in \mathbb{C} \setminus \{\pm i p_j\}$ is a multiple critical point of $g_c$ iff $g'(t) = -c$ and $g''(t) = 0$. Since $g''(t) \sim M(M-1)c_M t^{M-2}$ as $|t| \to \infty$ ($M \ge 2$), $g''$ has only finitely many zeros, giving finitely many bad $c$. Second, two distinct finite points $t_1 \neq t_2$ in $\mathbb{C} \setminus \{\pm i p_j\}$ are critical points of $g_c$ sharing a critical value iff $g'(t_1) = g'(t_2) = -c$ and $H(t_1, t_2) := g(t_1) - g(t_2) - g'(t_1)(t_1 - t_2) = 0$. Write $g = N_0/E$ and $g' = U_0/E^2$; clearing denominators yields a complex algebraic set in $\mathbb{C}^2$ defined by $(U_0(t_1)E(t_2)^2 - U_0(t_2)E(t_1)^2)/(t_1 - t_2) = 0$ and $((N_0(t_1)E(t_2) - N_0(t_2)E(t_1))E(t_1) - U_0(t_1)E(t_2)(t_1 - t_2))/(t_1 - t_2)^2 = 0$. If infinitely many bad values $c$ existed, the constructible subset where $E(t_1)E(t_2) \neq 0$ and $t_1 \neq t_2$ would be infinite, hence contain a 1-dimensional irreducible component $C$ on which $g'(t_1)$ is nonconstant. Choosing a local holomorphic parametrization $(t_1(\zeta), t_2(\zeta))$ of $C$ near a smooth point with $t_1 \neq t_2$, $E(t_1)E(t_2) \neq 0$, and $\frac{d}{d\zeta}g'(t_1(\zeta)) = g''(t_1(\zeta))t_1'(\zeta) \neq 0$, differentiation of $H(t_1(\zeta), t_2(\zeta)) \equiv 0$ using $g'(t_1) = g'(t_2)$ gives
$$
0 = \bigl(g'(t_1) - g'(t_2)\bigr)t_2'(\zeta) - g''(t_1(\zeta))t_1'(\zeta)\bigl(t_1(\zeta) - t_2(\zeta)\bigr) = -g''(t_1(\zeta))t_1'(\zeta)\bigl(t_1(\zeta) - t_2(\zeta)\bigr),
$$
a contradiction. Thus only finitely many $c$ fail property 5.

Since $M \ge 2$, as $c \to 0$ we have $g_c \to g$ smoothly on compact subsets of $\mathbb{R}$. For $|t| \ge 1$ and $|c| \le 1$, since $L_k \le L_M < \frac{1}{4(m+2)}$ we have $|Q(t)| = \prod_{k=1}^M |t/L_k - 1| \ge \prod_{k=1}^M (|t|/L_k - 1) \ge (1/(2L_M))^M |t|^M \ge (2m+4)^M |t|^M$, while $\sum_{j=1}^m |h_j(t)| < m$ (as $p_j < A_j < L_M < 1/16$ gives $|h_j(t)| \le (p_j^2 + A_j)/(1 - p_j^2) < 1$ for all $t \in \mathbb{C}$ with $|t| \ge 1$), so $|g_c(t)| \ge (2m+4)^M |t|^M - (m + 1) - |t| > m$ for all $t \in \mathbb{C}$ with $|t| \ge 1$ and $|c| \le 1$ (and for real $|t| \ge 1$, $Q(t) > 0$ since $M$ is even and $L_k < 1/16$, so $g_c(t) > m$). Thus for all $s \in \mathcal{I} \subset (0, m)$ and $|c| \le 1$, $g_c(t) = s$ has no roots with $|t| \ge 1$. By the implicit function theorem and compactness of $\mathcal{I}$, choosing a sufficiently small $c > 0$ avoiding the finite bad set preserves properties 2, 3, and the $K - 1$ simple zeros of $\mathcal{M}$ in $\operatorname{int}(I_i)$ (since $\mathcal{M}_c \to \mathcal{M}_0$ in $C^1(\mathcal{I})$ as $c \to 0$).

*Trace degree.* For any regular value $s \in \mathbb{C}$ of $g_c$, consider $\omega_s(t) = \frac{g_c'(t)^2 t^{K+1}}{g_c(t) - s}\,dt$ on $\mathbb{CP}^1$. At each simple root $a$ of $g_c(t) = s$, $\operatorname{Res}_{t=a} \omega_s = g_c'(a) a^{K+1}$. By the residue theorem,
$$
P_K(s) = -\operatorname{Res}_{t=\infty} \omega_s - \sum_{j=1}^m \bigl(\operatorname{Res}_{t=ip_j} \omega_s + \operatorname{Res}_{t=-ip_j} \omega_s\bigr).
$$
For $|s|$ sufficiently small, $(g_c(t) - s)^{-1} = \sum_{r=0}^\infty s^r / g_c(t)^{r+1}$ converges uniformly on small circles around $\pm i p_j$ and on a large circle $|t| = R_0$, yielding a power series $P_K(s) = \sum_{r=0}^\infty \alpha_r s^r$ with $\alpha_r = -\sum_{\mathrm{poles}} \operatorname{Res}\, g_c'(t)^2 t^{K+1} g_c(t)^{-(r+1)}\,dt$.
- At each simple finite pole $\pm i p_j$, $g_c'$ has a pole of order $2$ and $g_c$ has a simple pole, so $g_c'^2 / g_c^{r+1}$ has order $4 - (r+1) = 3 - r$, hence is holomorphic for all $r \ge 3$ (residue $0$).
- At $t = \infty$, put $t = 1/u$, $dt = -u^{-2}\,du$. Then $g_c(1/u) = c_M u^{-M}(1 + O(u))$ and $g_c'(1/u) = M c_M u^{1-M}(1 + O(u))$, so
  $$
  \frac{g_c'(1/u)^2 u^{-(K+1)}}{g_c(1/u)^{r+1}}(-u^{-2}\,du) = -M^2 c_M^{1-r} u^{2(1-M) - (K+1) + M(r+1) - 2}\bigl(1 + O(u)\bigr)\,du.
  $$
  Using $K + 1 = Mq$, the exponent of $u$ is $M(r - q - 1)$. For all $r \ge q + 1$, this exponent is $\ge 0$, so the 1-form is holomorphic at $u = 0$ (residue $0$).

Since $q \ge 2$, we have $\alpha_r = 0$ for all $r > q$. Thus $P_K$ is a polynomial of degree at most $q$ on a neighborhood of $0$, and hence equals the fiber sum (counting multiplicity) for all $s \in \mathbb{C}$ by continuity and the identity theorem (note that at a multiple root $a$ of multiplicity $e \ge 2$, $g_c'(a) = 0$ and $\operatorname{Res}_{t=a} \omega_s = 0$ as well). Since $g_c$ is real, $P_K \in \mathbb{R}[s]$. $\square$

---

## 2. Period annulus and degree-$(q+4)$ rational turn approximation

Fix the data $(g_c, E, W, I_1, \dots, I_{m-1}, P_K)$ of Proposition 1. Choose
$$
M_0 > m + 2 + \max_{|t| \le 2} |g_c(t)|, \qquad h_g > 2\Bigl(m + \max_{|t| \le 1} |g_c(t)|\Bigr), \qquad k_g > 2\max_{|t| \le 1} |g_c'(t)|.
$$
For $R > 2(h_g + k_g)$ sufficiently large that $R - M_0$ exceeds the maximum of $g_c$ on a compact interval containing $[-2, 2]$ and all real critical points of $g_c$, the equation $g_c(t) = R + s$ ($|s| \le M_0$) has exactly two real roots $\alpha_-(s) < -2 < 2 < \alpha_+(s)$, both simple, with $\operatorname{sgn} g_c'(\alpha_\pm(s)) = \pm 1$. Consider the Hamiltonian and reference field
$$
F(t, z) = g_c(t) + z + \frac{z^2}{4R} = g_c(t) - R + \frac{(z + 2R)^2}{4R}, \qquad (\dot{t}, \dot{z}) = (D(z), -g_c'(t)), \quad D(z) = 1 + \frac{z}{2R}.
$$
Each level $F = s$ ($|s| \le M_0$) is a single smooth oval $z = -2R \pm 2\sqrt{R(R + s - g_c(t))}$ ($\alpha_-(s) \le t \le \alpha_+(s)$), traversed rightward on the upper arc ($z > -2R$) and leftward on the lower arc ($z < -2R$), forming a compact period annulus $\mathcal{A} = \{|F| \le M_0\}$. The open ray
$$
\Sigma = \{(0, z) : z < -2R\}
$$
meets each oval once on the lower arc, parametrized by $s = F(0, z)$ (since $\partial_z F = D < 0$ on $\Sigma$). For $s \in \mathcal{I}$, the upper arc meets $z = 0$ transversely at the $2m + M - 2$ real roots $a$ of $g_c(t) = s$, and the entire closed segment between $(a, 0)$ and $(a^K, 0)$ lies in $\operatorname{int}(\mathcal{A})$ by choice of $M_0$ and $|a| < 1$.

**Lemma 1 (Degree-$(q+4)$ rational turn approximation).** For all sufficiently large $R$, there exists a real polynomial $S_R \in V := \operatorname{span}_{\mathbb{R}}\{t^1, t^2, \dots, t^{q+4}\}$ (so $S_R(0) = 0$ and $\deg S_R \le q + 4$) such that
$$
P_R(s) := \frac{1}{2}\left(\frac{S_R(\alpha_+(s))}{E(\alpha_+(s))^2} - \frac{S_R(\alpha_-(s))}{E(\alpha_-(s))^2}\right) \xrightarrow[R \to \infty]{C^1([-M_0, M_0])} P_K(s).
$$

*Proof.* Put $D_g = 2m + M$. Because $g_c(t) = c_M t^M (1 + O(t^{-1}))$ with $M$ even and $c_M > 0$, near $t = \infty$ there is a real holomorphic univalent function $\tau(w) = c_M^{-1/M} w^{-1}(1 + \sum_{r \ge 1} a_r w^r)$ defined on a punctured disk $0 < |w| < \delta_1$ satisfying $g_c(\tau(w)) = w^{-M}$. Shrinking $\delta_1$ if needed, $\tau(w)$ avoids all zeros of $E$ on $0 < |w| < \delta_1$. Since $M$ is even, $g_c(\tau(-w)) = (-w)^{-M} = w^{-M} = g_c(\tau(w))$, and for real $w > 0$ small we have $\tau(w) > 2$ and $\tau(-w) < -2$.

Define the $\mathbb{R}$-linear map $\Psi : V \to \mathbb{R}((w))_{\mathrm{odd}}$ (real Laurent series with only odd exponents, convergent on $0 < |w| < \delta_1$) by
$$
\Psi(S)(w) = \frac{1}{2}\bigl(H_S(\tau(w)) - H_S(\tau(-w))\bigr), \qquad H_S(t) := \frac{S(t)}{E(t)^2}.
$$
We determine $\ker \Psi$. Suppose $S \in V$ satisfies $\Psi(S) \equiv 0$, so $H_S(\tau(w)) = H_S(\tau(-w))$ for all $0 < |w| < \delta_1$. Let $B \subset \mathbb{C}$ be the finite set of finite critical values of $g_c$ (note $\infty \notin B$). By Proposition 1(5), $g_c : \mathbb{C} \setminus g_c^{-1}(B \cup \{\infty\}) \to \mathbb{C} \setminus B$ is a finite covering map of degree $D_g$ with path-connected total space, so its monodromy group $G \le S_{D_g}$ is transitive. Every $b \in B$ has a unique critical point in $g_c^{-1}(b)$ and it is simple, so a simple loop encircling only $b$ induces a transposition in $S_{D_g}$. Because such loops generate $\pi_1(\mathbb{C} \setminus B, s_0)$, $G$ is generated by transpositions. (Define $i \sim j$ if $i = j$ or $(i\,j) \in G$; since $(i\,j)(j\,k)(i\,j) = (i\,k)$ and conjugation by any generator $\tau = (a\,b) \in G$ preserves $\sim$ with $a \sim b$, every equivalence class is $G$-invariant; transitivity forces a single class, so $G = S_{D_g}$.) In particular, $G$ is 2-transitive.

Pick a regular value $s_0 \in \mathbb{C} \setminus B$ with $|s_0|$ sufficiently large that $t_1 = \tau(w_0)$ and $t_2 = \tau(-w_0)$ (with $w_0^{-M} = s_0$, $0 < |w_0| < \delta_1$) are two distinct points of $g_c^{-1}(s_0)$. Since $H_S(t_1(s)) - H_S(t_2(s)) \equiv 0$ near $s_0$ and $H_S$ is holomorphic on $\mathbb{C} \setminus \{\pm i p_j\} \supset \mathbb{C} \setminus g_c^{-1}(B \cup \{\infty\})$, analytic continuation along loops in $\pi_1(\mathbb{C} \setminus B, s_0)$ and 2-transitivity of $G$ imply that $H_S(t_a) = H_S(t_b)$ for every $s \in \mathbb{C} \setminus B$ and all $t_a, t_b \in g_c^{-1}(s)$. Thus $f(s) := H_S(t)$ (for any $t \in g_c^{-1}(s)$) is well defined and holomorphic on $\mathbb{C} \setminus B$. As $s \to b \in B$, every root in $g_c^{-1}(s)$ stays bounded and approaches $g_c^{-1}(b) \subset \mathbb{C} \setminus \{\pm i p_j\}$ where $E \neq 0$, so $f$ is bounded near $b$; by Riemann's removable singularity theorem, $f$ extends to an entire function on $\mathbb{C}$. As $|s| \to \infty$, a root $t_b(s) \in g_c^{-1}(s)$ approaching the simple pole $i p_1$ satisfies $|t_b(s) - i p_1| = \Theta(|s|^{-1})$, so $|E(t_b(s))| = \Theta(|s|^{-1})$ while $|S(t_b(s))| = O(1)$; hence $|f(s)| = |H_S(t_b(s))| = O(|s|^2)$ as $|s| \to \infty$. By Liouville's theorem, $f$ is a polynomial of degree at most $2$. Evaluating at large real $s$ (where $g_c^{-1}(s)$ contains real roots) shows $f \in \mathbb{R}[s]$, say $f(s) = \alpha_2 s^2 + \alpha_1 s + \alpha_0$. Thus
$$
S(t) = \alpha_2 N_c(t)^2 + \alpha_1 N_c(t) E(t) + \alpha_0 E(t)^2 \in K_0 := \operatorname{span}_{\mathbb{R}}\{E^2, N_c E, N_c^2\}.
$$
Hence $\dim_{\mathbb{R}} \ker \Psi = \dim_{\mathbb{R}}(V \cap K_0) \le 3$, and therefore $\dim_{\mathbb{R}} \Psi(V) \ge \dim_{\mathbb{R}} V - 3 = (q + 4) - 3 = q + 1$.

Pick $q + 1$ linearly independent elements of $\Psi(V)$. Because every $H_S(\tau(w))$ has valuation at least $4m - (q + 4)$ at $w = 0$, standard real Gaussian elimination on lowest-order terms yields polynomials $q_0, q_1, \dots, q_q \in V$ and strictly increasing odd integers $n_0 < n_1 < \dots < n_q$ such that
$$
\Psi(q_r)(w) = w^{n_r}\bigl(1 + h_r(w^2)\bigr) \qquad (0 \le r \le q),
$$
where each $h_r$ is holomorphic on $|z| < \delta_1^2$ with $h_r(0) = 0$ and real Taylor coefficients. For $R$ large enough that $R > 4M_0$ and $2^{2/M} R^{-2/M} < \delta_1^2/2$, define on the complex disk $|\sigma| \le 1/2$ the principal branch $w_R(\sigma) = R^{-1/M}(1 + \sigma)^{-1/M}$ and set
$$
\widetilde{q}_r(\sigma; R) := R^{n_r/M} \Psi(q_r)(w_R(\sigma)) = (1 + \sigma)^{-n_r/M}\bigl(1 + h_r(w_R(\sigma)^2)\bigr).
$$
For real $s \in [-M_0, M_0]$ and $\sigma = s/R \in [-1/4, 1/4]$, we have $g_c(\tau(\pm w_R(\sigma))) = w_R(\sigma)^{-M} = R + s$ with $\tau(w_R(\sigma)) > 2$ and $\tau(-w_R(\sigma)) < -2$, so $\tau(w_R(\sigma)) = \alpha_+(s)$ and $\tau(-w_R(\sigma)) = \alpha_-(s)$. As $R \to \infty$, $\sup_{|\sigma|\le 1/2} |w_R(\sigma)^2| \le 2^{2/M} R^{-2/M} \to 0$, so $\widetilde{q}_r(\sigma; R) \to \phi_r(\sigma) := (1 + \sigma)^{\gamma_r}$ ($\gamma_r := -n_r/M$) uniformly on $|\sigma| \le 1/2$, and hence in $C^{q+1}([-1/4, 1/4])$ by Cauchy's integral formula.

The $(q+1)\times(q+1)$ matrix $V_0$ with entries $(V_0)_{j,r} = \frac{1}{j!}\phi_r^{(j)}(0) = \binom{\gamma_r}{j}$ ($0 \le j, r \le q$) is invertible: since $\binom{\gamma}{j}$ is a polynomial of degree $j$ with leading coefficient $1/j!$, row operations transform $V_0$ into the Vandermonde matrix $(\gamma_r^j)$ with distinct nodes $\gamma_0 > \dots > \gamma_q$. Let $(V_R)_{j,r} = \frac{1}{j!}\widetilde{q}_r^{(j)}(0; R) \in \mathbb{R}$. Then $V_R \to V_0$, so for all sufficiently large $R$, $V_R$ is invertible with $\|V_R^{-1}\|_\infty \le 2\|V_0^{-1}\|_\infty$. Write $P_K(s) = \sum_{j=0}^q p_j s^j$, put $b_R = (p_0, Rp_1, \dots, R^q p_q)^T$ and $c_R = V_R^{-1} b_R \in \mathbb{R}^{q+1}$, and define
$$
S_R(t) := \sum_{r=0}^q (c_R)_r R^{n_r/M} q_r(t) \in V.
$$
Then $P_R(s) = \Phi_R(s/R)$ where $\Phi_R(\sigma) = \sum_{r=0}^q (c_R)_r \widetilde{q}_r(\sigma; R)$ satisfies $\frac{1}{j!}\Phi_R^{(j)}(0) = R^j p_j$ for $0 \le j \le q$. Thus $P_R(s) - P_K(s)$ vanishes to order $q + 1$ at $s = 0$. By Taylor's theorem, for all $|s| \le M_0$ (so $|s/R| \le 1/4$),
$$
|P_R(s) - P_K(s)| \le \frac{M_0^{q+1}}{(q+1)! R^{q+1}} \sup_{|\sigma|\le 1/4} |\Phi_R^{(q+1)}(\sigma)|, \qquad |P_R'(s) - P_K'(s)| \le \frac{M_0^q}{q! R^{q+1}} \sup_{|\sigma|\le 1/4} |\Phi_R^{(q+1)}(\sigma)|.
$$
Because $\|c_R\|_\infty = O(R^q)$ and $\sup_{|\sigma|\le 1/4} |\widetilde{q}_r^{(q+1)}(\sigma; R)| = O(1)$ uniformly in $R$, both errors are $O(1/R) \to 0$ as $R \to \infty$. $\square$

---

## 3. Reversible passage, rational field, and first-return map

Set $c_K := \frac{2K}{K-1} > 2$ (so $1 - 2/c_K = 1/K$). For $u \in [0, 1]$ and $t \in \mathbb{R}$, define
$$
C_\rho(t, u) = \frac{t(1 - t^2)}{c_K u + (c_K - 2)(1 - u)t^2 + \rho(1 - u)}, \qquad \chi(t, u) = t\bigl[u + (1 - u)t^2\bigr]^{-1/c_K}.
$$
Let $\Delta = u + (1 - u)t^2$. Direct differentiation gives (for $t \neq 0$, or $t \in \mathbb{R}$ when $u > 0$)
$$
\chi_t = \Delta^{-1/c_K - 1}\Bigl(u + \frac{1}{K}(1 - u)t^2\Bigr) > 0, \qquad \chi_u = -\frac{t(1 - t^2)}{c_K}\Delta^{-1/c_K - 1}, \qquad \chi_u + \chi_t C_0 = 0.
$$
For fixed $u \in [0, 1]$, $\chi(\cdot, u)$ is a strictly increasing smooth diffeomorphism of $(-1, 1) \setminus \{0\}$ onto itself (fixing $\pm 1$ and sending $t \to 0$ to $\xi \to 0$). Denote its inverse by $t = T(\xi, u)$, which is smooth on $\bigl((-1, 1) \setminus \{0\}\bigr) \times [0, 1]$. Since $K$ is odd, $\chi(t, 0) = t|t|^{-2/c_K} = t|t|^{1/K - 1} = t^{1/K}$, so
$$
T(\xi, 1) = \xi, \qquad T(\xi, 0) = \xi^K, \qquad \chi_t(\xi^K, 0) = \frac{1}{K}\xi^{-(K-1)} = \frac{1}{K\xi^{K-1}}.
$$
Moreover, for $0 < |\xi| < 1$ and $u \in [0, 1]$, writing $t = T(\xi, u)$ gives $\operatorname{sgn} t = \operatorname{sgn} \xi$ and $t^2 \le u + (1 - u)t^2 \le 1$ (since $0 < t^2 < 1$), so $t^2 \le |t|^{c_K}/|\xi|^{c_K} \le 1$; the upper bound yields $|t| \le |\xi|$ and the lower bound yields $|t|^{c_K - 2} \ge |\xi|^{c_K}$, i.e., $|t| \ge |\xi|^{c_K/(c_K - 2)} = |\xi|^K$. Thus $T(\xi, u)$ lies in the closed segment joining $\xi$ to $\xi^K$ for all $u \in [0, 1]$.

Fix a sufficiently large $R$ (to be chosen in Section 4). For $0 < d < 1$, define the scales
$$
h = d^{1/4}, \qquad h_1 = d^{5/4}, \qquad \rho = d^2, \qquad \mu = d^4, \qquad u(z) = \frac{z^2}{z^2 + \rho^2}.
$$
Define the rational vector field (with $\eps \in \mathbb{R}$)
$$
\dot{t} = D(z) + Z\Omega + \eps J - \eps B, \qquad \dot{z} = Z, \tag{1}
$$
where
\begin{align*}
Z &= \frac{-z^2 g_c'(t) + d^2 W(t)}{z^2 + d^2}, &
\Omega &= \frac{2z\rho^2 t(1 - t^2)}{(z^2 + \rho^2)\bigl(c_K z^2 + (c_K - 2)\rho^2 t^2 + \rho^3\bigr)} = u_z C_\rho(t, u), \\
J &= \frac{\mu W(t)^2 t^2}{z^2 + \mu^2 W(t)^2 + \mu^4}, &
B &= \frac{d\,S_R(t)}{2K E(t)^2\bigl((z + 2R)^2 + d^2\bigr)}.
\end{align*}
All denominators are strictly positive on $\mathbb{R}^2$ (since $c_K > 2$, $E > 0$, $d, \rho, \mu > 0$). Away from the two lines $z = 0$ and $z = -2R$, (1) converges smoothly on compact sets to the reference field $(D(z), -g_c'(t))$ as $d \downarrow 0$, uniformly for bounded $\eps$.

**Lemma 2 (ODE exit map stability).** Let $\eta \in \{+1, -1\}$, $\mathcal{X}_1 \Subset \mathcal{X}_0 \subset \mathbb{R}$ compact intervals with $\mathcal{X}_1 \subset \operatorname{int}(\mathcal{X}_0)$, and $\eps_1 > 0$. Suppose $f_d(x, \eps, v)$ (supported on $|v| \le V_d$) and $f_0(x, \eps, v)$ are piecewise continuous in $v$ (continuous on $[-V_d, V_d]$ for $f_d$ and on $\mathbb{R}$ for $f_0$) and $C^2$ in $(x, \eps)$ on $\mathcal{X}_0 \times [-\eps_1, \eps_1] \times \mathbb{R}$, with $f_0(x, 0, v) \equiv 0$, $\|f_0(\cdot, \cdot, v)\|_{C^2} \le \gamma(v) \in L^1(\mathbb{R})$, and
$$
\delta_d := \int_{\mathbb{R}} \|f_d(\cdot, \cdot, v) - f_0(\cdot, \cdot, v)\|_{C^2(\mathcal{X}_0 \times [-\eps_1, \eps_1])}\,dv \xrightarrow[d \downarrow 0]{} 0.
$$
Then there exists $\eps_* \in (0, \eps_1)$ such that the limiting ODE $x' = f_0(x, \eps, v)$ with $x(-\eta\infty) = a$ defines a $C^2$ exit map $p_0(a, \eps) = x_0(\eta\infty)$ on $\mathcal{X}_1 \times [-\eps_*, \eps_*]$ with $p_0(a, 0) = a$ and $\partial_\eps p_0(a, 0) = \int_{-\eta\infty}^{\eta\infty} \partial_\eps f_0(a, 0, v)\,dv$, and for all sufficiently small $d > 0$ the solutions of $x' = f_d(x, \eps, v)$ with $x(-\eta V_d) = a$ stay in $\mathcal{X}_0$ on $[-V_d, V_d]$ and their exit maps $p_d(a, \eps) = x_d(\eta V_d)$ converge to $p_0$ in $C^1(\mathcal{X}_1 \times [-\eps_*, \eps_*])$.

*Proof.* Put $L = \int_{\mathbb{R}} \gamma(v)\,dv$. Since $f_0(x, 0, v) \equiv 0$, choosing $\eps_* \in (0, \eps_1)$ small enough that $\eps_* L e^L < \operatorname{dist}(\mathcal{X}_1, \partial\mathcal{X}_0)/2$ ensures that every solution $x_0(v)$ with $x_0(-\eta\infty) = a \in \mathcal{X}_1$ and $|\eps| \le \eps_*$ exists on all of $\mathbb{R}$, stays at distance at least $\operatorname{dist}(\mathcal{X}_1, \partial\mathcal{X}_0)/2$ from $\partial\mathcal{X}_0$, and depends $C^2$ on $(a, \eps)$ by standard Picard iteration in $C^2(\mathcal{X}_1 \times [-\eps_*, \eps_*]; C_b(\mathbb{R}))$, with $\partial_\eps x_0(\eta\infty)|_{\eps=0} = \int_{-\eta\infty}^{\eta\infty} \partial_\eps f_0(a, 0, v)\,dv$. For $d$ small enough that $\delta_d e^{L + \delta_d} < \operatorname{dist}(\mathcal{X}_1, \partial\mathcal{X}_0)/2$ (note $f_d = 0$ for $|v| > V_d$, so $x_d(-\eta\infty) = a$ and $x_d(\eta\infty) = x_d(\eta V_d)$), Grönwall's inequality along $s = \eta v$ gives
$$
|x_d(v) - x_0(v)| \le \int_{-\infty}^{\eta v} \bigl(\gamma(\eta s) + \|f_d - f_0\|_{C^2}(\eta s)\bigr)|x_d(\eta s) - x_0(\eta s)|\,ds + \delta_d,
$$
hence $\|x_d - x_0\|_\infty \le \delta_d e^{L + \delta_d} \to 0$ (which in particular keeps $x_d$ strictly inside $\mathcal{X}_0$ on $[-V_d, V_d]$). Differentiating in $(a, \eps)$, the variational vectors $y_d = (\partial_a x_d, \partial_\eps x_d)$ and $y_0 = (\partial_a x_0, \partial_\eps x_0)$ satisfy linear ODEs whose coefficients differ in $L^1(\mathbb{R})$ by at most $\delta_d + L\|x_d - x_0\|_\infty$ (multiplied by $1 + \|y_0\|_\infty$), since $|\partial_{x,\eps} f_d(x_d) - \partial_{x,\eps} f_0(x_0)| \le \|f_d - f_0\|_{C^2} + \gamma|x_d - x_0|$. Applying Grönwall once more yields $\|y_d - y_0\|_\infty \to 0$, hence $p_d \to p_0$ in $C^1(\mathcal{X}_1 \times [-\eps_*, \eps_*])$. $\square$

**Proposition 2 (Local strip passages).**
1. *Excursion crossings ($z_0 = 0$).* For any $s \in \mathcal{I}$ and any real root $a_*$ of $g_c(t) = s$, let $\eta = -\operatorname{sgn} g_c'(a_*)$. There exist a compact interval $I_*$ containing $a_*$ in its interior and $\eps_* > 0$ such that for all sufficiently small $d > 0$, every trajectory of (1) entering the horizontal line $z = -\eta h$ at $(a, -\eta h)$ with $a \in I_*$ and $|\eps| \le \eps_*$ crosses $|z| \le h$ in positive time without leaving $(-1, 1) \setminus \{0\}$ and exits at $(p_{0,d}(a, \eps), \eta h)$. As $d \downarrow 0$, $p_{0,d} \to p_0$ in $C^1(I_* \times [-\eps_*, \eps_*])$, where $p_0$ is $C^2$ and satisfies
   $$
   p_0(a, 0) = a, \qquad g_c'(a)\,\partial_\eps p_0(a, 0) = \frac{\pi}{K}\,g_c'(a)\,a^{K+1}.
   $$
2. *Turn crossings ($z_0 = -2R$).* For any $|s| \le M_0$ and either turn $a_* = \alpha_\pm(s)$, let $\eta = -\operatorname{sgn} g_c'(a_*)$. There exist a compact interval $I_*$ containing $a_*$ in its interior and $\eps_* > 0$ such that for all sufficiently small $d > 0$, every trajectory of (1) entering $z = -2R - \eta h$ at $a \in I_*$ with $|\eps| \le \eps_*$ crosses $|z + 2R| \le h$ in positive time and exits at $(p_{-2R,d}(a, \eps), -2R + \eta h)$. As $d \downarrow 0$, $p_{-2R,d} \to p_{-2R}$ in $C^1(I_* \times [-\eps_*, \eps_*])$, where $p_{-2R}$ is $C^2$ and satisfies
   $$
   p_{-2R}(a, 0) = a, \qquad g_c'(a)\,\partial_\eps p_{-2R}(a, 0) = -\operatorname{sgn} g_c'(a_*)\,\frac{\pi}{2K}\,\frac{S_R(a)}{E(a)^2}.
   $$

*Proof.*
(1) Choose compact intervals $I_* \Subset \mathcal{X}_1 \Subset \mathcal{X}_0 \subset (-1, 1) \setminus \{0\}$ containing $a_*$ in their interiors, small enough that on $\mathcal{X}_0$ we have $\eta(-g_c'(t)) \ge c_g > 0$, and on the compact set $T(\mathcal{X}_0 \times [0, 1])$ (which stays in a small neighborhood of the closed segment joining $a_*$ to $a_*^K$) we have $\eta W(t) \ge c_W > 0$ (by Proposition 1(3)). Note $0 < t_{\min} \le |t| \le t_{\max} < 1$ on $T(\mathcal{X}_0 \times [0, 1])$.

Split the strip $|z| \le h$ into the *outer layers* $h_1 \le |z| \le h$ and the *inner layer* $|z| \le h_1$ (remember $h_1 = d^{5/4}$, $h = d^{1/4}$, $\rho = d^2$, $\mu = d^4$).
- On the outer layers $h_1 \le |z| \le h$ (note $h_1 = d^{5/4}$ ensures $z^2 \le d^{5/2} \ll d^2$ on the inner layer, so $\eta Z \ge c_W/2$ even if $g_c'$ vanishes inside the segment $[a_*, a_*^K]$, as happens on $\widehat{\mathcal{L}}_k^+$ for $k \ge 2$), for $t \in \mathcal{X}_0$, $Z$ is a convex combination of $-g_c'(t)$ and $W(t)$ (both having sign $\eta$ bounded below by $\min(c_g, c_W) > 0$), so $\eta Z \ge \min(c_g, c_W) > 0$ and $|1/Z|_{C^2_t} \le C$ uniformly in $d$ and $z$. Moreover, $z^2 \ge h_1^2 = d^{5/2} \gg \rho^2 = d^4 \gg \mu^2 = d^8$ keeps the $C^2_t$ norms of $\Omega$ and $J$ bounded by $C\rho^2/|z|^3$ and $C\mu/|z|^2$, respectively. Thus on $h_1 \le |z| \le h$, the ODE $dt/dz = (D + \eps J - \eps B)/Z + \Omega$ satisfies
  $$
  \int_{h_1 \le |z| \le h} \left\|\frac{D + \eps J - \eps B}{Z} + \Omega\right\|_{C^2_{t,\eps}}\,dz \le C\Bigl(h + \frac{\eps\mu}{h_1} + \eps d h + \frac{\rho^2}{h_1^2}\Bigr) = O(d^{1/4} + d^{11/4} + d^{5/4} + d^{3/2}) \to 0.
  $$
  Hence by Lemma 2 (with $f_0 \equiv 0$, $v = z$), the transit maps across $[-h, -h_1]$ and $[h_1, h]$ converge to the identity in $C^1$ as $d \downarrow 0$ (keeping $t \in \mathcal{X}_0$, and in fact mapping $I_*$ into $\operatorname{int}(\mathcal{X}_1)$ and a slightly larger interval around $\mathcal{X}_1$ into $\mathcal{X}_0$ for small $d$).
- On the inner layer $|z| \le h_1$, for all $t \in T(\mathcal{X}_0 \times [0, 1])$, we have $z^2 \le d^{5/2}$, so $\eta Z = \frac{d^2 \eta W(t) - z^2 \eta g_c'(t)}{z^2 + d^2} = \eta W(t) + O(d^{1/2}) \ge c_W/2 > 0$ for small $d$, and $|Z - W(t)|_{C^2_t} \le C z^2/d^2$. Switching to the invariant coordinate $\xi = \chi(t, u(z))$, we obtain
  $$
  \frac{d\xi}{dz} = \chi_t\bigl(T(\xi, u), u\bigr)\left(\frac{D + \eps J - \eps B}{Z} + u_z(C_\rho - C_0)\right).
  $$
  Rescale $v = z/\mu$ ($|v| \le V_d := h_1/\mu = d^{-11/4}$) and define $f_d(\xi, \eps, v) = \mu\frac{d\xi}{dz}(T(\xi, u(\mu v)), \eps, \mu v)$ for $|v| \le V_d$ (and $0$ outside), and
  $$
  f_0(\xi, \eps, v) := \frac{\eps \xi^{K+1}}{K}\,\frac{W(\xi^K)}{v^2 + W(\xi^K)^2}.
  $$
  Check the $L^1_v(C^2_{\xi,\eps})$ difference $\int_{\mathbb{R}} \|f_d - f_0\|_{C^2}\,dv$ on $\mathcal{X}_0 \times [-\eps_1, \eps_1]$:
  1. Since $T(\xi, u)$ and $\chi_t(T(\xi, u), u)$ have uniformly bounded $C^2$ norms on $\mathcal{X}_0 \times [0, 1]$ and $|1/Z|_{C^2_t} \le C$, the $D/Z$ and $\eps B/Z$ terms contribute $\int_{-h_1}^{h_1} C(1 + d)\,dz = O(h_1) = O(d^{5/4}) \to 0$.
  2. Since $c_K u + (c_K - 2)(1 - u)t^2 \ge \min(c_K, (c_K - 2)t_{\min}^2) > 0$ uniformly on $T(\mathcal{X}_0 \times [0, 1]) \times [0, 1]$, we have $|u_z(C_\rho - C_0)|_{C^2} \le C |z|\rho^5 / (z^2 + \rho^2)^3$, whose integral over $|z| \le h_1$ is $\le C\rho = O(d^2) \to 0$.
  (3) For the $\eps J/Z$ term, $\mu J(t, \mu v)/Z(t, \mu v) = \frac{W(t)^2 t^2}{Z(t, \mu v)(v^2 + W(t)^2 + \mu^2)}$. On $|v| \le d^{-1}$, we have $u = \frac{d^4 v^2}{d^4 v^2 + 1} \le d^2$ (so $\|T(\cdot, u) - (\cdot)^K\|_{C^2} = O(d^2)$ and $\|\chi_t(T(\cdot, u), u) - \frac{1}{K}(\cdot)^{-(K-1)}\|_{C^2} = O(d^2)$) and $z^2/d^2 = \mu^2 v^2/d^2 \le d^4$ (so $\|1/Z - 1/W\|_{C^2} = O(d^4)$); together with $\mu^2 = d^8$, the $C^2$ difference from $f_0$ is bounded by $C d^2 / (v^2 + c_W^2)$, integrating to $O(d^2) \to 0$. On $|v| \ge d^{-1}$, both the rescaled $\eps J/Z$ contribution and $f_0$ have $C^2$ norms bounded by $C / (v^2 + c_W^2)$, integrating to $O(d) \to 0$ (the remaining $D/Z$, $\eps B/Z$, and $u_z(C_\rho - C_0)$ terms in $f_d$ are already bounded in $L^1$ by items 1 and 2 above).

  Applying Lemma 2 (and noting that $\chi(\cdot, u(h_1)) \to \operatorname{id}$ and $T(\cdot, u(h_1)) \to \operatorname{id}$ in $C^2$ since $u(h_1) = 1/(1 + d^{3/2}) \to 1$) shows that the inner-layer transit map converges in $C^1$ to $p_0(a, \eps)$, where $p_0(a, 0) = a$ and
  $$
  \partial_\eps p_0(a, 0) = \frac{a^{K+1}}{K}\int_{-\eta\infty}^{\eta\infty} \frac{W(a^K)}{v^2 + W(a^K)^2}\,dv = \frac{a^{K+1}}{K}\cdot \eta\pi\operatorname{sgn}(W(a^K)) = \frac{\pi}{K}\,a^{K+1},
  $$
  since $\operatorname{sgn}(W(a^K)) = \eta$. Composing the two outer-layer maps (tending to $\operatorname{id}$ in $C^1$) with the inner-layer map proves (1), and $\eta Z > 0$ throughout guarantees traversal in positive time.

(2) Choose $I_* \Subset \mathcal{X}_0$ around $a_* = \alpha_\pm(s)$ with $\eta(-g_c'(t)) \ge c_g > 0$ on $\mathcal{X}_0$. On $|z + 2R| \le h$ and $t \in \mathcal{X}_0$, we have $Z = -g_c'(t) + O(d^2/R^2)$ smoothly with $\eta Z \ge c_g/2 > 0$ for small $d$. Setting $v = (z + 2R)/d$ ($|v| \le V_d := h/d = d^{-3/4}$), the rescaled ODE for $dt/dv$ has $D/Z + \Omega + \eps J/Z$ integrating in $C^2_{t,\eps}$ to $O(h + \rho^2/R^3 + \mu/R^2) \to 0$ (since $R > 2h$ implies $|z| \ge R$ on the strip), while $-\eps B/Z$ becomes
$$
\frac{-\eps S_R(t)}{2K E(t)^2 Z(1 + v^2)} \longrightarrow f_0(t, \eps, v) := \frac{\eps S_R(t)}{2K E(t)^2 g_c'(t)(1 + v^2)}
$$
in $L^1_v(C^2_{t,\eps})$ (using $|Z + g_c'| = O(d^2/R^2)$ in $C^2_t$ and $\int_{|v| > V_d} (1 + v^2)^{-1}\,dv = O(d^{3/4}) \to 0$). Lemma 2 yields $p_{-2R,d} \to p_{-2R}$ in $C^1$ with $p_{-2R}(a, 0) = a$ and
$$
g_c'(a)\,\partial_\eps p_{-2R}(a, 0) = \frac{\eta\pi}{2K}\,\frac{S_R(a)}{E(a)^2} = -\operatorname{sgn} g_c'(a_*)\,\frac{\pi}{2K}\,\frac{S_R(a)}{E(a)^2}.
$$
Since $\eta Z > 0$, the crossing occurs in positive time. $\square$

**Proposition 3 (First-return map on $\mathcal{I}$ and across the gaps).**
1. For all sufficiently large fixed $R$, define $\Pi_{R,0}(s, \eps)$ by following the reference flow from $\Sigma$ at energy $s \in \mathcal{I}$, replacing $a$ by $p_{z_0}(a, \eps)$ at each of the $2m + M - 2$ hits of $z = 0$ and two hits of $z = -2R$, and recording the return energy on $\Sigma$. There exists $\eps_0 > 0$ such that $\Pi_{R,0}$ is well defined and $C^2$ on a neighborhood of $\mathcal{I} \times [-\eps_0, \eps_0]$, with
   $$
   \Pi_{R,0}(s, 0) = s, \qquad \partial_\eps \Pi_{R,0}(s, 0) = \frac{\pi}{K}\bigl[\mathcal{M}(s) + P_K(s) - P_R(s)\bigr]. \tag{2}
   $$
   For all sufficiently small $d > 0$, the first-return map $\Pi_{R,d}(\cdot, \eps)$ of (1) exists on a neighborhood of $\mathcal{I} \times [-\eps_0, \eps_0]$, converges to $\Pi_{R,0}$ in $C^1$, and every returning arc lies in $\operatorname{int}(\mathcal{A})$ and avoids $\overline{\Sigma}$ between departure and arrival.
2. Let $[x_-, x_+]$ be the smallest closed interval on $\Sigma$ containing the ordinates of all energies in $\mathcal{I}$. For all sufficiently large fixed $R$ and all sufficiently small $\eps, d > 0$, the first-return map of (1) is defined and real analytic at every ordinate in $[x_-, x_+]$, and each open arc before return avoids $\overline{\Sigma}$.

*Proof.*
(1) For each $s \in \mathcal{I}$, the reference circuit has $2m + M - 2$ transverse crossings of $z = 0$, two transverse crossings of $z = -2R$, and one return to $\Sigma$. Enclose each horizontal crossing in a disjoint box $|z - z_0| \le h_0$ in which $g_c'(t) \neq 0$ (and avoiding $t = 0, \pm 1$ for $z_0 = 0$). Between boxes (and splitting at $\Sigma$), the reference arcs stay strictly away from $z = 0, -2R$, so the flow of (1) converges smoothly in $(t, z, \eps)$ to the reference flow as $d \downarrow 0$. Inside each box, on the tails $h \le |z - z_0| \le h_0$, the difference between $(D + \eps J - \eps B)/Z + \Omega$ and $D/(-g_c')$ is bounded in $C^1_{t,\eps}$ by $C(d^2/|z - z_0|^2 + \rho^2/|z - z_0|^3 + \mu/|z - z_0|^2 + d)$ (for $z_0 = 0$) and $C_R(d^2/R^2 + \rho^2/R^3 + \mu/R^2 + d/((z+2R)^2 + d^2))$ (for $z_0 = -2R$), whose integrals over $h \le |z - z_0| \le h_0$ vanish as $d \downarrow 0$ (since $d^2/h = d^{7/4}$, $\rho^2/h^2 = d^{7/2}$, $\mu/h = d^{15/4}$, and for the turn tail $\int_{h \le |w| \le h_0} \frac{d}{w^2 + d^2}\,dw \le \frac{2d}{h} = 2 d^{3/4} \to 0$, or uniformly $O_R(d/h^2) = O_R(d^{1/2})$). Combining with Proposition 2 and smooth dependence of transverse hitting maps (plus compactness of $\mathcal{I}$) yields $\Pi_{R,0} \in C^2$, $\Pi_{R,d} \to \Pi_{R,0}$ in $C^1$, and the orbit-location properties. Because $F$ is conserved along reference arcs and each local insertion shifts $F(a, z_0)$ to first order in $\eps$ by $g_c'(a)\,\partial_\eps p_{z_0}(a, 0)$, the chain rule and Proposition 2 give
$$
\partial_\eps \Pi_{R,0}(s, 0) = \frac{\pi}{K}\sum_{\substack{g_c(a) = s \\ a \in \mathbb{R}}} g_c'(a) a^{K+1} - \frac{\pi}{2K}\left(\frac{S_R(\alpha_+(s))}{E(\alpha_+(s))^2} - \frac{S_R(\alpha_-(s))}{E(\alpha_-(s))^2}\right) = \frac{\pi}{K}\bigl[\mathcal{M}(s) + P_K(s) - P_R(s)\bigr].
$$

(2) Fix $R > 2(h_g + k_g)$ as in Section 2. For every $s \in [\min \mathcal{I}, \max \mathcal{I}]$, the upper reference arc at $t = \pm 1$ satisfies $z = 2(s - g_c(\pm 1)) / (1 + \sqrt{1 + (s - g_c(\pm 1))/R})$, hence $|z| \le 2|s - g_c(\pm 1)| < h_g < R/2$ (and $g_c(t) > \max \mathcal{I}$ for $|t| \ge 1$ by choice of $\lambda, c$). On the outer left arc from $\Sigma$ to $t = -1$ (upper) and the outer right arc from $t = 1$ (upper) to $\Sigma$, the only crossing of $z \in \{0, -2R\}$ is at the turn $\alpha_\pm(s)$, where Proposition 2(2) requires only $g_c' \neq 0$. Thus, as in (1), for small $\eps, d > 0$ (and compactness of $[x_-, x_+]$), starting on a slightly larger open interval containing $[x_-, x_+]$ on $\Sigma$, the flow going forward on the left reaches $t = -1$ with $|z| < h_g$, and going backward on the right reaches $t = 1$ with $|z| < h_g$, staying strictly on the respective sides $t < 0$ and $t > 0$ away from $\Sigma$.

For $\delta = \pm 1$, consider the compact trapezoid $\mathcal{Q}_\delta = \{-1 \le \delta t \le 0,\; |z| \le h_g + k_g(1 + \delta t)\}$ under the oriented field $\delta(\dot{t}, \dot{z})$. On $\mathcal{Q}_\delta$, $|z| \le h_g + k_g < R/2$, so $D(z) = 1 + z/(2R) > 3/4$ and $|z + 2R| > 3R/2$; also $J \ge 0$ and $B = O_R(d)$, so for small $\eps, d > 0$ we have $\dot{t} - \Omega\dot{z} = D + \eps J - \eps B \ge 1/2 > 0$. On the sloping sides $|z| = h_g + k_g(1 + \delta t)$, we have $|z| \ge h_g > 1$ (away from $z = 0, -2R$), so $|\dot{z}| < k_g \dot{t}$ for small $\eps, d$ by choice of $k_g$, meaning $\delta(\dot{t}, \dot{z})$ points strictly inward. At $t = -\delta$ and $t = 0$, $\Omega = 0$, so $\dot{t} \ge 1/2 > 0$; thus $\delta(\dot{t}, \dot{z})$ enters strictly at $t = -\delta$ and exits strictly at $t = 0$ on $\Sigma^+ := \{(0, z) : z > -2R\}$ (since $|z| < R/2 < 2R$).

To prove finite-time exit from $\mathcal{Q}_\delta$, put $\psi(t) = t(1 - t^2)$, $p_\rho(t) = (c_K - 2)t^2 + \rho$, $\Lambda(t, z) = (1 - u(z))p_\rho(t) + c_K u(z) \ge \min(\rho, c_K) > 0$, and $\sigma_\rho(t) = \psi'(t) + c_K - p_\rho(t)$, so $\Lambda\Omega = \psi u_z$. For $\vartheta > 0$, set $\varphi = \vartheta/(\psi^2 + \vartheta)$ and let $Q(t) > 0$ solve $Q'/Q = -\sigma_\rho \psi / (\psi^2 + \vartheta)$ on $[-1, 1]$. Define
$$
\mathcal{T}(t, z) = \int_0^t Q(v)\bigl[p_\rho(v) + \varphi(v)(\sigma_\rho(v)^2 + 1)\bigr]\,dv - Q(t)\psi(t)u(z).
$$
Using $(Q'/Q)\psi = -\sigma_\rho(1 - \varphi)$ and $p_\rho + (\sigma_\rho - \psi')u = \Lambda$, differentiation along (1) gives
$$
\frac{\dot{\mathcal{T}}}{Q} = \Lambda(\dot{t} - \Omega\dot{z}) + \varphi(\sigma_\rho^2 + 1 - \sigma_\rho u)\dot{t}.
$$
The first term has a positive lower bound $\gamma_0 = \frac{1}{2}\min(\rho, c_K)$ on $\mathcal{Q}_\delta$. At zeros of $\psi$ ($t = 0, \pm 1$), $\Omega = 0$ so $\dot{t} \ge 1/2$; by compactness, there is $\eta_0 > 0$ such that $\dot{t} > 0$ whenever $|\psi(t)| \le \eta_0$ on $\mathcal{Q}_\delta$. There, since $0 \le u < 1$, we have $\sigma_\rho^2 + 1 - \sigma_\rho u \ge \sigma_\rho^2 + 1 - |\sigma_\rho| \ge 3/4 > 0$, so the second term is positive. Where $|\psi(t)| \ge \eta_0$, we have $\varphi \le \vartheta/\eta_0^2$, so choosing $\vartheta > 0$ sufficiently small bounds the magnitude of the second term by $\gamma_0/2$. Thus $\dot{\mathcal{T}}$ has a strictly positive minimum on $\mathcal{Q}_\delta$, so $\delta\dot{\mathcal{T}}$ (the derivative of $\mathcal{T}$ along the oriented field $\delta(\dot{t}, \dot{z})$) is strictly bounded away from $0$ with constant sign $\delta$ on compact $\mathcal{Q}_\delta$, forcing every trajectory entering at $t = -\delta$ to exit at $t = 0$ (on $\Sigma^+$) in finite time.

Let $f_-(x)$ and $f_+(x)$ be the resulting ordinates on $\Sigma^+$ reached from lower ordinate $x \in \Sigma$ via the left (forward) and right (backward) arcs. Both maps are continuous by transversality and injective (hence strictly monotone) by uniqueness of solutions. On $t = 0$, since $\Omega = J = S_R = 0$ (recall $S_R(0) = 0$), we have $\dot{t} = D(z) > 0$ on $\Sigma^+$, so every crossing of $\Sigma^+$ is left-to-right in forward time. Thus the endpoint returns $x_- \mapsto x_-'$ and $x_+ \mapsto x_+'$ from (1) cross $\Sigma^+$ exactly once, giving $f_-(x_-) = f_+(x_-')$ and $f_-(x_+) = f_+(x_+')$. Since $x_\pm' \to x_\pm$ as $(\eps, d) \to (0, 0)$, $f_+$ is defined between $x_-'$ and $x_+'$ for small $\eps, d$. By strict monotonicity and the intermediate value theorem, every $x \in [x_-, x_+]$ admits a unique $y$ between $x_-'$ and $x_+'$ with $f_+(y) = f_-(x)$, yielding a first return avoiding $\overline{\Sigma}$ in between. Because (1) is real analytic and arrival at $\Sigma$ is transverse, the implicit function theorem guarantees that this first-return map is real analytic at every point of $[x_-, x_+]$. $\square$

---

## 4. Polynomial clearing, shear, exact degree balancing, and proof of Theorem 1

*Choice of parameters.* For each $n \ge 108$, put $k = \lfloor n / 108 \rfloor \ge 1$ and set
$$
b = 6k, \qquad m = 12k^2, \qquad M = 54k^2, \qquad q = 156k^2, \qquad K = Mq - 1 = 8424k^4 - 1.
$$
Note that $b \ge 6$, $m \ge 12$, $M \ge 54$ are all even, $q \ge 156$, and $K \ge 8423$ is odd.

Construct $(g_c, E, W, I_1, \dots, I_{m-1}, P_K)$ by Proposition 1. On each $I_i$, $\mathcal{M}$ has at least $K - 1$ simple zeros in $\operatorname{int}(I_i)$, yielding $(m - 1)(K - 1) = (12k^2 - 1)(8424k^4 - 2)$ pairwise disjoint closed subintervals $J_\alpha \subset \operatorname{int}(\mathcal{I})$ and a constant $\mu_0 > 0$ such that on every $J_\alpha$, $\mathcal{M}$ has opposite signs with $|\mathcal{M}| \ge 2\mu_0$ at the endpoints and $|\mathcal{M}'| \ge 2\mu_0$ throughout. By Lemma 1, fix $R > 2(h_g + k_g)$ sufficiently large that Proposition 3(1) applies and $\|P_R - P_K\|_{C^1([-M_0, M_0])} < \mu_0$. Then by (2), $F_R(s) := \partial_\eps \Pi_{R,0}(s, 0)$ satisfies $|F_R| \ge \pi\mu_0/K$ with opposite signs at the endpoints of each $J_\alpha$, and $|F_R'| \ge \pi\mu_0/K$ throughout $J_\alpha$. By Taylor's theorem on $\Pi_{R,0} \in C^2$, fix $\eps \in (0, \eps_0)$ small enough that Proposition 3(2) applies and $\Phi_{R,0,\eps}(s) := (\Pi_{R,0}(s, \eps) - s)/\eps$ satisfies $|\Phi_{R,0,\eps}| \ge \pi\mu_0/(2K)$ (opposite signs at endpoints) and $|\Phi_{R,0,\eps}'| \ge \pi\mu_0/(2K)$ on each $J_\alpha$, with $\eps|\Phi_{R,0,\eps}'| < 1/4$ on $\mathcal{I}$. Then fix $d > 0$ small enough that Proposition 3(1)–(2) apply and $\Phi_{R,d,\eps}(s) := (\Pi_{R,d}(s, \eps) - s)/\eps$ has opposite signs at the endpoints of each $J_\alpha$ and $|\Phi_{R,d,\eps}'| \ge \pi\mu_0/(4K) > 0$ throughout $J_\alpha$ (with $\eps|\Phi_{R,d,\eps}'| < 1/2$). Thus on each $J_\alpha$, $\Pi_{R,d}(\cdot, \eps)$ has a unique fixed point $s_\alpha \in \operatorname{int}(J_\alpha)$, with multiplier $\Pi_{R,d}'(s_\alpha, \eps) = 1 + \eps\Phi_{R,d,\eps}'(s_\alpha) \in (1/2, 3/2) \setminus \{1\}$ (hyperbolic).

*Clearing denominators.* Write $g_c' = U_g / E^2$, where $U_g = N_c' E - N_c E'$. Multiply (1) by the strictly positive polynomial
$$
\mathcal{D} := E^2(z^2 + d^2)(z^2 + \rho^2)\bigl(c_K z^2 + (c_K - 2)\rho^2 t^2 + \rho^3\bigr)(z^2 + \mu^2 W^2 + \mu^4)\bigl((z + 2R)^2 + d^2\bigr)
$$
to obtain the polynomial vector field $(U_1, U_2) = \bigl(\mathcal{D}(D + Z\Omega + \eps J - \eps B),\; \mathcal{D} Z\bigr)$, which has identical oriented orbits and return maps.

*Newton-polygon degree bounds under the shear.* For any nonzero polynomial $P(t, z) = \sum c_{p,s} t^p z^s$, define $\Phi_b(P) := \max_{c_{p,s} \neq 0} (p/b + b s)$. Then $\Phi_b(P + Q) \le \max(\Phi_b(P), \Phi_b(Q))$ and $\Phi_b(PQ) = \Phi_b(P) + \Phi_b(Q)$. We have the exact degree bounds (for all $k \ge 1$):
- $\deg E^2 = 4m = 48k^2$, so $\Phi_b(E^2) = 48k^2/(6k) = 8k$.
- $\deg N_c = 2m + M = 78k^2$, $\deg E = 2m = 24k^2$, so $\deg U_g \le 4m + M - 1 = 102k^2 - 1$.
- $\deg W = 4m + M - 7 = 102k^2 - 7$, so $\deg(W^2) = 204k^2 - 14$.
- $\deg S_R \le q + 4 = 156k^2 + 4$.
- $\Phi_b(z^2 + d^2) = \Phi_b(z^2 + \rho^2) = \Phi_b((z+2R)^2 + d^2) = 2b = 12k$.
- $\Phi_b(c_K z^2 + (c_K - 2)\rho^2 t^2 + \rho^3) = \max(2b, 2/b) = 12k$.
- $\Phi_b(z^2 + \mu^2 W^2 + \mu^4) = \max\bigl(12k, (204k^2 - 14)/(6k)\bigr) = 34k - \frac{7}{3k}$ (since $34k - \frac{7}{3k} \ge 31\frac{2}{3} > 12$ for $k \ge 1$).
- $\Phi_b(D(z)) = b = 6k$.
- For $Z_{\mathrm{num}} := -z^2 U_g + d^2 W E^2$: $\Phi_b(z^2 U_g) \le 12k + (102k^2 - 1)/(6k) = 29k - \frac{1}{6k}$, and $\Phi_b(W E^2) = (150k^2 - 7)/(6k) = 25k - \frac{7}{6k}$; hence $\Phi_b(Z_{\mathrm{num}}) \le 29k - \frac{1}{6k}$.
- $\Phi_b(2z\rho^2 t(1 - t^2)) = 6k + \frac{3}{6k} = 6k + \frac{1}{2k}$.
- $\Phi_b(\mu W^2 t^2) = (204k^2 - 12)/(6k) = 34k - \frac{2}{k}$.
- $\Phi_b(d S_R / (2K)) \le (156k^2 + 4)/(6k) = 26k + \frac{2}{3k}$.

Summing $\Phi_b$ for each of the four summands of $U_1$ and for $U_2$ (canceling common factors $E^2(z^2+d^2)$ in $Z$, $(z^2+\rho^2)(c_K z^2 + \dots)$ in $\Omega$, $(z^2 + \mu^2 W^2 + \mu^4)$ in $J$, and $E^2((z+2R)^2 + d^2)$ in $B$):
\begin{align*}
\Phi_b(\mathcal{D} D) &= 8k + 12k + 12k + 12k + \Bigl(34k - \frac{7}{3k}\Bigr) + 12k + 6k = 96k - \frac{7}{3k}, \\
\Phi_b(\mathcal{D} Z \Omega) &\le \Bigl(29k - \frac{1}{6k}\Bigr) + \Bigl(6k + \frac{1}{2k}\Bigr) + \Bigl(34k - \frac{7}{3k}\Bigr) + 12k = 81k - \frac{2}{k}, \\
\Phi_b(\mathcal{D} \eps J) &\le 8k + 12k + 12k + 12k + \Bigl(34k - \frac{2}{k}\Bigr) + 12k = 90k - \frac{2}{k}, \\
\Phi_b(\mathcal{D} \eps B) &\le 12k + 12k + 12k + \Bigl(34k - \frac{7}{3k}\Bigr) + \Bigl(26k + \frac{2}{3k}\Bigr) = 96k - \frac{5}{3k}, \\
\Phi_b(U_2) = \Phi_b(\mathcal{D} Z) &\le \Bigl(29k - \frac{1}{6k}\Bigr) + 12k + 12k + \Bigl(34k - \frac{7}{3k}\Bigr) + 12k = 99k - \frac{5}{2k}.
\end{align*}
Therefore $\Phi_b(U_1) < 96k$ and $\Phi_b(U_2) < 99k$ for all $k \ge 1$.

Now apply the global polynomial diffeomorphism $\Phi_\kappa(t, z) = (x, y) = (t, t^b + \kappa z)$ ($\kappa > 0$). For each polynomial $U_j(t, z)$, form $\widehat{U}_j(x, y)$ by linearly extending the substitution
$$
t^{b j_0 + r} z^s \longmapsto x^r y^{j_0}\left(\frac{y - x^b}{\kappa}\right)^s \qquad (0 \le r < b).
$$
Each substituted monomial has total degree $r + j_0 + b s = r + \lfloor (b j_0 + r)/b + b s \rfloor \le (b - 1) + \lfloor \Phi_b(U_j) \rfloor$. Since $\Phi_b(U_1) < 96k$ and $\Phi_b(U_2) < 99k$ are strict inequalities against integers, we have $\lfloor \Phi_b(U_1) \rfloor \le 96k - 1$ and $\lfloor \Phi_b(U_2) \rfloor \le 99k - 1$, yielding
$$
\deg \widehat{U}_1 \le (6k - 1) + (96k - 1) = 102k - 2, \qquad \deg \widehat{U}_2 \le (6k - 1) + (99k - 1) = 105k - 2.
$$
Consider the physical planar polynomial vector field
$$
\dot{x} = \widehat{U}_1(x, y), \qquad \dot{y} = b x^{b-1}\widehat{U}_1(x, y) + \kappa \widehat{U}_2(x, y) + \kappa^2 x^n. \tag{3}
$$
Since $\deg(b x^{b-1}\widehat{U}_1) \le (6k - 1) + (102k - 2) = 108k - 3 < 108k \le n$ and $\deg \widehat{U}_2 \le 105k - 2 < n$, the term $\kappa^2 x^n$ is the unique monomial of degree $n$, so (3) has **exact total degree $n$**.

Pulling (3) back by $\Phi_\kappa$ yields $(\dot{t}, \dot{z}) = \bigl(\widehat{U}_1(t, t^b + \kappa z),\; \widehat{U}_2(t, t^b + \kappa z) + \kappa t^n\bigr)$. Each substituted monomial pulls back to $t^r(t^b + \kappa z)^{j_0} z^s$, which converges to $t^{bj_0 + r} z^s$ in $C^\infty$ on every compact subset of $\mathbb{R}^2$ as $\kappa \downarrow 0$, and $\kappa t^n \to 0$ in $C^\infty$ on compact sets. By Proposition 3(2), the open arc of each trajectory starting on $[x_-, x_+] \subset \Sigma$ stays in a fixed compact set and avoids $\overline{\Sigma}$ before returning transversely to $\Sigma$. By a finite open cover of $[x_-, x_+]$ and transverse flow boxes, for sufficiently small $\kappa > 0$ the pulled-back field still possesses a real analytic first-return map across $[x_-, x_+]$ (with open arcs avoiding $\overline{\Sigma}$) converging in $C^1([x_-, x_+])$ to $\Pi_{R,d}(\cdot, \eps)$. Thus all $(m - 1)(K - 1) = N(n)$ simple fixed points persist in $(x_-, x_+)$ with positive derivatives different from $1$, corresponding to $N(n)$ hyperbolic limit cycles each meeting $\overline{\Sigma}$ once transversely.

*Nesting.* Let $C_1, C_2$ be two distinct counted cycles meeting $\Sigma$ at $(0, x_1)$ and $(0, x_2)$ with $x_1 < x_2 < -2R$. The unbounded connected ray $\{(0, z) : z < x_1\} \subset \Sigma$ is disjoint from both $C_1$ and $C_2$, so it lies in the exterior (unbounded complementary component) of both. Following $\Sigma$ upward across the single transverse intersection $(0, x_1)$ with $C_1$ enters the bounded complementary component $\operatorname{int}(C_1)$; since $C_1 \cap \overline{\Sigma} = \{(0, x_1)\}$, the point $(0, x_2)$ lies in $\operatorname{int}(C_1)$. Because $C_2$ is connected and disjoint from $C_1$, we have $C_2 \subset \operatorname{int}(C_1)$. The closure of the exterior of $C_1$ is connected, unbounded, and disjoint from $C_2$, so it lies in the exterior of $C_2$; taking complements yields $\operatorname{int}(C_2) \subset \operatorname{int}(C_1)$ strictly. The global diffeomorphism $\Phi_\kappa$ preserves nesting, hyperbolicity, and real analyticity of the first-return map, mapping $\Sigma$ to the open vertical ray $\{(0, y) : y < -2\kappa R\}$.

*Asymptotics.* With $k = \lfloor n / 108 \rfloor$, we have $n/108 - 1 < k \le n/108$, so $N(n) = (12k^2 - 1)(8424k^4 - 2) = 101\,088\,k^6 + O(k^4) = \frac{101\,088}{108^6} n^6 + O(n^5)$, giving
$$
\liminf_{n \to \infty} \frac{H(n)}{n^6} \ge \frac{101\,088}{108^6} = \frac{13}{204\,073\,344}. \qquad \square
$$

---

## 5. Remarks

1. **Analytical optimum of this exact $(m, M, q, b)$ template.** Allowing real ratios $m \sim a b^2$, $M \sim \mu b^2$, $q \sim \beta b^2$, the leading constraints $\deg(x^{b-1}\widehat{U}_1)/b \le \gamma$ and $\deg(\widehat{U}_2)/b \le \gamma$ give $12a + 2\mu + 11 \le \gamma$ (from $\mathcal{D} D$), $8a + 2\mu + \beta + 8 \le \gamma$ (from $\mathcal{D} \eps B$), and $\max(12a + 3\mu + 9, 16a + 3\mu + 7) \le \gamma$ (from $U_2$). Balancing the first two sets $\beta = 4a + 3$, $\mu = \frac{6}{5}a + \frac{11}{10}$, and maximizes $a(4a + 3)/(1.2a + 1.1)^5$ at the unique positive root $a^* = (\sqrt{346} - 7)/36 > 0.3222520899$ of $144a^2 + 56a - 33 = 0$, yielding $\mu^* > 1.4867025079$, $\beta^* > 4.2890083597$, $\gamma^* > 17.8404300950$, and leading constant in $(6.3730127 \times 10^{-8},\; 6.3730128 \times 10^{-8})$ (certified via `flint.arb`). The clean rational triple $(1/3, 3/2, 13/3)$ with $\gamma = 18$ achieves $> 99.9567\%$ of this optimum and produces an explicit formula valid for every $n \ge 108$.
2. **Unlocalized turn perturbation (not claimed as proved here).** Removing $((z + 2R)^2 + d^2)$ from $\mathcal{D}$ and taking $B_R(t) = S_R(t)/E(t)^2$ gives a candidate balance $(a, \mu, \beta, \gamma) = (7/24, 7/6, 7/3, 14)$ with constant $1/9\,483\,264 \approx 1.0545 \times 10^{-7}$ before accounting for the $(+2, +1)$ shear remainder bounds, and $\approx 7.064 \times 10^{-8}$ after accounting for them. Proving full rank of the corresponding unlocalized Abel-type integral basis $\int_{\alpha_-(s)}^{\alpha_+(s)} g_c'(t) t^j E(t)^{-2} (1 + (s - g_c(t))/R)^{-1/2}\,dt$ for $j < 4m - M$ involves moment nondegeneracy beyond the Laurent-series proof of Lemma 1, so it is left open here.
3. **Finite-degree comparison with `hilbert-sextic.tex`.** Note $N(108) = 92\,642$ versus $N_{\mathrm{old}}(108) = 48$ ($1930\times$), and $N(1080) = 101\,003\,757\,602$ versus $N_{\mathrm{old}}(1080) = 2\,175\,102\,720$ ($46.44\times$). Distinguishing first success from permanent validity (checked directly in `verify.py`):
   - $N(n) > n^2$ holds for every $n \ge 108$ (no failures).
   - $N(n) > \lfloor n/12\rfloor^4$ (Lundberg's floored bound) holds for every $n \ge 108$ (no failures).
   - $N(n) > (n/12)^4$ first holds at $n = 108$, fails for $n = 210\text{--}215$ (e.g. $12^4 N(215) = 1{,}921{,}024{,}512 < 2{,}136{,}750{,}625 = 215^4$), and holds for **every** $n \ge 216$.
   - $N(n) > n^4$ first holds at $n = 3996$, fails on $n = 4014\text{--}4103$ and $n = 4177\text{--}4211$, and holds for **every** $n \ge 4212$ (versus `hilbert-sextic.tex`: $N_{\mathrm{old}}(n) > n^4$ first holds at $n = 24\,418$, fails on $24\,433\text{--}24\,475$ and $24\,520\text{--}24\,533$, and holds for every $n \ge 24\,534$).
   Theorem 1 does not give any upper bound on $H(n)$ and does not improve small-degree bounds ($n < 108$).

## Sources opened and checked

- `https://arxiv.org/html/2612.01169v1` — E. Lundberg, *A quartic lower bound for the Hilbert number* (Dec. 2026): Theorem 1 ($\liminf_{n\to\infty} H(n)/n^4 \ge 12^{-4}$) and Lemma 6 (polynomial approximation on sheared circles).
- `https://github.com/agerko1729/hilbert-16-sextic` (`README.md`, `paper/v2/hilbert-sextic.tex`, Dec. 2026): Theorem 1.1 ($N(n) = (b^2-1)b^4$, $b = 2\lfloor n/58\rfloor$, $\liminf_{n\to\infty} H(n)/n^6 \ge 29^{-6}$), Proposition `prop:balance`, and the reversible-passage / polynomial-shear framework adapted here with self-contained proofs.
- `https://export.arxiv.org/abs/2612.15971` — H. Chen, H. He, and M. Jia, *Three configurations of twenty-five limit cycles in cubic systems* (Dec. 2026, abstract checked).
- `https://export.arxiv.org/abs/2611.37789` — *A power lower bound for the Hilbert numbers of planar polynomial vector fields* (abstract checked).
- `https://export.arxiv.org/abs/2407.13465` — *A note on Hilbert 16th Problem* (abstract checked).
- `https://export.arxiv.org/abs/2411.09594` — *A note on a recent attempt to solve the second part of Hilbert's 16th Problem* (abstract checked).

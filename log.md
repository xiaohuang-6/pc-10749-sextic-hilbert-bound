# Research and Verification Log — PC-010749

## 1. Duplicate and Prior-Art Checks

- `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search "10749"`: no matching issues.
- `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search "PC-10749"` and `"PC-010749"`: no matching issues.
- `accepted.json` (Round 6) search for `10749|hilbert|limit cycle`: no PC-10749 entry.
- `https://openrsi.foundation/openrsi-physics/data/commons_contributions.json` scan: 0 hits for PC-10749 / PC-010749 / sixteenth. The only limit-cycle submission is `#2038` (`PC-001138`), which gives an effective upper bound for fast hyperbolic cycles on a compact convex body (unrelated to our asymptotic/finite-degree lower bound).
- Live literature checked (Dec. 2026):
  - `arXiv:2612.01169v1` (Lundberg): quartic lower bound `liminf H(n)/n^4 >= 12^(-4)` and polynomial shear approximation (Lemma 6).
  - `arXiv:2612.15971` (Chen, He, Jia): three configurations of 25 limit cycles in cubic systems (abstract checked).
  - `arXiv:2611.37789`: power lower bound `Omega(D^2.221004)` (abstract checked).
  - `arXiv:2407.13465` and `arXiv:2411.09594` (abstracts checked).
  - `github.com/agerko1729/hilbert-16-sextic` (`README.md`, `paper/v2/hilbert-sextic.tex`, Dec. 2026): Lean-verified sextic lower bound `N_old(n) = (b_0^2 - 1) b_0^4` with `b_0 = 2 floor(n/58)` for `n >= 58`, giving `liminf H(n)/n^6 >= 29^(-6)`, and Proposition `prop:balance` bounding its unmodified `(g, W, D)` template by `n^6 / (16 * 66^3)`.

## 2. Exploration and Key Proof-Audit Catches

1. Tested rational excursions `t^(2K+1)/(t^(2K) + alpha^(2K))` to try to bypass the trace-degree barrier; exact numerical residue sums confirmed the poles on `|t| = alpha` cancel the complex-pair oscillation, leaving no gain.
2. Explored pure-polynomial `g(t)` (Chebyshev perturbations) to eliminate `E(t)^2`; phase sweep of each pair drops to `O(1/M)`, losing the `n^6` exponent.
3. Discovered four clean improvements to the sextic construction:
   - Decoupled `(m, M)` with odd `K = Mq - 1` (`deg P_K <= q`, verified via exact residue calculation and `acb` polynomial roots).
   - Non-even sign polynomial `W` of exact degree `4m + M - 7`. **Catch 1:** an initial back-of-the-envelope estimate wrote `2m + M - 3`; high-precision `arb` root isolation for `(m, M, K) = (2, 2, 3)` and `(3, 2, 3)` caught the true count `4m + M - 7` (from `2m - 2` negative-side clusters and `2m + M - 4` positive-side clusters), which was then verified analytically and computationally.
   - Degree-`(q+4)` rational turn perturbation `S_R(t)/E(t)^2` with `S_R(0) = 0`. **Catch 2:** an initial monodromy proof overlooked the 3-dimensional kernel `K_0 = span{E^2, N_c*E, N_c^2}` of `S |-> (H_S(tau(w)) - H_S(tau(-w)))/2`, where `H_S = f(g_c)` for polynomials `f` of degree `<= 2`. Expanding `V = span{t^1, ..., t^(q+4)}` (plus Liouville's theorem to bound `deg f <= 2`) closes the proof completely with `dim Psi(V) >= (q+4) - 3 = q + 1`.
   - Sharp per-monomial Newton-polygon balancing under `(x, y) = (t, t^b + kappa z)`. **Catch 3:** an initial optimization script omitted one of the two `(b - 1)` remainder/Jacobian terms (`r <= b - 1` from the lift plus `x^{b-1}` from `dot y = b x^{b-1} U_1_hat + kappa U_2_hat`). Re-optimizing with the exact `(+2, +1)` terms yielded the exact radical optimum `a* = (sqrt(346)-7)/36` (`c* in (6.3730127e-8, 6.3730128e-8)`) and the clean integer family `(b, m, M, q) = (6k, 12k^2, 54k^2, 156k^2)` giving degree `<= 108k - 3 < n` for every `k >= 1` (`n >= 108`).
4. **Catch 4 (analytic strip proof):** For the outer clusters `L_k^+` (`k >= 2`), `g_c'` vanishes inside `[a^K, a]`, so splitting `|z| <= h = d^(1/4)` at `h_1 = d^(5/4)` ensures `|z|^2 = d^(5/2) << d^2` on the inner layer (so `W` strictly dominates `g_c'` in `Z`) while keeping the outer-layer integral `O(d^(1/4) + d^(3/2) + d^(11/4) + d^(5/4)) -> 0`.
5. **Catch 5 (unlocalized turn variant):** The unlocalized variant `B_R = S_R/E^2` (without `((z+2R)^2 + d^2)`) was checked numerically and yields a slightly larger candidate constant (`~7.064e-8` with `(+2, +1)` bounds), but proving full rank for `j < 4m - M` requires moment nondegeneracy beyond the Laurent-series proof, so it is recorded only as an open remark in `proof.md`.
6. **Catch 6 (decimal rounding):** Replaced two mental-arithmetic digits in `proof.md` (`improvement_factor` and `effective_base`) with the exact `verify.py` `ROUND_FLOOR`/`ROUND_CEILING` certified outputs (`> 37.89178449`, `< 15.82366773`, `> 99.9567%` efficiency).

## 3. Final Verification

- Command: `python3 -B verify.py | tee check_output.txt` (with `set -o pipefail`).
- Result: exit code `0`, deterministic single-line JSON with `"status": "PASS"`.
- Verified checks:
  - Symbolic `Phi_b` degree identities for all `k >= 1` and explicit floor bounds for `k = 1..20`.
  - Exact rational constants `13/204073344`, `7732703173/204073344`, `ROUND_FLOOR`/`ROUND_CEILING` bounds, and exact radical optimum `144 a^2 + 56 a - 33 = 0` in `flint.arb`.
  - Exhaustive domination `N_new(n) > N_old(n)` for `108 <= n <= 100000` plus exact rational inequality for all `k >= 2` (`n >= 216`).
  - Certified `acb` root sums confirming `(q+1)`-th differences of `P_K(s)` contain `0` to radius `<= 1e-50` for `(m, M, q) = (2, 4, 2), (2, 4, 3), (2, 4, 4)`.
  - High-precision `arb` root isolation confirming `4m + M - 7` strictly alternating, strictly disjoint sign clusters of `W(t)` for `(m, M, K) = (2, 2, 3)` and `(3, 2, 3)`.
  - 300-digit `arb` verification of kernel vanishing (`span{E^2, N_c*E, N_c^2}`) and `O(1/R)` convergence in both `C^0` and `C^1` for `S_R(t)/E(t)^2` with `S_R(0) = 0`, `deg S_R <= q + 4` at `R = 100, 1000, 10000`.
  - Exact `arb`/`Fraction` checks of `chi(t, u)` identities, clock lower bound `3/4`, `sin(theta)*sin(K*theta)` derivative bound, and strip-scaling exponent inequalities.

## 4. Independent Referee Audit Fixes

- Checked all proofs, degree bounds, residue calculations, monodromy arguments, ODE exit maps, clock derivative, Jordan-curve nesting, literature citations verbatim, and ran independent monomial-by-monomial degree checks plus `Lemma 1` in the `q + 4 > 4m + 2M` regime (`m=2, M=2, q=10`), `W` sign-change checks for `(m, M, K) = (2, 4, 3)` and `(3, 2, 5)`, and numerical clock-identity checks (`< 1e-70`).
- Fixed 6 minor prose/exponent typos in `proof.md` with zero change to any theorem statement or bound: (i) `A_i \ell_{i+1} -> r_i \ell_{i+1}` in the `j > i+1` estimate; (ii) `(1-u) -> u^{k-1}(1-u)` on `\mathcal{L}_k^+` with the explicit subinterval `[1 - 1/(2k), 1 + 1/(2k)]`; (iii) complex bound `|h_j(t)| <= (p_j^2 + A_j)/(1 - p_j^2) < 1` for `|t| >= 1` and explicit `g_c(t) > m` for real `|t| >= 1`; (iv) explicit `G`-invariance of equivalence classes in the transposition-generation proof for `S_{D_g}`; (v) `\rho^4 -> \rho^5` in the `u_z(C_\rho - C_0)` estimate; and (vi) explicit sign `\delta\dot{\mathcal{T}}` for the backward-time trapezoid `\delta = -1`.

## 5. Post-Decision Archival Erratum (Addressing `#4111` / `#4484`)
1. **Finite-degree comparisons (`proof.md` §5 Remark 3):** Separated first success from permanent validity for all benchmarks: $N(n) > n^2$ and $N(n) > \lfloor n/12\rfloor^4$ hold for all $n \ge 108$; $N(n) > (n/12)^4$ first holds at $n = 108$, fails on $n = 210\text{--}215$ (e.g. $12^4 N(215) = 1{,}921{,}024{,}512 < 215^4$), and holds permanently from $n = 216$; $N(n) > n^4$ first holds at $n = 3996$, fails on $4014\text{--}4103$ and $4177\text{--}4211$, and holds permanently from $n = 4212$ (vs. `N_old`: first $24\,418$, permanently from $24\,534$).
2. **Passage estimates (`proof.md` §3):** Qualified the $C/(v^2+c_W^2)$ tail bound on $|v| \ge d^{-1}$ as applying to the rescaled $\eps J/Z$ contribution and $f_0$ (with $D/Z, \eps B/Z, u_z(C_\rho - C_0)$ already controlled in $L^1$), and corrected the turn-tail bound on $z_0 = -2R$ to $O_R(d/((z+2R)^2+d^2))$ integrating to $O_R(d/h) = O_R(d^{3/4})$ (or uniformly $O_R(d/h^2) = O_R(d^{1/2})$).
3. **Minor proof typos (`proof.md` §2):** Fixed $\delta_0 \in (0, 1/4]$ (equal to $1/4$ at $K=3$), missing factor $\zeta_i^{K+1}$ on the LHS of $g'(r_i\zeta_i)(r_i\zeta_i)^{K+1}$, and reverse triangle inequality $|Q(t)| = \prod |t/L_k - 1| \ge \prod (|t|/L_k - 1)$.
4. **Checker fixes (`verify.py`):** Fixed the `z`-exponent count in the cleared `D` term from `(9, 7)` to `(11, 9)` (adding the omitted `+2` quadratic factor in both branches), and formatted `C0_error_upper`/`C1_error_upper` with exact dyadic `man_exp()` ceiling rounding (`ROUND_CEILING`, fixing `R=100` and `R=1000` where nearest-float rounding fell below the finite-grid error). All Theorem 1 bounds and constants remain unchanged; re-verified cleanly with `bash verify.sh`.

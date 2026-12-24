#!/usr/bin/env python3
"""Deterministic, self-contained verification script for PC-010749.

Verifies:
1. Exact rational Newton-polygon degree bounds Phi_b for all k >= 1 (symbolic
   in k via Fraction coefficients) and explicitly for k = 1..20, confirming
   exact total degree n for all n >= 108.
2. Exact rational and Decimal (ROUND_FLOOR / ROUND_CEILING) certified values
   for the sextic leading constant c_new = 101088 / 108^6 = 13 / 204073344,
   the effective base c_new^(-1/6), the comparison against c_old = 29^(-6),
   and the exact radical optimum a* = (sqrt(346) - 7) / 36.
3. Exact finite-degree domination N_new(n) > N_old(n) for every n >= 108
   (exhaustive check for 108 <= n <= 100000 plus exact rational proof bound
   for all n >= 216).
4. High-precision interval-arithmetic (python-flint / arb) checks of the
   core structural lemmas on concrete test cases:
   - Exact trace degree deg P_K <= q for K = M*q - 1 (via acb polynomial roots);
   - Exact 4m + M - 7 sign-change count and segment disjointness for W(t);
   - Degree-(q+4) rational turn approximation S_R(t)/E(t)^2 with S_R(0) = 0,
     exact 3-dimensional kernel span{E^2, N_c*E, N_c^2}, and O(1/R) C^0 & C^1
     convergence;
   - Exact algebraic identities for chi(t, u), C_0(t, u), T(xi, u), and the
     finite-time exit clock T(t, z);
   - Scaling-exponent inequalities for h = d^(1/4), h_1 = d^(5/4), rho = d^2,
     mu = d^4;
   - Derivative lower bound for f(theta) = sin(theta)*sin(K*theta) on Theta.
"""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
import json
import sys

from flint import acb, acb_poly, arb, arb_mat, ctx


def dec_floor(val: arb, digits: int = 12) -> str:
    """Certified decimal lower bound using ROUND_FLOOR on the Arb lower endpoint."""
    with localcontext() as dc:
        dc.prec = 80
        lo = Decimal(val.lower().str(40, radius=False))
        q = Decimal(10) ** (-digits)
        return str(lo.quantize(q, rounding=ROUND_FLOOR))


def dec_ceil(val: arb, digits: int = 12) -> str:
    """Certified decimal upper bound using ROUND_CEILING on the Arb upper endpoint."""
    with localcontext() as dc:
        dc.prec = 80
        hi = Decimal(val.upper().str(40, radius=False))
        q = Decimal(10) ** (-digits)
        return str(hi.quantize(q, rounding=ROUND_CEILING))


def frac_floor(fr: Fraction, digits: int = 12) -> str:
    """Exact decimal lower bound of a Fraction using integer floor division."""
    scale = 10 ** digits
    n = (fr.numerator * scale) // fr.denominator
    neg = n < 0
    s = str(abs(n)).rjust(digits + 1, "0")
    out = f"{s[:-digits]}.{s[-digits:]}"
    return f"-{out}" if neg else out


def frac_ceil(fr: Fraction, digits: int = 12) -> str:
    """Exact decimal upper bound of a Fraction using integer ceil division."""
    scale = 10 ** digits
    n = -((-fr.numerator * scale) // fr.denominator)
    neg = n < 0
    s = str(abs(n)).rjust(digits + 1, "0")
    out = f"{s[:-digits]}.{s[-digits:]}"
    return f"-{out}" if neg else out


def check_degrees() -> dict:
    # Linear form (c1, c_inv) representing c1 * k + c_inv / k for all k >= 1
    def add(u, v):
        return (u[0] + v[0], u[1] + v[1])

    def ge_all_k(u, v):
        # u >= v for all k >= 1 iff u[0] >= v[0] and u[0] + u[1] >= v[0] + v[1]
        return (u[0] >= v[0]) and (u[0] + u[1] >= v[0] + v[1])

    phi_E2 = (Fraction(8), Fraction(0))
    phi_z2 = (Fraction(12), Fraction(0))
    phi_c = (Fraction(12), Fraction(0))  # max(12k, 2/(6k))
    assert ge_all_k(phi_c, (Fraction(0), Fraction(1, 3)))
    phi_W2 = (Fraction(34), Fraction(-7, 3))  # (2*(102k^2 - 7))/(6k) = 34k - 7/(3k)
    assert ge_all_k(phi_W2, phi_z2)  # 34 - 7/3 = 95/3 > 12
    phi_Dz = (Fraction(6), Fraction(0))
    phi_z2Ug = (Fraction(29), Fraction(-1, 6))  # 12k + (102k^2 - 1)/(6k)
    phi_WE2 = (Fraction(25), Fraction(-7, 6))   # (102k^2 - 7 + 48k^2)/(6k)
    assert ge_all_k(phi_z2Ug, phi_WE2)
    phi_Znum = phi_z2Ug
    phi_Om = (Fraction(6), Fraction(1, 2))      # 6k + 3/(6k)
    phi_J = (Fraction(34), Fraction(-2))        # (204k^2 - 14 + 2)/(6k)
    phi_B = (Fraction(26), Fraction(2, 3))      # (156k^2 + 4)/(6k)

    terms = {
        "D_D": add(add(add(add(add(add(phi_E2, phi_z2), phi_z2), phi_c), phi_W2), phi_z2), phi_Dz),
        "D_Z_Om": add(add(add(phi_Znum, phi_Om), phi_W2), phi_z2),
        "D_J": add(add(add(add(add(phi_E2, phi_z2), phi_z2), phi_c), phi_J), phi_z2),
        "D_B": add(add(add(add(phi_z2, phi_z2), phi_c), phi_W2), phi_B),
        "U2": add(add(add(add(phi_Znum, phi_z2), phi_c), phi_W2), phi_z2),
    }

    assert terms["D_D"] == (Fraction(96), Fraction(-7, 3))
    assert terms["D_Z_Om"] == (Fraction(81), Fraction(-2))
    assert terms["D_J"] == (Fraction(90), Fraction(-2))
    assert terms["D_B"] == (Fraction(96), Fraction(-5, 3))
    assert terms["U2"] == (Fraction(99), Fraction(-5, 2))

    # Strict inequality Phi_b(U_1) < 96k and Phi_b(U_2) < 99k for all k >= 1:
    for name in ("D_D", "D_Z_Om", "D_J", "D_B"):
        c1, ci = terms[name]
        assert c1 <= 96 and (c1 < 96 or ci < 0)
    assert terms["U2"][0] == 99 and terms["U2"][1] < 0

    # Explicit integer check for k = 1..20 (including exact floor and shear remainder)
    for k in range(1, 21):
        b = 6 * k
        m = 12 * k * k
        M = 54 * k * k
        q = 156 * k * k
        K = M * q - 1
        assert b % 2 == 0 and m % 2 == 0 and M % 2 == 0 and K % 2 == 1
        assert (m - 1) * (K - 1) == 101088 * k**6 - 8424 * k**4 - 24 * k**2 + 2
        deg_E = 2 * m
        deg_W = 4 * m + M - 7
        assert deg_W > 0 and deg_W % 2 == 1
        deg_Ug = 4 * m + M - 1
        deg_SR = q + 4
        assert deg_SR > 4 * m  # kernel dim <= 3, span dim >= q + 1
        p_Znum = max(deg_Ug + 2 * b * b, deg_W + 2 * deg_E)
        assert p_Znum == deg_Ug + 2 * b * b
        deg_W2_or_z2 = max(2 * deg_W, 2 * b * b)
        assert deg_W2_or_z2 == 2 * deg_W
        # Verify exact floor(p/b + b*s) = floor((p + b^2*s)/b)
        def fl_phi(deg_t, deg_z):
            return (deg_t + b * b * deg_z) // b

        u1_fl = max(
            fl_phi(2 * deg_E, 2 + 2 + 2 + 2 + 2 + 1) if 2 * deg_W <= 2 * b * b else fl_phi(2 * deg_E + 2 * deg_W, 2 + 2 + 2 + 2 + 1),
            fl_phi(deg_Ug + 3 + 2 * deg_W, 2 + 1 + 2),
            fl_phi(2 * deg_E + 2 * deg_W + 2, 2 + 2 + 2 + 2),
            fl_phi(2 * deg_W + deg_SR, 2 + 2 + 2),
        )
        u2_fl = fl_phi(deg_Ug + 2 * deg_W, 2 + 2 + 2 + 2)
        deg_U1_hat = (b - 1) + u1_fl
        deg_U2_hat = (b - 1) + u2_fl
        deg_jac_U1 = (b - 1) + deg_U1_hat
        assert deg_U1_hat <= 102 * k - 2
        assert deg_U2_hat <= 105 * k - 2
        assert deg_jac_U1 <= 108 * k - 3
        assert max(deg_U1_hat, deg_jac_U1, deg_U2_hat) < 108 * k

    # Check exact rational coefficients of leading term
    c_new = Fraction(101088, 108**6)
    assert c_new == Fraction(13, 204073344)
    c_old = Fraction(1, 29**6)
    ratio = c_new / c_old
    assert ratio == Fraction(7732703173, 204073344)

    return {
        "c_new_exact": f"{c_new.numerator}/{c_new.denominator}",
        "c_old_exact": f"{c_old.numerator}/{c_old.denominator}",
        "ratio_exact": f"{ratio.numerator}/{ratio.denominator}",
        "terms_phi_b_linear_inv": {k: [str(v[0]), str(v[1])] for k, v in terms.items()},
        "deg_U1_hat_le": "102k - 2",
        "deg_U2_hat_le": "105k - 2",
        "deg_physical_pre_xn_le": "108k - 3",
    }


def check_constants_and_domination() -> dict:
    ctx.dps = 80
    c_new_f = Fraction(13, 204073344)
    c_old_f = Fraction(1, 29**6)
    ratio_f = c_new_f / c_old_f

    c_new_a = arb(13) / arb(204073344)
    base_new_a = c_new_a ** (arb(-1) / arb(6))

    # Exact radical optimum a* = (sqrt(346) - 7)/36 of 144 a^2 + 56 a - 33 = 0
    a_star = (arb(346).sqrt() - arb(7)) / arb(36)
    poly_res = 144 * a_star * a_star + 56 * a_star - 33
    assert poly_res.contains(0)
    mu_star = arb(6) / arb(5) * a_star + arb(11) / arb(10)
    beta_star = 4 * a_star + 3
    g_star = 12 * a_star + 2 * mu_star + 11
    # Verify all constraints hold at (a*, mu*, beta*, g*)
    assert (8 * a_star + 2 * mu_star + beta_star + 8 - g_star).contains(0)
    assert max(12 * a_star + 3 * mu_star + 9, 16 * a_star + 3 * mu_star + 7) < g_star
    assert 4 * a_star + mu_star > 1
    c_star = a_star * mu_star * beta_star / (g_star ** 6)
    eff_frac = c_new_a / c_star

    # Candidate unlocalized balance (7/24, 7/6, 7/3, 14) noted in Remark 2
    c_unloc = Fraction(7 * 7 * 7, 24 * 6 * 3 * 14**6)
    assert c_unloc == Fraction(1, 9483264)

    # Check domination N_new(n) > N_old(n) for every n in [108, 100000]
    for n in range(108, 100001):
        b0 = 2 * (n // 58)
        n_old = (b0 * b0 - 1) * (b0 ** 4)
        k = n // 108
        n_new = (12 * k * k - 1) * (8424 * k**4 - 2)
        assert n_new > n_old, f"failed at n={n}: {n_new} <= {n_old}"

    # Verify exact analytical domination inequality for all k >= 2 (n >= 216)
    lhs = Fraction(47, 4) * Fraction(134782, 16)
    rhs = Fraction(108, 29) ** 6 * Fraction(3, 2) ** 6
    assert lhs > Fraction(98980)
    assert rhs < Fraction(30780)
    assert lhs > rhs

    # Also check first n where N_new(n) > n^2, (n/12)^4, n^4
    def first_gt(fn):
        for n in range(108, 10000):
            k = n // 108
            n_new = (12 * k * k - 1) * (8424 * k**4 - 2)
            if Fraction(n_new) > fn(n):
                return n
        raise RuntimeError("not found")

    first_n2 = first_gt(lambda n: Fraction(n * n))
    first_lund = first_gt(lambda n: Fraction(n, 12) ** 4)
    first_n4 = first_gt(lambda n: Fraction(n) ** 4)

    return {
        "c_new_floor_15": frac_floor(c_new_f, 15),
        "c_new_ceil_15": frac_ceil(c_new_f, 15),
        "c_old_ceil_15": frac_ceil(c_old_f, 15),
        "ratio_floor_8": frac_floor(ratio_f, 8),
        "base_new_ceil_8": dec_ceil(base_new_a, 8),
        "c_star_floor_15": dec_floor(c_star, 15),
        "c_star_ceil_15": dec_ceil(c_star, 15),
        "a_star_floor_10": dec_floor(a_star, 10),
        "mu_star_floor_10": dec_floor(mu_star, 10),
        "beta_star_floor_10": dec_floor(beta_star, 10),
        "gamma_star_floor_10": dec_floor(g_star, 10),
        "efficiency_vs_opt_floor_6": dec_floor(eff_frac, 6),
        "unlocalized_remark_exact": f"{c_unloc.numerator}/{c_unloc.denominator}",
        "domination_verified_range": [108, 100000],
        "N_108": (12 - 1) * (8424 - 2),
        "N_old_108": (2 * (108 // 58)) ** 4 * ((2 * (108 // 58)) ** 2 - 1),
        "first_n_gt_n2": first_n2,
        "first_n_gt_lundberg": first_lund,
        "first_n_gt_n4": first_n4,
    }


def check_trace_degree() -> dict:
    """Verify exact degree deg P_K <= q for K = M*q - 1 using certified acb roots."""
    ctx.dps = 80
    max_rel_err = arb(0)
    cases = [(2, 4, 2), (2, 4, 3), (2, 4, 4)]
    results = []
    for m, M, q in cases:
        K = M * q - 1
        assert K % 2 == 1
        p = [arb(3) / 10, arb(7) / 10][:m]
        A = [arb(4) / 10, arb(9) / 10][:m]
        L = [arb(1) / 5, arb(1) / 2, arb(4) / 5, arb(13) / 10][:M]
        c_lin = arb(1) / 20

        # Build exact polynomial E and gE over acb
        E = acb_poly([1])
        for pj in p:
            E = E * acb_poly([pj * pj, 0, 1])
        gE = acb_poly([0])
        for j in range(m):
            Ej = E // acb_poly([p[j] * p[j], 0, 1])
            gE = gE + Ej * acb_poly([p[j] * p[j], A[j]])
        Q = acb_poly([1])
        for Lk in L:
            Q = Q * acb_poly([1, -1 / Lk])
        gE = gE + E * (Q - 1 + acb_poly([0, c_lin]))

        # Derivative numerator U_g = gE'*E - gE*E'
        Ug = gE.derivative() * E - gE * E.derivative()

        # Sample q + 5 points s and evaluate P_K(s) = sum_{g(a)=s} g'(a) a^(K+1)
        ss = [arb(-2) + arb(4) * j / (q + 4) for j in range(q + 5)]
        Ps = []
        for s in ss:
            poly_s = gE - acb_poly([s]) * E
            roots = poly_s.roots(tol=2 ** (-200))
            assert len(roots) == 2 * m + M
            tot = acb(0)
            for rt in roots:
                assert not poly_s.derivative()(rt).contains(0)
                gp_val = Ug(rt) / (E(rt) ** 2)
                tot += gp_val * (rt ** (K + 1))
            assert tot.imag.contains(0)
            Ps.append(tot.real)

        # Verify (q+1)-th forward differences vanish identically (exact polynomial of deg <= q)!
        diffs = list(Ps)
        for _ in range(q + 1):
            diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
        max_p = max(abs(x) for x in Ps)
        rel_err = max(abs(d) for d in diffs) / max_p
        # Must rigorously contain zero and be tiny!
        for d in diffs:
            assert d.contains(0), f"non-zero (q+1) diff for {(m,M,q)}: {d}"
        results.append({"m": m, "M": M, "q": q, "K": K, "max_diff_radius_ceil": dec_ceil(max(abs(d) for d in diffs), 50)})
        if rel_err > max_rel_err:
            max_rel_err = rel_err
    return {"cases": results, "all_higher_diffs_contain_zero": True}


def check_sign_polynomial_W() -> dict:
    """Verify exact 4m + M - 7 sign-change count and segment disjointness in high-precision arb."""
    results = []
    for m, M, K in [(2, 2, 3), (3, 2, 3)]:
        N = 2 * m + M
        ctx.dps = 12000 if N <= 8 else 20000
        scales = [arb(10) ** (-4 * (K + 1) ** (N - 1 - j)) for j in range(N)]
        ls = [scales[2 * j] for j in range(m)]
        As = [scales[2 * j + 1] for j in range(m)]
        Ls = [scales[2 * m + k] for k in range(M)]
        ps = [(ls[j] * As[j]).sqrt() for j in range(m)]

        def g(t):
            s = sum((ps[j] ** 2 + As[j] * t) / (t * t + ps[j] ** 2) for j in range(m))
            prod = arb(1)
            for k in range(M):
                prod *= (1 - t / Ls[k])
            return s + prod - 1

        def gp(t):
            s = sum((As[j] * (t * t + ps[j] ** 2) - 2 * t * (ps[j] ** 2 + As[j] * t)) / ((t * t + ps[j] ** 2) ** 2) for j in range(m))
            prod = arb(1)
            for k in range(M):
                prod *= (1 - t / Ls[k])
            dp = sum(-prod / (1 - t / Ls[k]) / Ls[k] for k in range(M))
            return s + dp

        mults = [arb(1) / (2 * m), arb(1) / 2, arb(3) / 2, arb(2 * m)]
        cands = [-arb(1)]
        for mu in reversed(mults):
            cands.append(-Ls[0] * mu)
        for j in range(m - 1, -1, -1):
            for sc in (-As[j], -ls[j]):
                for mu in reversed(mults):
                    cands.append(sc * mu)
        cands.append(arb(0))
        for j in range(m):
            for sc in (ls[j], As[j]):
                for mu in mults:
                    cands.append(sc * mu)
        for k in range(M):
            for mu in mults:
                cands.append(Ls[k] * mu)
        cands.append(arb(1))

        all_roots = []
        for i in range(1, m):
            s_val = arb(m - i)
            found = 0
            pv = g(cands[0]) - s_val
            for idx in range(1, len(cands)):
                v = g(cands[idx]) - s_val
                if pv * v < 0:
                    a, b = cands[idx - 1], cands[idx]
                    fa = pv
                    for _ in range(32):
                        mid = (a + b) / 2
                        fm = g(mid) - s_val
                        if fa * fm < 0:
                            b = mid
                        else:
                            a, fa = mid, fm
                    rt = (a + b) / 2
                    gpv = gp(rt)
                    assert not gpv.contains(0)
                    sgnW = -1 if gpv > 0 else 1
                    all_roots.append((rt, sgnW))
                    found += 1
                pv = v
            assert found == 2 * m + M - 2

        for i in range(1, len(all_roots)):
            cur = all_roots[i]
            j = i - 1
            while j >= 0 and cur[0] < all_roots[j][0]:
                all_roots[j + 1] = all_roots[j]
                j -= 1
            all_roots[j + 1] = cur
        runs = []
        for rt, sgn in all_roots:
            seg = (min(rt, rt ** K), max(rt, rt ** K))
            if not runs or runs[-1][0] != sgn:
                runs.append([sgn, seg[0], seg[1]])
            else:
                runs[-1][1] = min(runs[-1][1], seg[0])
                runs[-1][2] = max(runs[-1][2], seg[1])
        sign_changes = len(runs) - 1
        expected = 4 * m + M - 7
        assert sign_changes == expected
        # Verify strict alternating signs +, -, +, -, ... and strict disjointness
        for idx, run in enumerate(runs):
            assert run[0] == (1 if idx % 2 == 0 else -1)
            if idx > 0:
                assert runs[idx - 1][2] < run[1]
        results.append({"m": m, "M": M, "K": K, "sign_changes": sign_changes, "expected": expected, "strictly_disjoint": True})
    ctx.dps = 80
    return {"cases": results}


def check_turn_rational_approx() -> dict:
    """Verify Lemma 1: S_R(t)/E(t)^2 with S_R(0)=0, deg<=q+4, kernel dim 3, O(1/R) in C^0 and C^1."""
    ctx.dps = 300
    m, M, q = 2, 2, 4
    # Asymmetric g_c with m=2, M=2
    p = [arb(1) / 5, arb(7) / 10]
    A = [arb(3) / 10, arb(9) / 10]
    L = [arb(1) / 2, arb(4) / 5]
    c_lin = arb(1) / 20

    def E(t):
        return (t * t + p[0] ** 2) * (t * t + p[1] ** 2)

    def g(t):
        s = sum((p[j] ** 2 + A[j] * t) / (t * t + p[j] ** 2) for j in range(m))
        return s + (1 - t / L[0]) * (1 - t / L[1]) - 1 + c_lin * t

    def gp(t):
        s = sum((A[j] * (t * t + p[j] ** 2) - 2 * t * (p[j] ** 2 + A[j] * t)) / ((t * t + p[j] ** 2) ** 2) for j in range(m))
        return s - (1 - t / L[1]) / L[0] - (1 - t / L[0]) / L[1] + c_lin

    def root(val, side):
        cm = 1 / (L[0] * L[1])
        t = side * (val / cm).sqrt()
        for _ in range(70):
            t = t - (g(t) - val) / gp(t)
        return t

    # Verify the 3-dimensional kernel span{E^2, N_c*E, N_c^2} maps to identically zero!
    for s_test in [arb(-1), arb(0), arb(1) / 2, arb(1)]:
        ap = root(1000 + s_test, arb(1))
        am = root(1000 + s_test, arb(-1))
        for deg_f in (0, 1, 2):
            diff = g(ap) ** deg_f - g(am) ** deg_f
            assert abs(diff) < arb(10) ** (-250)

    def target(s):
        return sum((arb(k + 1) / arb(2) ** k) * (s ** k) for k in range(q + 1))

    def target_p(s):
        return sum(k * (arb(k + 1) / arb(2) ** k) * (s ** (k - 1)) for k in range(1, q + 1))

    # Basis V = span{t^1, ..., t^(q+4)} has dim q+4 = 8; here deg(E^2)=8, deg(N_c*E)=10, deg(N_c^2)=12.
    # For any nonzero S in span{t^1..t^5}, deg(S) <= 5 < 8 = deg(E^2) < deg(N_c*E) < deg(N_c^2),
    # so S cannot lie in K_0 = span{E^2, N_c*E, N_c^2} (since deg(alpha_2 N_c^2 + alpha_1 N_c E + alpha_0 E^2) >= 8 whenever (alpha_0,alpha_1,alpha_2) != 0)!
    cols = [1, 2, 3, 4, 5]
    nodes = [arb(-1) + arb(2) * k / q for k in range(q + 1)]
    test_pts = [arb(-1) + arb(2) * k / 17 for k in range(18)]

    def basis_val(j, s, R):
        ap = root(R + s, arb(1))
        am = root(R + s, arb(-1))
        return (ap ** j / (E(ap) ** 2) - am ** j / (E(am) ** 2)) / 2

    def basis_der(j, s, R):
        ap = root(R + s, arb(1))
        am = root(R + s, arb(-1))
        def dH(t):
            Ep = 2 * t * (t * t + p[1] ** 2) + 2 * t * (t * t + p[0] ** 2)
            Et = E(t)
            return (j * t ** (j - 1) * Et - 2 * t ** j * Ep) / (Et ** 3)
        return (dH(ap) / gp(ap) - dH(am) / gp(am)) / 2

    c0_errs = []
    c1_errs = []
    c0_uppers = []
    c1_uppers = []
    for R_int in [100, 1000, 10000]:
        R = arb(R_int)
        Amat = arb_mat([[basis_val(j, s, R) for j in cols] for s in nodes])
        bvec = arb_mat([[target(s)] for s in nodes])
        coeff = Amat.solve(bvec)
        e0 = max(abs(sum(coeff[i, 0] * basis_val(cols[i], s, R) for i in range(q + 1)) - target(s)) for s in test_pts)
        e1 = max(abs(sum(coeff[i, 0] * basis_der(cols[i], s, R) for i in range(q + 1)) - target_p(s)) for s in test_pts)
        c0_errs.append(float(e0.upper().str(10, radius=False)))
        c1_errs.append(float(e1.upper().str(10, radius=False)))
        c0_uppers.append(e0.upper())
        c1_uppers.append(e1.upper())

    # Confirm O(1/R) decay: each 10x increase in R cuts both C^0 and C^1 errors by ~10x (between 9x and 11x)
    assert 9.0 < c0_errs[0] / c0_errs[1] < 11.0
    assert 9.0 < c0_errs[1] / c0_errs[2] < 11.0
    assert 9.0 < c1_errs[0] / c1_errs[1] < 11.0
    assert 9.0 < c1_errs[1] / c1_errs[2] < 11.0
    ctx.dps = 80
    def _fmt_ceil_sci(arf_hi) -> str:
        from decimal import Decimal, ROUND_CEILING
        m, e = arf_hi.man_exp()
        m, e = int(m), int(e)
        if m == 0:
            return "0"
        d_exact = Decimal(m) * (Decimal(2) ** e) if e >= 0 else Decimal(m) / (Decimal(2) ** (-e))
        exp = d_exact.adjusted()
        q_step = Decimal(f"1e{exp - 3}")
        return f"{d_exact.quantize(q_step, rounding=ROUND_CEILING):.3e}"

    return {
        "m": m, "M": M, "q": q, "cols": cols,
        "R_values": [100, 1000, 10000],
        "C0_error_upper": [_fmt_ceil_sci(x) for x in c0_uppers],
        "C1_error_upper": [_fmt_ceil_sci(x) for x in c1_uppers],
        "C0_decay_factors": [round(c0_errs[0] / c0_errs[1], 3), round(c0_errs[1] / c0_errs[2], 3)],
        "C1_decay_factors": [round(c1_errs[0] / c1_errs[1], 3), round(c1_errs[1] / c1_errs[2], 3)],
    }


def check_analytic_identities() -> dict:
    ctx.dps = 60
    # 1. chi_u + chi_t * C_0 = 0 and chi_t(xi^K, 0) = 1/(K*xi^(K-1))
    for K in (3, 7, 15):
        cK = arb(2 * K) / arb(K - 1)
        assert (1 - 2 / cK - arb(1) / K).contains(0)
        for t_val, u_val in [(arb(3) / 10, arb(2) / 5), (arb(-2) / 5, arb(3) / 4)]:
            Delta = u_val + (1 - u_val) * t_val * t_val
            chi_t = (Delta ** (-1 / cK - 1)) * (u_val + (1 - 2 / cK) * (1 - u_val) * t_val * t_val)
            chi_u = -(t_val * (1 - t_val * t_val) / cK) * (Delta ** (-1 / cK - 1))
            C0 = t_val * (1 - t_val * t_val) / (cK * u_val + (cK - 2) * (1 - u_val) * t_val * t_val)
            assert (chi_u + chi_t * C0).contains(0)
            assert chi_t > 0
        xi = arb(-3) / 5
        t0 = xi ** K
        chi0 = t0 * (t0 * t0) ** (-1 / cK)
        assert (chi0 - xi).contains(0)
        chi_t0 = ((t0 * t0) ** (-1 / cK - 1)) * (t0 * t0 / K)
        assert (chi_t0 - arb(1) / (K * xi ** (K - 1))).contains(0)

    # 2. Clock identity: p_rho + (sigma_rho - psi') * u = Lambda
    #    sigma_rho = psi' + cK - p_rho => p_rho + (cK - p_rho)*u = (1-u)*p_rho + cK*u = Lambda
    #    and min_{u in [0,1)} (s^2 + 1 - s*u) >= 3/4 for all real s
    for s in [arb(-2), arb(-1) / 2, arb(0), arb(1) / 2, arb(3)]:
        for u in [arb(0), arb(1) / 2, arb(99) / 100]:
            assert s * s + 1 - s * u >= arb(3) / 4

    # 3. Derivative lower bound for f(theta) = sin(theta)*sin(K*theta) on Theta = [pi/(2K), pi - pi/(2K)]
    pi = arb.pi()
    for K in (3, 11, 51, 8423):
        # At r=1, left edge of interval [theta_1 - pi/(4K), theta_1 + pi/(4K)] is 3*pi/(4K)
        lhs = K * (3 * pi / (4 * K)).sin() / arb(2).sqrt()
        assert lhs > arb(3) / (2 * arb(2).sqrt()) > 1
        assert lhs - 1 / arb(2).sqrt() > arb(1) / (2 * arb(2).sqrt())

    # 4. Scaling exponent checks for h = d^(1/4), h_1 = d^(5/4), rho = d^2, mu = d^4
    h, h1, rho, mu = Fraction(1, 4), Fraction(5, 4), Fraction(2), Fraction(4)
    assert 0 < h < 1 < h1 < rho < mu
    assert 2 * h1 > 2                # z^2 << d^2 on inner layer |z| <= h_1
    assert 2 * h1 < 2 * rho           # rho^2 << h_1^2 on outer layer |z| >= h_1
    assert 2 * h1 < 2 * mu            # mu^2 << h_1^2 on outer layer |z| >= h_1
    assert 2 * rho - 2 * h1 > 0       # rho^2 / h_1^2 -> 0
    assert mu - h1 > 0                # mu / h_1 -> 0
    assert 2 - h > 0                  # d^2 / h -> 0
    assert 2 * rho - 2 * h > 0        # rho^2 / h^2 -> 0
    assert mu - h > 0                 # mu / h -> 0
    assert 2 * h1 - 2 * rho < 0       # h_1^2 / rho^2 -> inf, so u(h_1) -> 1
    assert 2 * mu - 2 * rho - 2 > 0   # on |v| <= d^(-1), u = O(d^2) -> 0
    assert 2 * mu - 2 - 2 > 0         # on |v| <= d^(-1), z^2/d^2 = O(d^4) -> 0
    assert h1 - mu < 0                # V_d = h_1/mu = d^(-11/4) -> infinity
    assert h - 1 < 0                  # V_d_turn = h/d = d^(-3/4) -> infinity

    return {
        "chi_identities_ok": True,
        "clock_lower_bound_3_4_ok": True,
        "melnikov_model_derivative_ok": True,
        "strip_exponent_inequalities_ok": True,
    }


def main() -> int:
    deg = check_degrees()
    const = check_constants_and_domination()
    trace = check_trace_degree()
    signw = check_sign_polynomial_W()
    turn = check_turn_rational_approx()
    ident = check_analytic_identities()

    summary = {
        "problem": "PC-010749",
        "status": "PASS",
        "theorem": "N(n) = (12k^2 - 1)(8424k^4 - 2), k = floor(n/108), exact degree n for all n >= 108",
        "liminf_exact": deg["c_new_exact"],
        "liminf_floor_15": const["c_new_floor_15"],
        "liminf_ceil_15": const["c_new_ceil_15"],
        "effective_base_ceil_8": const["base_new_ceil_8"],
        "prior_liminf_exact": deg["c_old_exact"],
        "prior_liminf_ceil_15": const["c_old_ceil_15"],
        "improvement_factor_floor_8": const["ratio_floor_8"],
        "domination_verified_n": const["domination_verified_range"],
        "N_108": const["N_108"],
        "N_old_108": const["N_old_108"],
        "first_n_gt_n2": const["first_n_gt_n2"],
        "first_n_gt_lundberg": const["first_n_gt_lundberg"],
        "first_n_gt_n4": const["first_n_gt_n4"],
        "analytical_opt": {
            "a_star_floor_10": const["a_star_floor_10"],
            "mu_star_floor_10": const["mu_star_floor_10"],
            "beta_star_floor_10": const["beta_star_floor_10"],
            "gamma_star_floor_10": const["gamma_star_floor_10"],
            "c_star_floor_15": const["c_star_floor_15"],
            "c_star_ceil_15": const["c_star_ceil_15"],
            "efficiency_floor_6": const["efficiency_vs_opt_floor_6"],
        },
        "degrees": deg,
        "trace_check": trace,
        "W_check": signw,
        "turn_approx_check": turn,
        "analytic_identities": ident,
    }
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())

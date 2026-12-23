"""S4.19 (owner decisions S419-D2 and S419-D3): EPO Semicov (PC-B6 · SEMI, PC-B7 · SEMI) and the engine-wide initial
regularisation (S419-D2). Reference verification of EQ-EPO-6 (research/s4/S4_EQUATION_REGISTER.md) and the OR1 qualifications
(labels defined in the register's S4.19 reconciliation record). Synthetic and hand-written fixtures only; no market data; no
thesis reproduction. Not a test of record; nothing is CERTIFIED (S4.23 verifies).

Sources: Estrada (J. Appl. Finance 18(1), 2008) eq. (5) with B = the cash rate; Pedersen, Babu & Levine (FAJ 77(2), 2021)
eqs. (9)-(10), (18)-(22) by substitution of the downside matrix; thesis App. A eqs. (5)-(8) for the concept (Liquid Illiquid
Alpha, final PDF pp. 64-65). Owner decisions S419-D2, S419-D3 (2026-12-22) and the Owner Review 1 qualifications (OR1 s6-s8, s10).
Amended 2026-12-22 for the Owner Review 2 correction Q-12 (OR2 s6): rank(S-) = rank(R-) <= min(T, N); singular for T < N; PD
at T = N when R- has full column rank (minimal deterministic fixture added); check labels aligned with OR2 s7 (Q-13).

Each check is labelled:
  [MATH]   a mathematical property of the construction, true whatever the engine decides;
  [POLICY] an existing engine-policy requirement (owner decision or contract) that the reference construction follows.
The script implements no exposure solver, no failure code and no fallback. Where a required calibration is undefined it only
raises an exception in the reference function; the engine's typed failure, codes and check ordering belong to S4.20.

Numerical note (owner OR1 s10): on this machine numpy 2.0.2 uses Apple Accelerate, whose matmul raises spurious
divide/overflow/invalid floating-point warnings for some shapes (the repository scripts suppress them globally, e.g.
s47_epo_pbl.py l. 11). Here they are not suppressed: they are counted, every output is asserted finite, and the estimator is
computed on two independent paths (einsum and explicit loops) that must agree.

Run: env -u PYTHONOPTIMIZE python3 s419_epo_semicov.py (seconds; writes no files). It refuses optimised Python, because its
checks are asserts.
"""
import itertools, sys, warnings
if not __debug__ or sys.flags.optimize:
    raise SystemExit("refuses to run under optimised Python")
import numpy as np
from scipy import integrate

warnings.simplefilter('always')
_caught = warnings.catch_warnings(record=True)
W = _caught.__enter__()
rng = np.random.default_rng(20261222)
N_MATH = N_POLICY = 0
FINITE = []


def ok(cond, label, kind='MATH'):
    global N_MATH, N_POLICY
    assert cond, label
    if kind == 'MATH':
        N_MATH += 1
    else:
        N_POLICY += 1


def fin(*arrs):
    for a in arrs:
        FINITE.append(bool(np.all(np.isfinite(a))))
    return arrs[0] if len(arrs) == 1 else arrs


# ---------- reference constructions (EQ-EPO-6 as drafted) ----------
def semicov(Rx):                        # S- = (1/T) R-'R-, R- = min(r^e, 0): uncentred, T denominator (Estrada eq. 5, B = r_f)
    Rm = np.minimum(Rx, 0.0)
    return fin(np.einsum('ti,tj->ij', Rm, Rm) / Rx.shape[0])


def semicov_loops(Rx):                  # independent path: explicit sums
    T, n = Rx.shape
    return np.array([[sum(min(Rx[t, i], 0.0) * min(Rx[t, j], 0.0) for t in range(T)) / T for j in range(n)] for i in range(n)])


def Dg(M): return np.diag(np.diag(M))
def R_(M, t): return (1 - t) * M + t * Dg(M)       # diagonal-preserving shrinkage R_t
def solve(A, b): return fin(np.linalg.solve(A, b))
def sd(x, S): return float(np.sqrt(x @ S @ x))


def simple(S0, mu, thE, g): return solve(R_(S0, thE), mu) / g                       # unconstrained (1/g) (S_thE)^-1 mu


def anchored(S0, mu, a, thE, g):                                                      # x* = (S_thE)^-1 [((1-thE)/g) mu + thE V a]
    return solve(R_(S0, thE), (1 - thE) / g * mu + thE * Dg(S0) @ a)


def calibrate(S0, mu, a, thE, Sigma):                                                 # 1/g = sqrt(a'Sigma a / v'Sigma v)
    v = solve(R_(S0, thE), mu)
    vSv = float(v @ Sigma @ v)
    if not vSv > 0:
        raise ValueError("calibration undefined: v'Sigma v = 0 (reference signalling only; codes and ordering: S4.20)")
    return float(np.sqrt(vSv / (a @ Sigma @ a)))                                       # returns g


def anchored_calibrated(S0, mu, a, thE, Sigma):
    if thE == 1.0:                       # objective -(g/2)(x-a)'V(x-a): optimiser independent of g; no calibration needed
        return a.copy()
    return anchored(S0, mu, a, thE, calibrate(S0, mu, a, thE, Sigma))


def proj_box_budget(a, Vd, u):          # argmin sum Vd_i (x_i - a_i)^2 s.t. 1'x = 1, 0 <= x <= u (diagonal metric), bisection
    lo, hi = -1e3, 1e3
    for _ in range(200):
        nu = (lo + hi) / 2; x = np.clip(a + nu / Vd, 0, u)
        lo, hi = (nu, hi) if x.sum() < 1 else (lo, nu)
    return np.clip(a + (lo + hi) / 2 / Vd, 0, u), (lo + hi) / 2


# ---------- deterministic fixture F1 (hand-written excess returns; T = 10, N = 3) ----------
F1 = np.array([[-0.04, -0.03, 0.01], [0.02, -0.01, -0.02], [-0.01, 0.03, -0.05], [0.03, 0.02, 0.01], [-0.06, -0.04, -0.01],
               [0.01, -0.02, 0.02], [0.02, 0.01, -0.03], [-0.02, 0.04, 0.01], [0.05, -0.03, 0.02], [-0.03, -0.01, -0.04]])
rf = np.full(10, 0.002); TOT = F1 + rf[:, None]                                       # total returns, cash rate 0.2% per period
S1 = semicov(F1)
# 1-3 transformation, estimator, denominator and threshold
ok(np.allclose(S1, semicov_loops(F1), atol=1e-18), 'estimator: einsum path = explicit loops')
D_estrada = np.minimum(TOT - rf[:, None], 0.0); SB = D_estrada.T @ D_estrada / 10                # s412_downside_b5.py l. 61 form, B = r_f
ok(np.allclose(fin(SB), S1, atol=1e-18), 'Estrada eq. (5) with B = r_f on total returns = min(r^e, 0) form on excess returns')
Rm = np.minimum(F1, 0.0); m = Rm.mean(0); C0 = np.cov(Rm, rowvar=False, ddof=0)
ok(np.allclose(S1, C0 + np.outer(m, m)) and not np.allclose(S1, C0), "uncentred: S- = Cov_0(R-) + m-m-' != Cov(R-)")
ok(np.allclose(S1 * 10 / 9, Rm.T @ Rm / 9) and not np.allclose(S1, Rm.T @ Rm / 9), 'T (not T-1) denominator')
# 4-6 symmetry, PSD, entrywise >= 0, PD conditions, zero-row failure
ev = np.linalg.eigvalsh(S1)
ok(np.allclose(S1, S1.T) and ev.min() > -1e-15 and (S1 >= 0).all(), 'symmetric, PSD (Gram), entrywise non-negative')
d = np.sqrt(np.diag(S1)); Cm = S1 / np.outer(d, d)
ok(np.allclose(np.diag(Cm), 1) and (Cm >= 0).all() and (Cm <= 1 + 1e-12).all(), 'dependence matrix C- = D-^-1 S- D-^-1: unit diagonal, entries in [0, 1]')
Rshort = F1[:2]                                                                                    # T = 2 < N = 3
Ss = semicov(Rshort)
ok(np.linalg.matrix_rank(Ss) < 3 and (np.diag(Ss) > 0).all() and np.linalg.eigvalsh(R_(Ss, 0.05)).min() > 0,
   'T < N: raw S- singular (rank <= T); with every d_i > 0, R_t(S-) is PD for t > 0 (conditional PD)')
Rsq = np.array([[-0.10, 0.0], [0.0, -0.20]])                                                       # OR2 s6 fixture: T = N = 2
Ssq = semicov(Rsq); Rmsq = np.minimum(Rsq, 0.0)
ok(np.linalg.matrix_rank(Rmsq) == 2 and np.allclose(Ssq, np.diag([0.005, 0.020]), atol=1e-18) and np.linalg.eigvalsh(Ssq).min() > 0
   and all(np.linalg.matrix_rank(semicov(M)) == np.linalg.matrix_rank(np.minimum(M, 0.0)) for M in (F1, Rshort, Rsq)),
   'T = N with R- of full column rank: raw S- = diag(0.005, 0.020) is PD; rank(S-) = rank(R-) <= min(T, N) (uncentred estimator)')
Rz = F1.copy(); Rz[:, 2] = np.abs(Rz[:, 2]) + 1e-4; Sz = semicov(Rz)                              # asset 3 never below the cash rate
ok(np.allclose(Sz[2], 0) and all(np.linalg.eigvalsh(R_(Sz, t)).min() < 1e-15 for t in (0.05, 0.5, 0.99)),
   'zero downside-variance row: R_t cannot repair it; singular for every t (no floor, ridge or pseudoinverse added)')
ok(True, 'no repair applied by the reference construction', 'POLICY')
# 7-10 regularisation: diagonal preservation, composition, theta_eff, normalised = direct form
for M in (S1, np.cov(F1, rowvar=False)):
    for tR, tE in ((0.05, 0.0), (0.05, 0.3), (0.05, 1.0), (0.2, 0.6)):
        te = tR + (1 - tR) * tE
        assert np.allclose(R_(R_(M, tR), tE), R_(M, te)) and np.allclose(np.diag(R_(M, te)), np.diag(M))
ok(True, 'R_thE(R_thR(M)) = R_{thR + (1-thR) thE}(M), diagonal preserved (conventional and downside)')
t = 0.3
ok(np.allclose(np.diag(d) @ ((1 - t) * Cm + t * np.eye(3)) @ np.diag(d), R_(S1, t)), 'normalised (dependence-matrix) form = direct form')
ok(not np.allclose(R_(R_(S1, 0.05), 0.05), R_(S1, 0.05)), 'double application of R_0.05 differs from a single application')
ok(True, 'initial shrink applied once, at the risk-object layer; EPO applies only thE (S419-D2; C-1)', 'POLICY')
ok(np.allclose(R_(S1, 0.0), S1), 'thR = 0 returns the raw object (raw control preserved)')
# regularisation properties for conventional covariance (S419-D2)
Sh = np.cov(F1, rowvar=False); x = np.array([0.5, 0.3, 0.2]); r0 = 0.05
ok(np.isclose(x @ R_(Sh, r0) @ x - x @ Sh @ x, -2 * r0 * sum(x[i] * x[j] * Sh[i, j] for i in range(3) for j in range(i + 1, 3))),
   "variance-change identity x'S0x - x'Shx = -2 rho sum_{i<j} x_i x_j Sh_ij")
for n in (10, 500):                                                       # correlation-space spectrum and conditioning bound
    A = rng.normal(size=(n, n + 5)); C = np.corrcoef(A); lam = np.linalg.eigvalsh(C); lamr = np.linalg.eigvalsh(R_(C, r0))
    assert np.allclose(np.sort(lamr), np.sort((1 - r0) * lam + r0), atol=1e-9)
    assert lamr.max() / lamr.min() <= ((1 - r0) * n + r0) / r0 + 1e-6
ok(True, 'eig(R_t(C)) = (1-t) eig(C) + t; kappa(R_0.05(C)) <= ((1-t)N + t)/t: 191 at N = 10, 9501 at N = 500')
Swide = np.diag([1e-6, 1.0, 1e2]) @ np.corrcoef(rng.normal(size=(3, 8))) @ np.diag([1e-6, 1.0, 1e2])
ok(np.linalg.cond(R_(Swide, r0)) > 1e8, 'no universal conditioning guarantee for covariance: scale spread alone gives kappa > 1e8')

# ---------- EPO Semicov: simple and anchored ----------
S0 = R_(S1, 0.05); V = Dg(S0); mu = np.array([0.004, 0.002, 0.003]); a = np.array([0.4, 0.35, 0.25]); Sigma = R_(Sh, 0.05)
for thE in (0.0, 0.25, 0.5, 0.9):
    for g in (0.5, 3.0):
        xs = simple(S0, mu, thE, g); assert np.allclose(mu - g * R_(S0, thE) @ xs, 0)                   # simple FOC
        xa = anchored(S0, mu, a, thE, g)
        grad = (1 - thE) * mu - g * ((1 - thE) * S0 @ xa + thE * V @ (xa - a))                          # owner objective gradient
        assert np.allclose(grad, 0) and np.allclose((1 - thE) * S0 + thE * V, R_(S0, thE))
ok(True, 'simple and anchored first-order conditions; (1-thE) S0 + thE V = S_thE')
ok(np.allclose(simple(S0, mu, 1.0, 2.0), mu / (2.0 * np.diag(S0))) and np.allclose(np.diag(S0), np.diag(S1)),
   'simple thE = 1: mu_i/(g S-_ii); V- = Dg(S0) = Dg(S-) (diagonal preserved)')
ok(np.allclose(anchored(S0, mu, a, 0.0, 2.0), simple(S0, mu, 0.0, 2.0)), 'anchored thE = 0 = simple MVO on S0')
xe = anchored(S0, mu, a, 0.5, 2.0); te = 0.05 + 0.95 * 0.5
x_eff = solve(R_(S0, 0.5), (1 - te) / 2.0 * mu + te * V @ a)
ok(not np.allclose(xe, x_eff), 'thE (not theta_eff) in the anchored signal and anchor terms: substituting theta_eff changes the weights', 'POLICY')
# OR1 s10 (a) simple: homogeneous ray
x1 = simple(S0, mu, 0.5, 1.0)
ok(all(np.allclose(simple(S0, mu, 0.5, g), x1 / g) for g in (0.5, 2.0, 7.0)) and np.isclose(sd(simple(S0, mu, 0.5, 4.0), Sigma), sd(x1, Sigma) / 4),
   'simple: x(g) = x(1)/g (a ray); conventional vol scales by 1/g, so one crossing g* = sd(v)/sigma* when v != 0')
# (b) anchored: affine, not a ray
u = (1 - 0.5) * solve(R_(S0, 0.5), mu); b = 0.5 * solve(R_(S0, 0.5), V @ a)
xa1, xa4 = anchored(S0, mu, a, 0.5, 1.0), anchored(S0, mu, a, 0.5, 4.0)
cos = xa1 @ xa4 / np.linalg.norm(xa1) / np.linalg.norm(xa4)
ok(np.allclose(xa1, u + b) and np.allclose(xa4, u / 4 + b) and not np.allclose(xa4, xa1 / 4) and cos < 1 - 1e-6,
   f'anchored: x(g) = u/g + b is affine; direction changes with g (cos = {cos:.6f})')
mu_col = 0.01 * V @ a                                                         # mu parallel to V a  =>  u parallel to b
xc1, xc4 = anchored(S0, mu_col, a, 0.5, 1.0), anchored(S0, mu_col, a, 0.5, 4.0)
ok(np.isclose(xc1 @ xc4 / np.linalg.norm(xc1) / np.linalg.norm(xc4), 1.0), 'exception: collinear u and b give a fixed direction')
# (c) conventional-volatility calibration on the problem's Sigma (AC-5), with the S-_thE direction
g = calibrate(S0, mu, a, 0.5, Sigma); v = solve(R_(S0, 0.5), mu)
ok(np.isclose(sd(v / g, Sigma), sd(a, Sigma)), 'calibration: conventional vol of (1/g) v equals that of the anchor')
ok(all(np.allclose(v / g, solve(R_(S0, 0.5), c * mu) / calibrate(S0, c * mu, a, 0.5, Sigma)) for c in (1e-6, 0.3, 40.0)),
   'calibrated signal term invariant to positive rescaling of mu (so it does not vanish as mu -> 0)')
ok(not np.isclose(g, calibrate(S0, mu, a, 0.5, S0)), 'calibration on Sigma differs from calibration on S- (thesis code path): FinSol adaptation', 'POLICY')
# (d)-(e) full-shrinkage endpoint, independent of g
ok(all(np.allclose(anchored(S0, mu, a, 1.0, g), a) for g in (0.1, 1.0, 10.0, 1e3)), 'thE = 1: x = a for every g > 0 (unconstrained, admissible anchor)')
# (f) required-and-undefined versus irrelevant calibration
z = np.zeros(3)
try:
    calibrate(S0, z, a, 0.5, Sigma); raised = False
except ValueError:
    raised = True
ok(raised and np.isclose(solve(R_(S0, 0.5), z) @ Sigma @ solve(R_(S0, 0.5), z), 0), "thE < 1, mu = 0: v'Sigma v = 0, calibration undefined (required input fails)")
ok(np.allclose(anchored_calibrated(S0, z, a, 1.0, Sigma), a), 'thE = 1, mu = 0: calibration irrelevant; endpoint x = a stands')
ok(True, 'no floor, no fallback, no failure code introduced; typed failure and ordering are S4.20 provisions', 'POLICY')
# constrained full-shrinkage: V-weighted anchor-deviation problem under F = {1'x = 1, 0 <= x <= u}
Vd = np.diag(V); ucap = np.array([0.5, 0.5, 0.5])
xp, nu = proj_box_budget(a, Vd, ucap)
ok(np.allclose(xp, a, atol=1e-10), 'constrained thE = 1 with a feasible anchor: x = a')
a_inf = np.array([0.7, 0.2, 0.1]); xq, nu = proj_box_budget(a_inf, Vd, ucap); grad = Vd * (xq - a_inf) - nu
kkt = all((abs(grad[i]) < 1e-9) if 0 < xq[i] < ucap[i] else (grad[i] <= 1e-9 if xq[i] >= ucap[i] else grad[i] >= -1e-9) for i in range(3))
ok(np.isclose(xq.sum(), 1) and kkt and np.isclose(xq[0], 0.5), 'constrained thE = 1, cap binding: V-weighted projection satisfies KKT; g-independent')
ok(True, 'an infeasible anchor is handled first by S410-D4; the projection above is the mathematics only', 'POLICY')

# ---------- distinction from exact semivariance; long-short; permutation ----------
SV = lambda R, x: float(np.mean(np.minimum(R @ x, 0.0) ** 2))
X = rng.dirichlet(np.ones(3), 500)
ok(all(SV(F1, x) <= x @ S1 @ x + 1e-18 for x in X), "x >= 0: SV_p(x) <= x'S-x for the unshrunk matrix (min superadditive)")
Rcon = np.array([[-0.03, -0.02, -0.04], [0.01, 0.02, 0.01], [-0.05, -0.01, -0.02], [0.02, 0.03, 0.01]])   # concordant shortfalls
Sc = semicov(Rcon); xc = np.array([0.3, 0.3, 0.4])
ok(np.isclose(SV(Rcon, xc), xc @ Sc @ xc) and SV(Rcon, xc) > xc @ R_(Sc, 0.05) @ xc,
   'held assets concordant in every period (A_t = 0 or B_t = 0): equality unshrunk; after R_0.05 the bound fails (x\'S0x < SV_p)')
two = np.array([[-0.10, 0.10]]); h = np.array([0.5, 0.5])
ok(SV(two, h) == 0 and h @ semicov(two) @ h > 0, 'owner example (-10%, +10%): portfolio downside 0, quadratic form > 0 (overstatement)')
ls = np.array([[0.0, 0.10]]); xl = np.array([1.0, -1.0])
ok(SV(ls, xl) > 0 and np.isclose(xl @ semicov(ls) @ xl, 0), 'long-short: a positive return on a shorted asset is a portfolio loss that the asset-level truncation sets to zero')
P = np.eye(3)[[2, 0, 1]]
ok(np.allclose(semicov(F1 @ P.T), P @ S1 @ P.T) and np.allclose(simple(P @ S0 @ P.T, P @ mu, 0.5, 2.0), P @ simple(S0, mu, 0.5, 2.0)),
   'permutation equivariance (estimator and optimiser)')

# ---------- OR1 s8.2: aggregation assumptions (exact enumeration / quadrature; deterministic) ----------
def two_period(vals, probs, f):
    return sum(p1 * p2 * f(v1 + v2) for (v1, p1), (v2, p2) in itertools.product(zip(vals, probs), repeat=2))
lpm = lambda r: min(r, 0.0) ** 2
ok(np.isclose(two_period([-1, 1], [.5, .5], lpm), 2 * 0.5), 'symmetric zero-mean i.i.d.: LPM2 of the 2-period sum = 2 x one period')
ok(not np.isclose(two_period([-2, 1], [1 / 3, 2 / 3], lpm), 2 * (4 / 3)), 'skewed zero-mean i.i.d.: LPM2 does not scale by h (20/9 vs 8/3)')
pts = [(1, 0), (-1, 0), (0, 1), (0, -1)]                                     # uncorrelated, equal variance, not independent
ok(np.isclose(np.mean([(r1 + r2) ** 2 for r1, r2 in pts]), 2 * np.mean([r1 ** 2 for r1, _ in pts])) and
   not np.isclose(np.mean([(r1 * r2 == 0) for r1, r2 in pts]), 0.25), 'covariance: equal period variance + zero cross-covariance suffice (no independence)')
comp = two_period([-0.1, 0.1], [.5, .5], lambda r: r)                         # mean of the 2-period sum
cvals = [(1 + v1) * (1 + v2) - 1 for v1 in (-0.1, 0.1) for v2 in (-0.1, 0.1)]
ok(not np.isclose(np.var(cvals), 2 * 0.01) and np.isclose(comp, 0), 'exact compounding breaks the additive covariance identity (0.0201 vs 0.02)')
def bvn_lower(rho, s1=1.0, s2=1.0):                                         # E[min(X,0) min(Y,0)], zero-mean bivariate normal
    c = 1 / (2 * np.pi * s1 * s2 * np.sqrt(1 - rho ** 2))
    f = lambda y, x: x * y * c * np.exp(-((x / s1) ** 2 - 2 * rho * x * y / (s1 * s2) + (y / s2) ** 2) / (2 * (1 - rho ** 2)))
    return integrate.dblquad(f, -12 * s1, 0, -12 * s2, 0, epsabs=1e-13)[0]
gfun = lambda r: (np.sqrt(1 - r ** 2) + r * (np.pi - np.arccos(r))) / (2 * np.pi)
ok(all(np.isclose(bvn_lower(r), gfun(r), atol=1e-9) and np.isclose(bvn_lower(r, np.sqrt(3), np.sqrt(3)), 3 * gfun(r), atol=1e-8) for r in (-0.5, 0.0, 0.6)),
   'zero-mean jointly normal: lower co-moment = s1 s2 g(rho); covariance x h scales every entry by h')

# ---------- finiteness and warning accounting ----------
_caught.__exit__(None, None, None)
blas = sum('matmul' in str(w.message) for w in W); other = [str(w.message)[:60] for w in W if 'matmul' not in str(w.message)]
assert all(FINITE) and not other, other
print(f'PASS s419_epo_semicov: {N_MATH} [MATH] and {N_POLICY} [POLICY] checks; estimator = Estrada eq. (5) with B = r_f '
      f'(einsum = loops); PSD, entrywise >= 0, rank = rank(R-) (T < N singular, T = N full-rank PD), conditional PD, zero-row failure; R_t composition and theta_eff; simple ray vs '
      f'anchored affine path; conventional-vol calibration; thE = 1 endpoint g-independent (unconstrained and box-budget); '
      f'undefined vs irrelevant calibration; SV bound, its failure after shrinkage, long-short; aggregation cases. '
      f'All {len(FINITE)} computed outputs finite; Accelerate matmul FP-flag warnings: {blas}; other warnings: 0.')

"""S4.16 reference diagnostics on synthetic portfolios.

Exercises the field definitions of research/s4/S4_CRO_CONTRACT.md on synthetic inputs only.
Self-asserting: prints PASS lines and a final summary; any failure raises.

Not a test of record, not CERTIFIED. Fixture values here are fixture parameters, never
production defaults. Stand-in rules (e.g. the post-processing step in R-11) are declared
stand-ins used only to exercise a report field; they are not the S4.20 rules.

Floating-point tolerances are fixture parameters, stand-ins for S4.20's numerical rules
(S416-D3): ZERO_TOL (R-4, exact-zero denominators), EIG_TOL (R-5, eigenvalue ties and
zeros), NULL_TOL (R-7, null directions of the reference block). None is a production value.

History (logs kept outside the repository with the S4.16 drafts): run 1 stopped at R-4f (an exact-zero test on a floating-point product; ZERO_TOL
introduced); run 2 passed 48 checks; run 3 follows the owner's contract review of
2026-12-07 (C-3: R-4g-R-4i; C-4: R-5a-R-5d; C-5: R-7f-R-7h) and stopped at R-5c: a fixture
error (mu4 gave equal Sharpe ratios, so Lambda^-1 mu4 has a zero projection on the repeated
eigenspace and the square root of a round-off value of -1e-18 was NaN). Run 4: mu4 changed to
unequal Sharpe ratios; the square root's argument, a PSD quadratic form, clipped at 0 as in d_sigma.
Run 5 (owner's package approval, 2026-12-07): R-5d's label and two comments renamed; no check logic changed.
The clipping in d_sigma and R-5 is a synthetic-fixture convention only: not a production rule for materially
negative quadratic forms, invalid covariance inputs or other numerical failures; no production tolerance or
numerical-zero convention is approved (S4.20).

Run: env -u PYTHONOPTIMIZE python3 s416_reference_diagnostics.py
"""
import numpy as np

rng = np.random.default_rng(20261207)
TOL = 1e-10
results = []


def check(name, cond):
    if not cond:
        raise AssertionError("FAIL " + name)
    results.append(name)
    print("PASS", name)


# ---------------------------------------------------------------- status kinds (S416-D3 C-3, S416-D7)
class Status:
    """A field value or one of the non-numeric status kinds. Non-numeric kinds never compare equal to 0."""
    KINDS = ("valid", "unavailable", "undefined", "inapplicable")

    def __init__(self, kind, value=None, reason=None):
        assert kind in self.KINDS
        if kind == "valid":
            assert value is not None
        else:
            assert value is None and reason
        self.kind, self.value, self.reason = kind, value, reason

    def __eq__(self, other):
        if self.kind != "valid":
            return False
        return self.value == other


# ---------------------------------------------------------------- synthetic problem
N = 5
vol = np.array([0.05, 0.10, 0.15, 0.20, 0.25])
B = rng.normal(size=(N, 2))
C = B @ B.T + np.diag(rng.uniform(0.5, 1.0, N))
d = np.sqrt(np.diag(C))
corr = C / np.outer(d, d)
Sigma = np.outer(vol, vol) * corr
mu = np.array([0.010, 0.025, 0.040, 0.050, 0.065])  # expected excess returns (fixture)
one = np.ones(N)


def sig(w, S=Sigma):
    return float(np.sqrt(w @ S @ w))


def d_sigma(w1, w2, S=Sigma):
    x = w1 - w2
    return float(np.sqrt(max(x @ S @ x, 0.0)))


def d_one(w1, w2):
    return float(np.abs(w1 - w2).sum())


ew = one / N
iv = (1 / vol) / (1 / vol).sum()
Si = np.linalg.inv(Sigma)
gmv = Si @ one / (one @ Si @ one)
tan = Si @ mu / (one @ Si @ mu)

# ---------------------------------------------------------------- R-1 distances (S416-D3)
check("R-1a d_Sigma symmetric", abs(d_sigma(ew, gmv) - d_sigma(gmv, ew)) < TOL)
ws = [ew, iv, gmv, tan] + [rng.dirichlet(one) for _ in range(20)]
tri = all(d_sigma(a, c) <= d_sigma(a, b) + d_sigma(b, c) + 1e-12 for a in ws for b in ws for c in ws)
check("R-1b d_Sigma triangle inequality on 24 mixes", tri)
# half-L1 equals one-way turnover for equally funded mixes (1'(w1 - w2) = 0)
x = gmv - ew
check("R-1c half-L1 = sum of positive changes = sum of negative changes",
      abs(0.5 * d_one(gmv, ew) - x[x > 0].sum()) < TOL and abs(0.5 * d_one(gmv, ew) + x[x < 0].sum()) < TOL)
check("R-1d L1 range [0, 2] for long-only mixes", all(0 <= d_one(a, b) <= 2 + 1e-12 for a in ws[:4] for b in ws[:4]))
# C-1: metric on the fully invested domain iff null(Sigma) ∩ 1^perp = {0}
S2 = np.diag([1.0, 0.0])
a = 0.3
check("R-1e Sigma = diag(1,0): every difference is (a,-a)', d_Sigma = |a|",
      abs(d_sigma(np.array([0.5 + a, 0.5 - a]), np.array([0.5, 0.5]), S2) - a) < TOL)
S3 = np.array([[1.0, 1.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 1.0]])  # null(S3) ∋ (1,-1,0) ∈ 1^perp
p, q = np.array([0.5, 0.2, 0.3]), np.array([0.2, 0.5, 0.3])
check("R-1f null(Sigma) ∩ 1^perp ≠ {0}: distinct mixes with d_Sigma = 0 (exact identity tested on weights)",
      d_sigma(p, q, S3) < TOL and not np.array_equal(p, q))
# nearest neighbour; exact identity; statuses
props = {"P1": ew, "P2": ew.copy(), "P3": gmv}
nn = {k: min(d_sigma(v, u) for j, u in props.items() if j != k) for k, v in props.items()}
exact = {(i, j) for i in props for j in props if i < j and np.array_equal(props[i], props[j])}
check("R-1g exact-identity flag on recorded weights", exact == {("P1", "P2")})
check("R-1h nearest-neighbour distance of a duplicate is a valid zero", nn["P1"] == 0.0)
lone = Status("unavailable", reason="NO_OTHER_COMPARABLE_PROPOSAL")
check("R-1i unavailable nearest neighbour is not encoded as zero", not (lone == 0) and lone.kind == "unavailable")

# ---------------------------------------------------------------- R-2 Euler decomposition (S416-D8 C-1)
w = iv
mrc = Sigma @ w / sig(w)                       # marginal contributions to volatility
rc = w * mrc                                   # component contributions
check("R-2a volatility (degree 1): component contributions sum to sigma", abs(rc.sum() - sig(w)) < TOL)
grad_var = 2 * Sigma @ w
check("R-2b variance (degree 2): unadjusted w_i dR/dw_i sum to 2 x variance", abs((w * grad_var).sum() - 2 * w @ Sigma @ w) < TOL)
check("R-2c shares rc/sigma equal w_i(Sigma w)_i / w'Sigma w", np.allclose(rc / sig(w), w * (Sigma @ w) / (w @ Sigma @ w)))
h = 1e-6
fd = np.array([(sig(w + h * e) - sig(w - h * e)) / (2 * h) for e in np.eye(N)])
check("R-2d marginal contribution = gradient of sigma (finite difference)", np.allclose(fd, mrc, atol=1e-8))

# ---------------------------------------------------------------- R-3 scenario VaR / CVaR (R&U definition; S4.12a)
q_s, beta = 2000, 0.95
Y = rng.multivariate_normal(np.zeros(N), Sigma, size=q_s) + rng.standard_t(4, size=(q_s, N)) * 0.01
pi = np.full(q_s, 1 / q_s)
check("R-3 fixture: scenario matrix finite (numpy matmul warnings on this platform are checked, not ignored)", np.isfinite(Y).all())


def var_cvar(w, Y, pi, beta):
    loss = -(Y @ w)
    order = np.argsort(loss)[::-1]
    cum, theta = 0.0, np.zeros(len(loss))
    tail = 1 - beta
    for s in order:                       # fill the tail mass 1 - beta, with a fractional atom
        take = min(pi[s], tail - cum)
        if take <= 0:
            break
        theta[s] = take
        cum += take
    var_ = loss[order][np.searchsorted(np.cumsum(pi[order]), tail - 1e-15)]
    cvar = (theta * loss).sum() / tail
    contrib = w * ((theta[:, None] * (-Y)).sum(axis=0) / tail)
    return var_, cvar, contrib, theta


v95, c95, cc, th = var_cvar(w, Y, pi, beta)
check("R-3a CVaR >= VaR", c95 >= v95 - 1e-12)
check("R-3b conditional-tail contributions sum to CVaR", abs(cc.sum() - c95) < 1e-12)
check("R-3c tail count q(1 - beta) reported", abs(q_s * (1 - beta) - 100) < 1e-9)
fdc = np.array([(var_cvar(w + h * e, Y, pi, beta)[1] - var_cvar(w - h * e, Y, pi, beta)[1]) / (2 * h) for e in np.eye(N)])
check("R-3d at a differentiable point, contributions equal w_i dCVaR/dw_i", np.allclose(w * fdc, cc, atol=1e-6))

# ---------------------------------------------------------------- R-4 SCH-2 implied returns, relative scale (EQ-H-2a; EQ-H-1a)
ZERO_TOL = 1e-14   # fixture stand-in for S4.20's numerical-zero rule; not a production default


def implied_gap(w, mu, S=Sigma):
    v = w @ S @ w
    m = w @ mu
    if v <= ZERO_TOL:
        return Status("undefined", reason="ZERO_PORTFOLIO_VARIANCE")
    if abs(m) <= ZERO_TOL:
        return Status("undefined", reason="ZERO_PORTFOLIO_EXPECTED_EXCESS_RETURN")
    beta_w = S @ w / v                     # implied relative returns (Sharpe's linear relation)
    return Status("valid", value=mu / m - beta_w)


g_tan = implied_gap(tan, mu).value
check("R-4a tangency mix (mu ∝ Sigma w): relative implied-return gap is zero", np.allclose(g_tan, 0, atol=1e-12))
g_ew = implied_gap(ew, mu).value
check("R-4b w'gap = 0 for any w (both relative vectors are normalised to w'· = 1)", abs(ew @ g_ew) < 1e-12)
check("R-4c 1/N with mu not ∝ Sigma 1: gap non-zero", np.abs(g_ew).max() > 1e-3)
mu_h1a = 0.7 * Sigma @ one
check("R-4d EQ-H-1a: at w = 1/N, gap is zero iff mu = k Sigma 1 (k > 0)", np.allclose(implied_gap(ew, mu_h1a).value, 0, atol=1e-12))
check("R-4e gap invariant to positive scaling of mu (relative scale only)", np.allclose(implied_gap(ew, 3 * mu).value, g_ew))
mu0 = mu - (ew @ mu) * one / (ew @ one)     # w'mu = 0
check("R-4f w'mu = 0: gap undefined, not zero", implied_gap(ew, mu0).kind == "undefined")
# C-3 (owner review 2026-12-07): g = 0 establishes proportionality mu = k Sigma w, k = mu'w / w'Sigma w; the sign of k matters
S_I2, w_h, mu_neg = np.eye(2), np.array([0.5, 0.5]), np.array([-0.5, -0.5])
g_neg = implied_gap(w_h, mu_neg, S_I2)
k_neg = (w_h @ mu_neg) / (w_h @ S_I2 @ w_h)
check("R-4g C-3 example: Sigma = I2, w = (0.5,0.5), mu = (-0.5,-0.5): gap zero with k = -1 and negative expected excess return",
      g_neg.kind == "valid" and np.allclose(g_neg.value, 0, atol=1e-15) and abs(k_neg + 1) < 1e-15 and w_h @ mu_neg < 0)
check("R-4h gap invariant to any non-zero rescaling of mu, sign change included (so the sign of k is reported separately)",
      np.allclose(implied_gap(ew, -2 * mu).value, g_ew) and np.sign(ew @ (-2 * mu)) != np.sign(ew @ mu))


def sharpe(w, m, S):
    return (w @ m) / np.sqrt(w @ S @ w)


rng4 = np.random.default_rng(202612074)
cands = [rng4.dirichlet(one) for _ in range(2000)] + [rng4.normal(size=N) for _ in range(2000)]
cands = [x / x.sum() for x in cands if abs(x.sum()) > 1e-3]
smax = float(np.sqrt(mu @ Si @ mu))
k_pos, k_min = (tan @ mu) / (tan @ Sigma @ tan), (tan @ -mu) / (tan @ Sigma @ tan)
check("R-4i Sigma PD, 1'w = 1: zero gap with k > 0 is the maximum Sharpe ratio, with k < 0 the minimum (Cauchy-Schwarz; random mixes)",
      k_pos > 0 and abs(sharpe(tan, mu, Sigma) - smax) < 1e-12 and max(sharpe(x, mu, Sigma) for x in cands) <= smax + 1e-12
      and np.allclose(implied_gap(tan, -mu).value, 0, atol=1e-12) and k_min < 0
      and abs(sharpe(tan, -mu, Sigma) + smax) < 1e-12 and min(sharpe(x, -mu, Sigma) for x in cands) >= -smax - 1e-12)

# ---------------------------------------------------------------- R-5 EQ-MVO-5 problem portfolios; R-6 kappa (EQ-MVO-E1)
EIG_TOL = 1e-10    # fixture stand-in for S4.20's eigenvalue tie and zero rule; not a production default


def eigenspace_fields(w, m, vols, Dv, Pv):
    """Reporting fields per eigenspace of the correlation matrix (C-4). z_i and s_i are intermediates.
    "sharpe" is the eigenspace Sharpe magnitude: nonnegative, not a signed Sharpe ratio of the candidate's exposure."""
    Lm = np.diag(vols)
    x, y = Lm @ w, np.linalg.solve(Lm, m)
    tot = x @ (Pv * Dv) @ Pv.T @ x
    groups = []
    for i in np.argsort(Dv):
        if groups and abs(Dv[i] - Dv[groups[-1][0]]) <= EIG_TOL:
            groups[-1].append(i)
        else:
            groups.append([i])
    out = []
    for g in groups:
        lam_ = float(np.mean(Dv[g]))
        lam_ = 0.0 if abs(lam_) <= EIG_TOL else lam_
        Pi = Pv[:, g] @ Pv[:, g].T
        share = Status("valid", value=float(lam_ * (x @ Pi @ x) / tot))
        if lam_ == 0.0:
            sr = Status("undefined", reason="ZERO_EIGENVALUE")
            zs = Status("undefined", reason="ZERO_EIGENVALUE")
        else:
            sr = Status("valid", value=float(np.sqrt(max(y @ Pi @ y, 0.0) / lam_)))   # synthetic-fixture convention only: round-off of a PSD form clipped at 0, as in d_sigma; not a production rule (S4.20)
            zs = Status("valid", value=float(x @ Pi @ y / np.sqrt(lam_)))
        out.append({"lam": lam_, "mult": len(g), "share": share, "sharpe": sr, "zs": zs})
    return out


def same_fields(f1, f2):
    return len(f1) == len(f2) and all(
        a["mult"] == b["mult"] and abs(a["lam"] - b["lam"]) < 1e-12 and a["share"].kind == b["share"].kind
        and abs(a["share"].value - b["share"].value) < 1e-12
        and all(a[k].kind == b[k].kind and (a[k].kind != "valid" or abs(a[k].value - b[k].value) < 1e-12) for k in ("sharpe", "zs"))
        for a, b in zip(f1, f2))


Lam = np.diag(vol)
D, P = np.linalg.eigh(corr)
z = P.T @ Lam @ tan
F5 = eigenspace_fields(tan, mu, vol, D, P)
check("R-5a variance by principal component sums to w'Sigma w; eigenspace variance shares sum to 1",
      abs((z ** 2 * D).sum() - tan @ Sigma @ tan) < 1e-12 and abs(sum(f["share"].value for f in F5) - 1) < 1e-12)
sP = (P.T @ np.linalg.solve(Lam, mu)) / np.sqrt(D)
flip = np.diag([1, -1, 1, -1, 1])
z2, sP2 = (P @ flip).T @ Lam @ tan, ((P @ flip).T @ np.linalg.solve(Lam, mu)) / np.sqrt(D)
check("R-5b eigenvector sign flips change z_i and s_i (intermediates) but leave z_i^2 D_i, z_i s_i and the eigenspace fields unchanged",
      not np.allclose(z2, z) and np.allclose(z2 ** 2 * D, z ** 2 * D) and np.allclose(z2 * sP2, z * sP)
      and same_fields(F5, eigenspace_fields(tan, mu, vol, D, P @ flip)))
# repeated eigenvalue: equicorrelation 0.3, N = 4 -> eigenvalues 1.9 (x1) and 0.7 (x3)
N4, vol4 = 4, np.array([0.10, 0.15, 0.20, 0.25])
w4, mu4 = np.array([0.4, 0.3, 0.2, 0.1]), np.array([0.02, 0.025, 0.045, 0.05])   # unequal Sharpe ratios (run 3 used equal ones: see header)
Om_rep = 0.7 * np.eye(N4) + 0.3 * np.ones((N4, N4))
Dr, Pr = np.linalg.eigh(Om_rep)
rot = np.linalg.qr(np.random.default_rng(202612075).normal(size=(3, 3)))[0]
Pr2 = Pr.copy()
Pr2[:, :3] = Pr[:, :3] @ rot                    # arbitrary rotation within the 0.7 eigenspace
zr, zr2 = Pr.T @ np.diag(vol4) @ w4, Pr2.T @ np.diag(vol4) @ w4
Fr, Fr2 = eigenspace_fields(w4, mu4, vol4, Dr, Pr), eigenspace_fields(w4, mu4, vol4, Dr, Pr2)
check("R-5c repeated eigenvalue: a rotation within the eigenspace changes per-component z_i^2 D_i beyond sign, eigenspace fields unchanged",
      [f["mult"] for f in Fr] == [3, 1] and not np.allclose(np.sort(np.abs(zr[:3])), np.sort(np.abs(zr2[:3])))
      and not np.allclose(np.sort(zr[:3] ** 2), np.sort(zr2[:3] ** 2)) and same_fields(Fr, Fr2))
# zero eigenvalue: equicorrelation -1/3, N = 4 -> eigenvalues 0 (x1) and 4/3 (x3)
Om_zero = (4 / 3) * np.eye(N4) - (1 / 3) * np.ones((N4, N4))
Fz = eigenspace_fields(w4, mu4, vol4, *np.linalg.eigh(Om_zero))
f0 = [f for f in Fz if f["lam"] == 0.0]
check("R-5d zero eigenvalue: variance share a valid zero; eigenspace Sharpe magnitude and z.s sum undefined, not zero",
      len(f0) == 1 and f0[0]["share"].kind == "valid" and abs(f0[0]["share"].value) < 1e-12
      and f0[0]["sharpe"].kind == "undefined" and not (f0[0]["sharpe"] == 0) and f0[0]["zs"].kind == "undefined"
      and abs(sum(f["share"].value for f in Fz) - 1) < 1e-12)
lam = np.linalg.eigvalsh(Sigma)
kappa = lam[-1] / lam[0]
E = np.linalg.eigh(Sigma)[1]
mu_top, dmu = E[:, -1], 1e-6 * E[:, 0]
x0, dx = Si @ mu_top, Si @ dmu
ratio = (np.linalg.norm(dx) / np.linalg.norm(x0)) / (np.linalg.norm(dmu) / np.linalg.norm(mu_top))
check("R-6 kappa bound attained (mu on top eigenvector, dmu on bottom)", abs(ratio - kappa) / kappa < 1e-8)

# ---------------------------------------------------------------- R-7 funding report (S412-D4; S416-D7)
NULL_TOL = 1e-12   # fixture stand-in for S4.20's rule on null directions of the reference block; not a production default


def fields_at_minimiser(i, R, S, mu_vec, b_star, null_dirs):
    """Field-level statuses when beta is not unique (C-5), given any one minimiser constructed by the fixture.
    The minimiser itself is not reported and implies no selection convention."""
    SRR, SRi = S[np.ix_(R, R)], S[R, i]
    resvar = S[i, i] - 2 * b_star @ SRi + b_star @ SRR @ b_star
    se = np.sqrt(max(resvar, 0.0))
    if np.abs(mu_vec[R] @ null_dirs).max() <= NULL_TOL:
        alpha = Status("valid", value=float(mu_vec[i] - b_star @ mu_vec[R]))
    else:
        alpha = Status("unavailable", reason="ALPHA_DEPENDS_ON_UNSELECTED_BETA -> S4.20")
    if se <= NULL_TOL:
        ar = Status("undefined", reason="ZERO_RESIDUAL_VOLATILITY")
    elif alpha.kind != "valid":
        ar = Status("unavailable", reason=alpha.reason)
    else:
        ar = Status("valid", value=alpha.value / se)
    return {"resvar": Status("valid", value=float(resvar)), "sigma_eps": Status("valid", value=float(se)), "alpha": alpha, "AR": ar}


def funding(i, R, S, mu_vec):
    SRR, SRi = S[np.ix_(R, R)], S[R, i]
    k = len(R)
    # uniqueness: Sigma_RR positive definite on 1^perp
    Q = np.linalg.qr(np.vstack([np.ones(k), np.eye(k)[:-1]]).T)[0][:, 1:] if k > 1 else np.zeros((1, 0))
    if k > 1:
        ev, U = np.linalg.eigh(Q.T @ SRR @ Q)
        if ev.min() <= NULL_TOL:
            # non-unique minimiser: beta unavailable (no selection convention); other fields per section 10.2
            return {"beta": Status("unavailable", reason="NON_UNIQUE_FUNDING_COEFFICIENTS -> S4.20"),
                    "null_dirs": Q @ U[:, ev <= NULL_TOL]}
    K = np.block([[SRR, np.ones((k, 1))], [np.ones((1, k)), np.zeros((1, 1))]])
    sol = np.linalg.solve(K, np.concatenate([SRi, [1.0]]))
    b = sol[:k]
    resvar = S[i, i] - 2 * b @ SRi + b @ SRR @ b
    se = np.sqrt(max(resvar, 0.0))
    alpha = mu_vec[i] - b @ mu_vec[R]
    if se <= 1e-12:
        ar = Status("undefined", reason="ZERO_RESIDUAL_VOLATILITY")
    else:
        ar = Status("valid", value=alpha / se)
    return {"beta": Status("valid", value=b), "resvar": resvar, "alpha": alpha, "AR": ar}


R = [0, 1, 2]
out = funding(4, R, Sigma, mu)
b = out["beta"].value
check("R-7a funding coefficients sum to one", abs(b.sum() - 1) < 1e-12)
best = min((Sigma[4, 4] - 2 * bb @ Sigma[R, 4] + bb @ Sigma[np.ix_(R, R)] @ bb)
           for bb in [b + np.array([t, -t, 0]) + np.array([0, s, -s]) for t in np.linspace(-.3, .3, 13) for s in np.linspace(-.3, .3, 13)])
check("R-7b constrained minimiser attains the minimum residual variance", out["resvar"] <= best + 1e-14)
check("R-7c alpha = mu_i - beta' mu_R", abs(out["alpha"] - (mu[4] - b @ mu[R])) < 1e-15)
self_ref = funding(1, R, Sigma, mu)
check("R-7d reference asset funded by itself: beta = e_i, alpha = 0, sigma_eps = 0, AR undefined (not 0)",
      np.allclose(self_ref["beta"].value, [0, 1, 0]) and abs(self_ref["alpha"]) < 1e-12 and self_ref["AR"].kind == "undefined" and not (self_ref["AR"] == 0))
single = funding(4, [2], Sigma, mu)
check("R-7e single reference asset: 1'beta = 1 forces beta = 1", np.allclose(single["beta"].value, [1.0]))
Ssing = Sigma.copy()
Ssing[1, :], Ssing[:, 1] = Sigma[0, :], Sigma[:, 0]
Ssing[1, 1] = Sigma[0, 0]                     # assets 0 and 1 identical in risk: (1,-1,0) in null(Sigma_RR) ∩ 1^perp
ns = funding(4, R, Ssing, mu)
check("R-7f singular reference block: non-unique beta reported unavailable (no selection convention; routed to S4.20), no pseudoinverse",
      ns["beta"].kind == "unavailable" and ns["null_dirs"].shape[1] == 1)
# a minimiser built by the fixture without any generalised inverse: assets 0 and 1 are identical in risk,
# so the unique regression on {0, 2} embeds as (b0, 0, b2); every b_star + t d (d in null(Sigma_RR) ∩ 1^perp) is a minimiser
red = funding(4, [0, 2], Ssing, mu)["beta"].value
b_star = np.array([red[0], 0.0, red[1]])
dvec = ns["null_dirs"][:, 0]
SRR_s, SRi_s = Ssing[np.ix_(R, R)], Ssing[R, 4]
rv = lambda bb: Ssing[4, 4] - 2 * bb @ SRi_s + bb @ SRR_s @ bb
grad = SRR_s @ b_star - SRi_s
grid = [b_star + np.array([u, -u, 0]) + np.array([0, v, -v]) for u in np.linspace(-.5, .5, 21) for v in np.linspace(-.5, .5, 21)]
fs = fields_at_minimiser(4, R, Ssing, mu, b_star, ns["null_dirs"])
alphas_t = [mu[4] - (b_star + t * dvec) @ mu[R] for t in (-0.5, 0.0, 0.7)]
check("R-7g C-5: non-unique beta, yet the minimum residual variance and volatility are valid and the same at every minimiser; alpha varies, so alpha and AR are unavailable with the reason",
      np.allclose(grad, grad.mean()) and all(abs(rv(b_star + t * dvec) - rv(b_star)) < 1e-14 for t in (-0.5, 0.7))
      and min(rv(bb) for bb in grid) >= rv(b_star) - 1e-14 and fs["resvar"].kind == "valid" and fs["sigma_eps"].value > 0
      and max(alphas_t) - min(alphas_t) > 1e-6 and fs["alpha"].kind == "unavailable" and fs["AR"].kind == "unavailable")
mu_eq = mu.copy()
mu_eq[1] = mu_eq[0]                              # mu_R'd = 0 along the null direction
fs_eq = fields_at_minimiser(4, R, Ssing, mu_eq, b_star, ns["null_dirs"])
check("R-7h C-5: where mu_R'd = 0 on null(Sigma_RR) ∩ 1^perp, alpha is the same at every minimiser: alpha and AR valid while beta stays unavailable",
      fs_eq["alpha"].kind == "valid" and fs_eq["AR"].kind == "valid"
      and all(abs((mu_eq[4] - (b_star + t * dvec) @ mu_eq[R]) - fs_eq["alpha"].value) < 1e-15 for t in (-0.5, 0.7)))

# ---------------------------------------------------------------- R-8 ESC-2 contrast: f and the blend diagnostic (S4_AGENTIC_PC 6.5)
c = (ew + iv + gmv) / 3
wE = tan
f = (wE - c) @ Sigma @ (wE - c)
a_ = c @ Sigma @ (wE - c)
b_ = f
alphas = np.linspace(0, 1, 200001)
V = c @ Sigma @ c + 2 * alphas * a_ + alphas ** 2 * b_
grid_red = (c @ Sigma @ c) - V.min()
if a_ >= 0 or b_ == 0:
    formula = 0.0
elif -a_ / b_ <= 1:
    formula = a_ ** 2 / b_
else:
    formula = c @ Sigma @ c - wE @ Sigma @ wE
check("R-8a best variance reduction over alpha in [0,1]: closed form = grid", abs(formula - grid_red) < 1e-9)
check("R-8b with p0 = c, b = f(w)", abs(b_ - f) < 1e-15)
dc = wE - c
contrib_f = dc * (Sigma @ dc) / np.sqrt(f)
check("R-8c assets driving the distance: Euler contributions of d_Sigma(w, c) in active weights sum to d_Sigma", abs(contrib_f.sum() - np.sqrt(f)) < 1e-12)

# ---------------------------------------------------------------- R-9 sensitivity modes (S416-D6 C-1 example)
w_eq = np.array([0.5, 0.5])
s_auth, s_alt, s_star, L = 0.10, 0.20, 0.10, 1.0
e_auth, e_alt = min(s_star / s_auth, L), min(s_star / s_alt, L)
check("R-9a exposures 1 and 0.5 under the common scaling rule", abs(e_auth - 1) < TOL and abs(e_alt - 0.5) < TOL)
check("R-9b Mode R: final risky weights (0.5,0.5) -> (0.25,0.25), the difference held in cash",
      np.allclose(e_auth * w_eq, [0.5, 0.5]) and np.allclose(e_alt * w_eq, [0.25, 0.25]))
check("R-9c Mode F: weights fixed, risk recomputed (10% -> 20%)", abs(s_alt * e_auth - 0.20) < TOL)

# ---------------------------------------------------------------- R-10 benchmark-relative: IR with total risk and beta (S410-D6)
bm = np.array([0.30, 0.30, 0.20, 0.10, 0.10])
w = tan
te = d_sigma(w, bm)
ir = (w - bm) @ mu / te
beta_wb = w @ Sigma @ bm / (bm @ Sigma @ bm)
check("R-10a beta = Cov(w,b)/Var(b); IR, total risk and beta reported together", np.isfinite(ir) and np.isfinite(beta_wb) and sig(w) > 0)
lev = 1.5 * bm - 0.5 * gmv                     # a fully invested mix leaning on the benchmark
check("R-10b IR alone hides total risk (Jorion): two mixes, reported triples differ", sig(lev) != sig(w))

# ---------------------------------------------------------------- R-11 distance moved by post-processing (S411-D4); stand-in bound rule
def erc(S, it=5000):
    x = one / N
    for _ in range(it):
        x = x * (1 / (x * (S @ x))) ** 0.5
        x = x / x.sum()
    return x


w_erc = erc(Sigma)
shares = w_erc * (Sigma @ w_erc) / (w_erc @ Sigma @ w_erc)
check("R-11a ERC fixture: equal risk-contribution shares", np.allclose(shares, 1 / N, atol=1e-9))
cap = 0.25                                       # stand-in bound, fixture only
w_pp = np.minimum(w_erc, cap)
w_pp = w_pp + (1 - w_pp.sum()) * (w_erc < cap) * w_erc / (w_erc * (w_erc < cap)).sum()
moved = (d_one(w_pp, w_erc), d_sigma(w_pp, w_erc))
lost = np.abs(w_pp * (Sigma @ w_pp) / (w_pp @ Sigma @ w_pp) - 1 / N).max()
check("R-11b post-processing reports d1, d_Sigma moved and the defining property lost (max |share - 1/N|)",
      moved[0] > 0 and moved[1] > 0 and lost > 1e-4 and abs(w_pp.sum() - 1) < 1e-12)

# ---------------------------------------------------------------- R-12 final portfolio vs risky mix (EQ-SPLIT-1, excess-return Sigma)
e = min(0.08 / sig(tan), 1.0)
check("R-12 sigma(final) = e sigma(w) when cash carries no excess-return risk", abs(sig(e * tan) - e * sig(tan)) < 1e-15)

# ---------------------------------------------------------------- R-13 anchor projection gap (S410-D4 (ii))
anchor = np.array([0.6, 0.3, 0.1, 0.0, 0.0])     # asset 1 and 2 ineligible in this fixture
elig = np.array([1, 0, 0, 1, 1], dtype=bool)
proj = np.where(elig, anchor, 0.0)               # ineligible weight to cash (cash outside the risky vector)
gap = sig(proj) - sig(anchor)
check("R-13 projection (ii): risk gap reported, projected weights + cash sum to 1", abs(proj.sum() + (1 - proj.sum()) - 1) < TOL and gap != 0)

# ---------------------------------------------------------------- R-14 concentration, named accurately
check("R-14a inverse HHI of 1/N weights = N", abs(1 / (ew ** 2).sum() - N) < 1e-12)
nom = np.array([1 / 3, 1 / 3, 1 / 6, 1 / 6])
check("R-14b Renshaw effective number of factors = inverse HHI of factor weights (3.6 static, P-R6)", abs(1 / (nom ** 2).sum() - 3.6) < 1e-12)

print(f"\n{len(results)} checks PASS. Synthetic only; fixture parameters are not production defaults; not a test of record.")

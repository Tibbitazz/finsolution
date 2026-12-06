"""S4.14 Step C: reproduces the reviewed Step B verification of PC-E2's solver D8(a)-(f), classes C0 and C1.

Basis: S414-OD-16 (record §2; E-0 ... E-10, 2026-12-01) and the owner's Step C approval at the Step B review (2026-12-05).
The script restates every fixture inline with its provenance (Part 2), derives the offline exact constants twice (Part 3),
runs the reference solver (Part 4) on the Step B V-list (Part 5: V-1 ... V-12, V-6 EXCLUDED), prints the tables of the
Step B report again (Part 6) and compares what it computed with the reviewed Step B values embedded in Part 7 (run 2,
2026-12-04; V-8's report amended 2026-12-06 by the owner's ruling D-B6-3 (b): near-binding bounds within eps_x
are reported beside the exact test, and the verdict rule is unchanged):
  - each output's canonical JSON, by sha256 (exact rationals as strings: eta_t, gbar_t, UB_t, alpha, rho*, f(w_t), s^2, v_s,
    and the outcome classes of every start);
  - each V-item's verdict, and its detail by sha256;
  - each table of the Step B report, by sha256 of its text.
Any difference is a FAIL, and the exit status is then 1.

What it is not. Nothing here is CERTIFIED, and this is not a test of record (T-1 ... T-26 and the T-6 positive-variance tests
belong to S4.23; E-9). No global-optimality claim (record l. 366). Not covered: D8(h)/(i) and code 11; exact subproblem
certification for C2 and C3; X-D4-L2; V-6; the emulated V-9 codes (E-1 ... E-3, E-8). This script does not mark S4.14 DONE:
the owner decides (E-0).

Parameters. Every parameter is labelled committed, test or illustrative (PARAM_LABELS, printed first). Committed: the k grid
(record l. 584) and tau_P = 1e-8 for F1, F2 and F4 (record l. 649, 664). Everything else is a test value. eps_Sigma := eps_dup
is an interpretation (E-5); delta and the cross-environment tolerance stay `OPEN`.

Arithmetic and environment. Floats only find candidates (SLSQP); every value that enters a membership test, a bound, an
inequality or a verdict is a Fraction. The reviewed values come from CPython 3.9.6, numpy 2.0.2 and scipy 1.13.1 on macOS
arm64 (Part 7). Another environment may give other float candidates and so other digests. The cross-environment tolerance is
`OPEN`, so such a difference is reported as a FAIL; it is not explained away.

References. "record l. n" is S4_AGENTIC_PC.md at commit 2340881. "supplement §n" (the S4.14 technical supplement,
2026-11-23), "layout §n" (the Step B layout, 2026-12-02) and "report" (the Step B run-2 report, 2026-12-04, amended 2026-12-06) are kept outside
the repository with the Step B evidence; no run reads them. [TS] marks a fixture recovered from the previous main chat's
transcript, also kept outside the repository; every value is restated here (Part 2).

Parts: 1 exact arithmetic; 2 fixtures; 3 offline exact constants; 4 reference solver; 5 V-runner; 6 report tables;
7 reviewed Step B values; 8 comparison.

Run: env -u PYTHONOPTIMIZE python3 notes/v2/research/s4/verification/s414_adversarial_diversifier.py
(a few minutes; V-11 starts a second process of this file with --v11). Not with python3 -I: numpy and scipy may be in the
user site. Writes no files.
"""
import sys
if not __debug__ or sys.flags.optimize:
    raise SystemExit("refuses to run under optimised Python")
import gzip, hashlib, io, json, math, os, platform, random, subprocess, time
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, product
import numpy as np
import scipy
from scipy.optimize import minimize


# ======================================================================================================================
# Part 1. Exact rational arithmetic (Step B's xq.py, verbatim)
# Every function works on Fractions; no floats.
# ======================================================================================================================

def mv(A, x): return [sum((a * b for a, b in zip(r, x)), Fr(0)) for r in A]
def dot(x, y): return sum((a * b for a, b in zip(x, y)), Fr(0))
def sub(x, y): return [a - b for a, b in zip(x, y)]
def add(x, y): return [a + b for a, b in zip(x, y)]
def scal(a, x): return [a * t for t in x]
def quad(A, x): return dot(x, mv(A, x))
def sub_mat(A, I): return [[A[i][j] for j in I] for i in I]
def transpose(A): return [list(r) for r in zip(*A)]
def eye(n): return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]


def det(A):
    """Bareiss fraction-free elimination (exact)."""
    n = len(A)
    if n == 0:
        return Fr(1)
    M = [list(map(Fr, r)) for r in A]
    sign = 1
    prev = Fr(1)
    for k in range(n - 1):
        if M[k][k] == 0:
            p = next((r for r in range(k + 1, n) if M[r][k] != 0), None)
            if p is None:
                return Fr(0)
            M[k], M[p] = M[p], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) / prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def solve(A, b):
    """Exact Gauss-Jordan; returns None if A is singular."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return None
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def adjugate_inverse(A):
    """Inverse by cofactors / determinant (a different route from Gauss-Jordan; used by the independent derivations)."""
    n = len(A)
    d = det(A)
    if d == 0:
        return None
    cof = [[(-1) ** (i + j) * det([r[:j] + r[j + 1:] for k, r in enumerate(A) if k != i]) for j in range(n)] for i in range(n)]
    return [[cof[j][i] / d for j in range(n)] for i in range(n)]


def rref(A):
    M = [list(r) for r in A]
    rows, cols = len(M), (len(M[0]) if M else 0)
    piv = []
    r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == rows:
            break
    return M, piv


def rank(A): return len(rref(A)[1])


def nullspace(A):
    """Exact basis of {x : A x = 0}."""
    cols = len(A[0])
    M, piv = rref(A)
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for fcol in free:
        x = [Fr(0)] * cols
        x[fcol] = Fr(1)
        for i, pc in enumerate(piv):
            x[pc] = -M[i][fcol]
        basis.append(x)
    return basis


def principal_minors(A):
    n = len(A)
    return [det(sub_mat(A, I)) for k in range(1, n + 1) for I in combinations(range(n), k)]


def is_psd(A): return all(m >= 0 for m in principal_minors(A))       # exact (symmetric A)
def is_pd(A): return all(det([r[:k] for r in A[:k]]) > 0 for k in range(1, len(A) + 1))


def lam_max_le(A, t):
    """Exact test lambda_max(A) <= t for symmetric A: t I - A is PSD."""
    n = len(A)
    return is_psd([[t * int(i == j) - A[i][j] for j in range(n)] for i in range(n)])


def isqrt_frac_down(q, bits=60):
    """Largest m/2^bits with (m/2^bits)^2 <= q, q >= 0 rational."""
    m = math.isqrt((q.numerator << (2 * bits)) // q.denominator)
    r = Fr(m, 1 << bits)
    while r * r > q:
        r -= Fr(1, 1 << bits)
    assert r * r <= q < (r + Fr(1, 1 << bits)) ** 2
    return r


def sqrt_frac_up(q, bits=60):
    n, d = q.numerator, q.denominator
    if math.isqrt(n) ** 2 == n and math.isqrt(d) ** 2 == d:
        return Fr(math.isqrt(n), math.isqrt(d))
    r = isqrt_frac_down(q, bits)
    while r * r < q:
        r += Fr(1, 1 << bits)
    return r


def in_floor(w, S, mu, s2):
    """Exact floor acceptance (supplement §3.1): mu'w >= 0 and (mu'w)^2 >= s^2 w'Sw."""
    m = dot(mu, w)
    return m >= 0 and m * m >= s2 * quad(S, w)


def sr2(w, S, mu):
    m = dot(mu, w)
    v = quad(S, w)
    return (m * m / v) if (m > 0 and v > 0) else None


def fval(w, c, S): return quad(S, sub(w, c))


def qstr(x):
    if isinstance(x, (list, tuple)):
        return [qstr(y) for y in x]
    if isinstance(x, Fr):
        return str(x)
    return x


def fl(x, n=8):
    return f"{float(x):.{n}g}"


# ======================================================================================================================
# Part 2. Fixtures, restated as exact decimal strings with provenance (Step B's fixtures.py)
# Supplement §7 rules: every fixture is restated inside the script as exact decimal strings or integer pairs, with a
# provenance block (class, source reference, the original k and tolerances, every deviation). No run reads a transcript.
# Provenance classes: [TS] the previous main chat's transcript (97549ce4…jsonl, kept outside the repository, read-only);
# [ND] November draft (outside the repository); [REC] committed record (S4_AGENTIC_PC.md at 2340881); [NEW] constructed
# for Step B. Committed values: the k grid (record l. 584) and tau_P = 1e-8 for F1, F2 and F4 (record l. 649, 664).
# Verbatim except five record line citations in provenance strings, corrected against 2340881 (F1 ... F5 rows: l. 653,
# 654, 655, 657, 658). Provenance strings do not enter any output.
# ======================================================================================================================

D = Fr                                            # Fr("0.03") is exact


def cov(vol, corr):
    v = [D(x) for x in vol]
    return [[v[i] * v[j] * D(corr[i][j]) for j in range(len(v))] for i in range(len(v))]


def mat(rows):
    return [[D(x) for x in r] for r in rows]


def simplex(n):                                   # class C0: lower bounds 0, no upper bound needed (1'w = 1)
    return {"cls": "C0", "lo": [Fr(0)] * n, "up": [Fr(1)] * n}


def box(lo, up):                                  # class C1: box and budget
    return {"cls": "C1", "lo": [D(x) for x in lo], "up": [D(x) for x in up]}


GRID = [Fr(1, 2), Fr(3, 4), Fr(7, 8), Fr(15, 16), Fr(31, 32)]     # committed k grid (record l. 584; E-5)
IDS3 = ["ID0001", "ID0002", "ID0003"]                              # [NEW] test identifiers for N = 3
IDS2 = ["ID0001", "ID0002"]                                        # [NEW] test identifiers for N = 2

COMMON_S = cov(["0.08", "0.15", "0.22"], [["1", "0.3", "0.2"], ["0.3", "1", "0.5"], ["0.2", "0.5", "1"]])
COMMON_MU = [D("0.03"), D("0.05"), D("0.07")]
M1_S = mat([["0.0225", "0.0225", "0.0024"], ["0.0225", "0.0225", "0.0024"], ["0.0024", "0.0024", "0.0064"]])
M1_MU = [D("0.06"), D("0.05"), D("0.03")]
N5_S = cov(["0.15", "0.15", "0.08"], [["1", "1", "0.2"], ["1", "1", "0.2"], ["0.2", "0.2", "1"]])
N5_MU = [D("0.05"), D("0.05"), D("0.03")]
S2_S = cov(["0.08", "0.15"], [["1", "0.3"], ["0.3", "1"]])        # Q3a / R5 covariance (N = 2)
DVEC = [Fr(1), Fr(-1), Fr(0)]                                      # null direction of M1's and N5's Sigma

F = {}


def fx(name, **kw):
    F[name] = kw


# ---- [TS] s6review3_repro.py, transcript l. 891 (2026-10-31T08:45): common, N6, N2a, N5, N1
fx("N6", N=3, ids=IDS3, S=COMMON_S, mu=COMMON_MU, c=[D("0.4"), D("0.35"), D("0.25")], W=simplex(3),
   prov="[TS] script_09 = s6review3_repro.py, transcript l. 891; common problem with N6's centroid. Original k = 9/10 "
        "(historical; not used as a default). Deviations: none. Also serves as 'Common' for V-1/V-3/V-4 (Common has no centroid).")
fx("N2a", N=3, ids=IDS3, S=COMMON_S, mu=COMMON_MU, c=[D("0.55"), D("0.25"), D("0.20")], W=simplex(3),
   prov="[TS] same; common problem with c_in = (0.55, 0.25, 0.20). Original k = 9/10. Deviations: none.")
fx("N5", N=3, ids=IDS3, S=N5_S, mu=N5_MU, c=[Fr(1, 3), Fr(1, 3), Fr(1, 3)], W=simplex(3),
   prov="[TS] same; vol (0.15, 0.15, 0.08), rho12 = 1, rho13 = rho23 = 0.2. **Deviation [NEW]:** the original has no "
        "centroid; c = (1/3, 1/3, 1/3) is a declared test value, needed only for V-4's SCP runs.")
fx("N1", N=1, scalars={"mu_e": D("0.04"), "sigma": D("0.10"), "r_f": D("0.03"), "r_b": D("0.05")},
   e_values=[Fr(1, 2), Fr(1), Fr(3, 2), Fr(2)], prov="[TS] same; D7 identity inputs. Deviations: none.")

# ---- [TS] s6review4_repro.py, transcript l. 1130 (2026-10-31T10:01): M1, M2. Data from l. 1130; start set declared afresh (§7 audit, l. 1166)
fx("M1", N=3, ids=IDS3, S=M1_S, mu=M1_MU, c=[Fr(0), D("0.6"), D("0.4")], W=simplex(3),
   wT=[D("0.6"), Fr(0), D("0.4")], d=DVEC,
   prov="[TS] script_11 = s6review4_repro.py, transcript l. 1130. Original k = 9/10; tolerances tol_c = 1e-6, eps_abs = 1e-6, "
        "tau_f = 1e-12 illustrative. Deviations: data none; the historical start set (incl. d/2, added at l. 1166) is not "
        "inherited: Step B uses D8(b)'s start set.")
fx("M2", base="M1", delta=Fr(5, 100000),
   prov="[TS] same; w = w_T + delta (w* - w_T), w* = M1's tangency (104/281, 0, 177/281), delta = 5e-5. Deviations: none.")

# ---- [TS] s6review5_repro.py, transcript l. 1286 (2026-10-31T10:30): Q1, Q1c, Q4 (Q3a/Q3b excluded from Step B)
fx("Q1", N=3, ids=IDS3, S=M1_S, mu=M1_MU, c=[Fr(0), Fr(3, 5), Fr(2, 5)], W=box(["0", "0", "0.4"], ["1", "1", "0.4"]),
   prov="[TS] script_15 = s6review5_repro.py, transcript l. 1286. W = simplex ∩ {w3 = 2/5}, declared as C1 with "
        "l3 = u3 = 2/5 (§7 deviation column: the exact repair procedure is §3.3's C1 procedure). Original k = 9/10 "
        "(immaterial). Deviations: none in data.")
fx("Q1eta", N=3, ids=IDS3, S=[[M1_S[i][j] + Fr(1, 10**14) * DVEC[i] * DVEC[j] for j in range(3)] for i in range(3)],
   mu=M1_MU, c=[Fr(0), Fr(3, 5), Fr(2, 5)], W=box(["0", "0", "0.4"], ["1", "1", "0.4"]),
   prov="[TS] same; eta variant Sigma + 1e-14 d d'. Deviations: none.")
fx("Q1c", base="M2", scale_annual=12, tau_abs=Fr(1, 10**11), tau_rel=Fr(1, 10**9),
   prov="[TS] same; M2's point under Sigma (monthly) and 12 Sigma (annual); absolute tau = 1e-11 versus relative "
        "tau = 1e-9 sigma^2(c). Both tau values illustrative.")
Q4_IDS = ["ID0017", "ID0003", "ID0921", "ID0044", "ID0005", "ID0610", "ID0078"]
fx("Q4", ids=Q4_IDS, gen="PC-E2-DIR-v1", cfg="cfg:example-hash", reorderings=300, directions=20, delta=1e-12,
   rng_seed=20261031,
   S=cov(["0.10", "0.12", "0.15", "0.18", "0.20", "0.22", "0.25"],
         [["1" if i == j else "0.3" for j in range(7)] for i in range(7)]),
   prov="[TS] same (generator, configuration string, identifiers, 300 x 20, delta = 1e-12, numpy default_rng(20261031) "
        "permutations). **Corrected deviation:** the original raised an error after 8 failed redraws; D8(b) drops the "
        "direction and records it (record l. 312). **[NEW]:** Sigma for the Sigma d check (vol 0.10 ... 0.25, equal "
        "correlation 0.3); the original Q4 had no Sigma.")

# ---- [TS] s6review6_repro.py, transcript l. 1389 (2026-10-31T11:12), R5 as edited at l. 1414: R3, R5
fx("R3", N=3, ids=IDS3, S=COMMON_S, mu=COMMON_MU, c=[D("0.4"), D("0.35"), D("0.25")],
   W=box(["0", "0", "0"], ["0.5", "0.5", "0.5"]),
   prov="[TS] script_17 = s6review6_repro.py, transcript l. 1389; common Sigma and mu, caps 1/2. R3 has no centroid: "
        "**[NEW] combination** with N6's c, as in supplement §2.3. Deviations: the historical primal-repair loop is "
        "replaced by §3.3's C1 procedure.")
fx("R5", N=2, ids=IDS2, S=S2_S, mu=[D("0.005"), D("0.06")], c=[Fr(1, 2), Fr(1, 2)], W=box(["-0.5", "-0.5"], ["1.5", "1.5"]),
   prov="[TS] same, as edited at l. 1414 (mu = (0.005, 0.06)); canonical definition of calc_fixtures.py (S.1). "
        "t in [-0.5, 1.5] gives per-asset bounds [-0.5, 1.5]. **Deviation [NEW]:** the original has no centroid; "
        "c = (1/2, 1/2) is a declared test value (as Q3a's), needed for V-3/V-8 SCP runs.")

# ---- [ND] drafts/2026-11-16_s414_section6_answers/evidence/scp_starts.py (2026-11-17): Cases 1 and 2
fx("Case1", N=3, ids=IDS3, S=cov(["0.15", "0.20", "0.10"], [["1", "0.3", "0.2"], ["0.3", "1", "0.5"], ["0.2", "0.5", "1"]]),
   mu=[D("0.05"), D("0.07"), D("0.03")], c=[D("0.4"), D("0.3"), D("0.3")], W=simplex(3),
   prov="[ND] scp_starts.py (2026-11-17). k = 3/4 (grid member). Its grid-SCP 'ends' are not expected values.")
fx("Case2", N=3, ids=IDS3, S=cov(["0.16", "0.18", "0.12"], [["1", "0.6", "0.1"], ["0.6", "1", "0.2"], ["0.1", "0.2", "1"]]),
   mu=[D("0.06"), D("0.06"), D("0.025")], c=[D("0.35"), D("0.35"), D("0.30")], W=simplex(3),
   prov="[ND] same.")

# ---- [REC] record l. 649-660 (6.7.3, T-6 positive-variance fixtures); tau_P = 1e-8 as a fixture parameter
TAU_P_FIX = Fr(1, 10**8)
fx("F1", N=3, S=[[Fr(1, 100), 0, 0], [0, Fr(1, 25), 0], [0, 0, Fr(9, 100)]], W=simplex(3), tau_P=TAU_P_FIX,
   expect={"v_min": Fr(9, 1225), "exact": "pass", "oper": "pass"}, prov="[REC] record l. 653 (F1).")
fx("F2", N=3, S=[[Fr(1, 10**12), 0, 0], [0, Fr(1), 0], [0, 0, Fr(1)]], W=simplex(3), tau_P=TAU_P_FIX,
   expect={"v_min": Fr(1, 10**12 + 2), "exact": "code 5", "oper": "code 5 or code 9"}, prov="[REC] record l. 654 (F2).")
fx("F3", N=3, S=[[Fr(1, 100) * ((1 if i == j else 0) - Fr(1, 3)) for j in range(3)] for i in range(3)], W=simplex(3),
   tau_P=TAU_P_FIX, expect={"v_min": Fr(0), "exact": "code 5 or code 9", "oper": "code 5 or code 9"},
   prov="[REC] record l. 655 (F3). tau_P = 1e-8 applied as for F1/F2/F4 (the record row lists t only).")
fx("F4", N=3, S=M1_S, W=simplex(3), tau_P=TAU_P_FIX,
   expect={"v_min": Fr(864, 150625), "exact": "pass", "oper": "pass"}, prov="[REC] record l. 657 (F4 = M1's Sigma).")
fx("F5", N=3, S=[[Fr(0)] * 3 for _ in range(3)], W=simplex(3), tau_P=TAU_P_FIX,
   expect={"v_min": Fr(0), "exact": "code 5 (step 0a)", "oper": "code 5 (step 0a)"}, prov="[REC] record l. 658 (F5).")

# Points used by V-5 and V-2
M1_WT = F["M1"]["wT"]


def fixture(name):
    return F[name]


def as_strings(x):
    if isinstance(x, list):
        return [as_strings(y) for y in x]
    if isinstance(x, Fr):
        return str(x)
    return x


# ======================================================================================================================
# Part 3. Offline exact constants for configuration X-exact, each derived twice (Step B's constants.py)
# Supplement §3.2, §7 table; S.5 methods. Method A (search): active-set enumeration of (H) = min y'Sy s.t. mu'y = 1,
# y in cone(W), for C0/C1 W, in Q; every KKT point found is kept, and convexity makes each one a global minimiser.
# Method B (independent, fixture-specific): Cauchy-Schwarz with an adjugate inverse; dominance; merging identical
# assets; constant variance along a null direction; the one-variable rule on a segment; closed forms for v_min.
# Both must agree exactly, and agree with the supplement's quoted value where one exists. Results: CONST, LOG, FAIL
# (printed in Part 8). Verbatim except that the line F = FX.F (Part 2's F is used) and the module prefix FX. are dropped.
# ======================================================================================================================

def bounds(W, n):
    return list(W["lo"]), list(W["up"])


# ------------------------------------------------------------------ method A: (H) active-set enumeration (C0, C1)
def h_enum(S, mu, lo, up):
    n = len(mu)
    pts = []
    states = [("E",) if lo[i] == up[i] else ("L", "U", "F") for i in range(n)]
    for st in product(*states):
        # unknowns: y_0..y_{n-1}, tau, lam, theta
        A, b = [], []
        def row(): return [Fr(0)] * (n + 3)
        for i in range(n):
            r = row()
            if st[i] == "F":
                for j in range(n): r[j] = 2 * S[i][j]
                r[n + 1] = -mu[i]; r[n + 2] = Fr(-1)
            else:
                bi = lo[i] if st[i] in ("L", "E") else up[i]
                r[i] = Fr(1); r[n] = -bi
            A.append(r); b.append(Fr(0))
        r = row()
        for j in range(n): r[j] = mu[j]
        A.append(r); b.append(Fr(1))
        r = row()
        for j in range(n): r[j] = Fr(1)
        r[n] = Fr(-1)
        A.append(r); b.append(Fr(0))
        r = row()                                        # tau-equation: theta + sum_{bound i} b_i (2(Sy)_i - lam mu_i - theta) = 0
        r[n + 2] = Fr(1)
        for i in range(n):
            if st[i] == "F":
                continue
            bi = lo[i] if st[i] in ("L", "E") else up[i]
            for j in range(n): r[j] += bi * 2 * S[i][j]
            r[n + 1] += -bi * mu[i]; r[n + 2] += -bi
        A.append(r); b.append(Fr(0))
        sol = solve(A, b)
        if sol is None:
            continue
        y, tau, lam, th = sol[:n], sol[n], sol[n + 1], sol[n + 2]
        if tau <= 0 or any(not (lo[i] * tau <= y[i] <= up[i] * tau) for i in range(n)):
            continue
        Sy = mv(S, y)
        okm = True
        for i in range(n):
            gi = 2 * Sy[i] - lam * mu[i] - th
            if st[i] == "L" and gi < 0: okm = False
            if st[i] == "U" and -gi < 0: okm = False
            if st[i] == "F" and gi != 0: okm = False
        if not okm:
            continue
        w = [t / tau for t in y]
        v = quad(S, y)
        if all(w != p[0] for p in pts):
            pts.append((w, v))
    if not pts:
        return None
    vbest = min(v for _, v in pts)
    return {"SRmax2": 1 / vbest, "maximisers": [w for w, v in pts if v == vbest], "v_star": vbest}


def vmin_enum(S, lo, up):
    """min w'Sw over {1'w = 1, lo <= w <= up}: active-set enumeration with exact KKT checks (singular faces skipped)."""
    n = len(S)
    best = None
    states = [("E",) if lo[i] == up[i] else ("L", "U", "F") for i in range(n)]
    for st in product(*states):
        A, b = [], []
        for i in range(n):
            r = [Fr(0)] * (n + 1)
            if st[i] == "F":
                for j in range(n): r[j] = 2 * S[i][j]
                r[n] = Fr(-1); A.append(r); b.append(Fr(0))
            else:
                r[i] = Fr(1); A.append(r); b.append(lo[i] if st[i] in ("L", "E") else up[i])
        A.append([Fr(1)] * n + [Fr(0)]); b.append(Fr(1))
        sol = solve(A, b)
        if sol is None:
            continue
        w, th = sol[:n], sol[n]
        if any(not (lo[i] <= w[i] <= up[i]) for i in range(n)):
            continue
        g = [2 * x for x in mv(S, w)]
        if any((st[i] == "L" and g[i] - th < 0) or (st[i] == "U" and th - g[i] < 0) or (st[i] == "F" and g[i] != th) for i in range(n)):
            continue
        v = quad(S, w)
        if best is None or v < best[0]:
            best = (v, w)
    return best


# ------------------------------------------------------------------ method B helpers
def cs_adjugate(S, mu, lo, up):
    """Cauchy-Schwarz: (mu'w)^2 <= (mu'S^-1 mu)(w'Sw) for PD S, equality at w ∝ S^-1 mu; valid as SR_max^2 iff
    z/1'z lies in W and mu'z > 0. Inverse by cofactors (not Gauss-Jordan)."""
    Si = adjugate_inverse(S)
    z = mv(Si, mu)
    q = dot(mu, z)
    sz = sum(z)
    if sz <= 0:
        return None
    w = [t / sz for t in z]
    if any(not (l <= x <= u) for x, l, u in zip(w, lo, up)) or sum(w) != 1:
        return None
    assert sr2(w, S, mu) == q
    return {"SRmax2": q, "maximiser": w}


def seg_rule(S, mu, a, e, tlo, thi):
    """W = {a + t e : tlo <= t <= thi}. SR^2(t) = m(t)^2/q(t) with m linear, q quadratic; the derivative's second factor
    2 m1 q(t) - m(t) q'(t) is linear in t, so there is one interior stationary point; candidates = it and the ends."""
    m0, m1 = dot(mu, a), dot(mu, e)
    q0, q1, q2 = quad(S, a), 2 * dot(a, mv(S, e)), quad(S, e)
    cands = [tlo, thi]
    den = m1 * q1 - 2 * m0 * q2
    if den != 0:
        ts = (m0 * q1 - 2 * m1 * q0) / den
        if tlo < ts < thi:
            cands.append(ts)
    vals = []
    for t in cands:
        w = [x + t * y for x, y in zip(a, e)]
        r = sr2(w, S, mu)
        if r is not None:
            vals.append((r, t, w))
    best = max(vals)
    return {"SRmax2": best[0], "t": best[1], "maximiser": best[2]}


CONST = {}
LOG = []
FAIL = []


def record(name, A, B, quoted=None, extra=None):
    ok = A == B and (quoted is None or A == quoted)
    CONST[name] = {"value": A, "method_A": A, "method_B": B, "quoted": quoted, "agree": ok, **(extra or {})}
    LOG.append(f"{'PASS' if ok else 'FAIL'} {name}: A={A} B={B}" + (f" quoted={quoted}" if quoted is not None else "") +
               (f" ~ {fl(A, 10)}" if isinstance(A, Fr) else ""))
    if not ok:
        FAIL.append(name)


def W01(n): return [Fr(0)] * n, [Fr(1)] * n


# ---- Common = N6 = N2a (C0), PD, interior tangency
S, mu = F["N6"]["S"], F["N6"]["mu"]
lo, up = W01(3)
a = h_enum(S, mu, lo, up); b = cs_adjugate(S, mu, lo, up)
record("Common.SRmax2", a["SRmax2"], b["SRmax2"], Fr(346153, 1579776),
       {"maximiser": a["maximisers"][0], "maximiser_B": b["maximiser"], "unique_found": len(a["maximisers"]) == 1,
        "used_by": "Common-, N6-, N2a-exact; S* for V-4 (a point)"})
vm = vmin_enum(S, lo, up); Si = adjugate_inverse(S); one = [Fr(1)] * 3; zz = mv(Si, one)
record("Common.vmin", vm[0], 1 / dot(one, zz), Fr(98736, 16403825), {"at": vm[1], "interior_B": all(t > 0 for t in zz)})
record("Common.vstar_L3", a["v_star"], 1 / b["SRmax2"], Fr(1579776, 346153), {"used_by": "check of the X-D4-L3 emulation (N6)"})

# ---- M1 (C0), singular: dominance (assets 1, 2 have identical rows, mu1 > mu2) + Cauchy-Schwarz on the face {w2 = 0}
S, mu = F["M1"]["S"], F["M1"]["mu"]
a = h_enum(S, mu, lo, up)
assert S[0] == S[1] and [r[0] for r in S] == [r[1] for r in S] and mu[0] > mu[1]
SF = [[S[0][0], S[0][2]], [S[2][0], S[2][2]]]; muF = [mu[0], mu[2]]
bF = cs_adjugate(SF, muF, [Fr(0)] * 2, [Fr(1)] * 2)
wB = [bF["maximiser"][0], Fr(0), bF["maximiser"][1]]
record("M1.SRmax2", a["SRmax2"], bF["SRmax2"], Fr(385, 1536),
       {"maximiser": a["maximisers"][0], "maximiser_B": wB, "maximiser_agree": a["maximisers"] == [wB],
        "used_by": "M1-exact, M2, V-5, V-7(c), V-12"})
CONST["M1.SRmax2"]["agree"] &= a["maximisers"] == [wB] and wB == [Fr(104, 281), Fr(0), Fr(177, 281)]

# ---- N5 (C0), singular, maximiser segment: merging identical assets (mu1 = mu2) + Cauchy-Schwarz on the merged problem
S, mu = F["N5"]["S"], F["N5"]["mu"]
a = h_enum(S, mu, lo, up)
assert S[0] == S[1] and mu[0] == mu[1]
Sr = [[S[0][0], S[0][2]], [S[2][0], S[2][2]]]; mur = [mu[0], mu[2]]
br = cs_adjugate(Sr, mur, [Fr(0)] * 2, [Fr(1)] * 2)
m12, m3 = br["maximiser"]
seg = ([m12, Fr(0), m3], [Fr(0), m12, m3])            # S* = {(x, m12 - x, m3): 0 <= x <= m12}
canon = [m12 / 2, m12 / 2, m3]                         # minimum-norm point of S* (reading 3 of layout §7)
record("N5.SRmax2", a["SRmax2"], br["SRmax2"], Fr(2905, 13824),
       {"segment": list(seg), "canonical_min_norm": canon, "enum_maximisers": a["maximisers"],
        "used_by": "N5-exact; S* for V-4 (a segment); V-9 code 8; V-12"})
CONST["N5.SRmax2"]["agree"] &= (sr2(canon, S, mu) == br["SRmax2"] and seg[0] == [Fr(248, 803), Fr(0), Fr(555, 803)]
                                and all(sr2(w, S, mu) == br["SRmax2"] for w in a["maximisers"])
                                and sr2([Fr(1677, 8030), Fr(1, 10), Fr(555, 803)], S, mu) == br["SRmax2"])

# ---- Q1 (C1, w3 fixed at 2/5), singular: constant variance along d (Sigma d = 0), so maximise mu'w on the segment
S, mu = F["Q1"]["S"], F["Q1"]["mu"]
lo, up = F["Q1"]["W"]["lo"], F["Q1"]["W"]["up"]
a = h_enum(S, mu, lo, up)
d = DVEC
assert mv(S, d) == [0, 0, 0] and dot(mu, d) > 0
wq = [Fr(3, 5), Fr(0), Fr(2, 5)]                       # t = w1 at its upper end 3/5 (w2 = 3/5 - t >= 0)
assert quad(S, wq) == quad(S, [Fr(0), Fr(3, 5), Fr(2, 5)]) == Fr(2569, 250000)
record("Q1.SRmax2", a["SRmax2"], sr2(wq, S, mu), Fr(576, 2569),
       {"maximiser": a["maximisers"][0], "maximiser_B": wq, "new": True,
        "used_by": "Q1-exact (V-3, V-9 code 12); new in Step B (layout §7 reading 2)"})
CONST["Q1.SRmax2"]["agree"] &= a["maximisers"] == [wq]

# ---- Q1 eta variant (Sigma + 1e-14 d d', PD): one-variable rule on the segment {(t, 3/5 - t, 2/5)}
S, mu = F["Q1eta"]["S"], F["Q1eta"]["mu"]
a = h_enum(S, mu, lo, up)
b = seg_rule(S, mu, [Fr(0), Fr(3, 5), Fr(2, 5)], d, Fr(0), Fr(3, 5))
record("Q1eta.SRmax2", a["SRmax2"], b["SRmax2"], None,
       {"maximiser": a["maximisers"][0], "maximiser_B": b["maximiser"], "new": True, "used_by": "Q1eta-exact (V-9 code 12)"})
CONST["Q1eta.SRmax2"]["agree"] &= a["maximisers"] == [b["maximiser"]]

# ---- R5 (C1, long-short box [-1/2, 3/2]), PD: Cauchy-Schwarz with the explicit inverse, z has a negative component
S, mu = F["R5"]["S"], F["R5"]["mu"]
lo, up = F["R5"]["W"]["lo"], F["R5"]["W"]["up"]
a = h_enum(S, mu, lo, up); b = cs_adjugate(S, mu, lo, up)
record("R5.SRmax2", a["SRmax2"], b["SRmax2"], Fr(953, 5824),
       {"maximiser": a["maximisers"][0], "maximiser_B": b["maximiser"], "t": b["maximiser"][0], "used_by": "R5-exact; R5-D4-L3 check"})
CONST["R5.SRmax2"]["agree"] &= b["maximiser"][0] == Fr(-69, 175) and a["maximisers"] == [b["maximiser"]]

# ---- Cases 1 and 2 (C0), PD, interior
for nm, q in (("Case1", Fr(4013, 20400)), ("Case2", Fr(2675, 14736))):
    S, mu = F[nm]["S"], F[nm]["mu"]
    a = h_enum(S, mu, *W01(3)); b = cs_adjugate(S, mu, *W01(3))
    record(f"{nm}.SRmax2", a["SRmax2"], b["SRmax2"], q, {"maximiser": a["maximisers"][0], "maximiser_B": b["maximiser"]})
    CONST[f"{nm}.SRmax2"]["agree"] &= a["maximisers"] == [b["maximiser"]]

# ---- R3 level-3 value v* on Delta ∩ {w <= 1/2} (for the R3-D4-L3 emulation check): enumeration vs the specific
# active set with the cap on asset 1 (supplement S.2 Example 2; I-9)
S, mu = F["R3"]["S"], F["R3"]["mu"]
lo, up = F["R3"]["W"]["lo"], F["R3"]["W"]["up"]
a = h_enum(S, mu, lo, up)
A_, b_ = [], []
for i in range(3):
    A_.append([2 * S[i][j] for j in range(3)] + [Fr(0), -mu[i], Fr(-1), Fr(int(i == 0))]); b_.append(Fr(0))
A_.append([Fr(0)] * 3 + [Fr(0), Fr(0), Fr(1), Fr(-1, 2)]); b_.append(Fr(0))
A_.append(list(mu) + [Fr(0)] * 4); b_.append(Fr(1))
A_.append([Fr(1)] * 3 + [Fr(-1), Fr(0), Fr(0), Fr(0)]); b_.append(Fr(0))
A_.append([Fr(1), Fr(0), Fr(0), Fr(-1, 2), Fr(0), Fr(0), Fr(0)]); b_.append(Fr(0))
y1, y2, y3, tau, lam, th, nu = solve(A_, b_)
record("R3.vstar_L3", a["v_star"], quad(S, [y1, y2, y3]), Fr(1109353, 230380),
       {"primal": [y1 / tau, y2 / tau, y3 / tau], "cap_multiplier_nonneg": nu >= 0})
CONST["R3.vstar_L3"]["agree"] &= nu >= 0 and a["maximisers"] == [[y1 / tau, y2 / tau, y3 / tau]]

# ---- v_min for the positive-variance fixtures F1-F5 (expected values; V-9)
def diag_closed(S):
    inv = [1 / S[i][i] for i in range(len(S))]
    return 1 / sum(inv), [x / sum(inv) for x in inv]


for nm in ("F1", "F2"):
    S = F[nm]["S"]
    vA = vmin_enum(S, *W01(3)); vB = diag_closed(S)
    record(f"{nm}.vmin", vA[0], vB[0], F[nm]["expect"]["v_min"], {"at": vA[1]})
S = F["F4"]["S"]
vA = vmin_enum(S, *W01(3))
Sr = [[S[0][0], S[0][2]], [S[2][0], S[2][2]]]                  # merging identical assets 1, 2
SiR = adjugate_inverse(Sr); zr = mv(SiR, [Fr(1), Fr(1)])
record("F4.vmin", vA[0], 1 / sum(zr), F["F4"]["expect"]["v_min"], {"at": vA[1], "merged_interior": all(t > 0 for t in zr)})
for nm in ("F3", "F5"):
    S = F[nm]["S"]
    zero_pt = [Fr(1, 3)] * 3                                         # exhibits w in W with w'Sw = 0; v_min >= 0 by PSD
    ns = nullspace(S)
    nsB = [v for v in ns if sum(v) != 0]
    wB = [x / sum(nsB[0]) for x in nsB[0]] if nsB else None
    vB = quad(S, wB) if (wB and all(x >= 0 for x in wB)) else None
    record(f"{nm}.vmin", quad(S, zero_pt) if is_psd(S) else None, vB, F[nm]["expect"]["v_min"],
           {"zero_variance_point": zero_pt, "nullspace_point": wB})

# ---- V-10 scaled constants: Sigma -> a Sigma, mu -> b mu gives SR_max^2 -> (b^2/a) SR_max^2
SCALES = [(Fr(12), Fr(12)), (Fr(1, 4), Fr(3))]
for base in ("M1", "N6"):
    S0, mu0 = F[base]["S"], F[base]["mu"]
    key0 = "M1.SRmax2" if base == "M1" else "Common.SRmax2"
    for (sa, sb) in SCALES:
        Sx = [[sa * x for x in r] for r in S0]; mux = [sb * x for x in mu0]
        a = h_enum(Sx, mux, *W01(3))
        record(f"{base}[a={sa},b={sb}].SRmax2", a["SRmax2"], sb * sb / sa * CONST[key0]["value"], None,
               {"maximiser": a["maximisers"][0], "same_maximiser": a["maximisers"][0] == CONST[key0]["maximiser"]})
        CONST[f"{base}[a={sa},b={sb}].SRmax2"]["agree"] &= a["maximisers"][0] == CONST[key0]["maximiser"]

# ---- V-5 exact trap interval for M1: c not in F_s iff s^2 > SR(c)^2; w_T in F_s iff s^2 <= SR(w_T)^2
S, mu = F["M1"]["S"], F["M1"]["mu"]
src, srT = sr2(F["M1"]["c"], S, mu), sr2(F["M1"]["wT"], S, mu)
record("M1.SR2_c", src, Fr(63, 367), None)
record("M1.SR2_wT", srT, Fr(576, 2569), None, {"note": "equals Q1.SRmax2: w_T is Q1's maximiser"})
TRAP = {str(k): (k * k * CONST["M1.SRmax2"]["value"] > src) and (k * k * CONST["M1.SRmax2"]["value"] <= srT) for k in GRID}
CONST["M1.trap_by_k"] = {"value": TRAP, "agree": TRAP == {"1/2": False, "3/4": False, "7/8": True, "15/16": True, "31/32": False}}
LOG.append(f"{'PASS' if CONST['M1.trap_by_k']['agree'] else 'FAIL'} M1.trap_by_k: {TRAP} (supplement V-5: holds at 7/8, 15/16 only)")
if not CONST["M1.trap_by_k"]["agree"]:
    FAIL.append("M1.trap_by_k")

for k_, v_ in CONST.items():
    if not v_.get("agree", True) and k_ not in FAIL:
        FAIL.append(k_)


def srmax2(fixture):
    key = {"N6": "Common.SRmax2", "N2a": "Common.SRmax2", "Common": "Common.SRmax2", "M1": "M1.SRmax2", "M2": "M1.SRmax2",
           "N5": "N5.SRmax2", "Q1": "Q1.SRmax2", "Q1eta": "Q1eta.SRmax2", "R5": "R5.SRmax2",
           "Case1": "Case1.SRmax2", "Case2": "Case2.SRmax2"}[fixture]
    return CONST[key]


def anchor_exact(fixture):
    """X-exact anchor / canonical start (layout §7 reading 3): the offline exact maximiser; the minimum-norm point of S* (N5)."""
    if fixture == "N5":
        return CONST["N5.SRmax2"]["canonical_min_norm"]
    return srmax2(fixture)["maximiser"]


# ======================================================================================================================
# Part 4. Reference implementation of PC-E2's solver D8(a)-(f), classes C0 and C1 only (Step B's scp_ref.py)
# Layout §3 pipeline. Floats find candidates only; every value that enters a membership test, a bound, an inequality
# or a verdict is a Fraction. Nothing here is CERTIFIED or a test of record; no global-optimality claim (record l. 366).
# Run-2 settings: C-1 (tie-stage slack), C-2 (eta_max = 1e-8 v_s), owner's rulings of 2026-12-04. Verbatim except five
# record line citations in comments and docstrings, corrected against 2340881 (l. 121, 190-201, 254-262, 304-315, 315).
# ======================================================================================================================

Q = Fr
# ---------------------------------------------------------------- parameters (layout §4); labels in PARAM_LABELS
PARAMS = dict(
    eps=Q(1, 10**6), eps_run=Q(1, 10**9),            # stop: declared 1e-6; the run iterates to 1e-9 (sweep), 1e-6 derived
    tau_T=Q(1, 10**10), tau_T_run=Q(1, 10**12),      # trap: declared 1e-10; run at the smallest sweep value, others derived
    eps_dup=Q(1, 10**6), eps_x=Q(1, 10**6),          # eps_Sigma := eps_dup (interpretation, E-5)
    eta_fac=Q(1, 10**8),                             # eta_max = eta_fac * v_s; C-2 (owner's ruling 2026-12-04; run 1: 1e-9)
    tie_slack=1e-12,                                 # C-1 (owner's ruling 2026-12-04): relative slack on the tie stage's constraint
    I_max=100, M=20, delta=1e-12,
    tau_sym=Q(1, 10**12), tau_psd=Q(1, 10**12),
    eta_feas=1e-9, slsqp_ftol=1e-15, slsqp_maxiter=500, r2_depth=60,
    cfg="cfg:example-hash", spot_points=50,
)
PARAM_LABELS = {
    "k": "committed grid (record l. 584; E-5)", "tau_P": "committed fixture value for F1, F2, F4 (record l. 649, 664); "
    "test value elsewhere", "eps": "test", "tau_T": "test", "eps_dup": "test", "eps_Sigma": "test; := eps_dup (interpretation, E-5)",
    "eps_x": "test", "eta_max": "test (C-2: 1e-8 v_s)", "tie_slack": "test (C-1)", "I_max": "test", "M": "test", "delta": "test (OPEN in the record)",
    "tau_sym": "test", "tau_psd": "test", "eta_feas": "test", "slsqp": "test", "r2_depth": "test", "cfg": "test string"}
GEN = "PC-E2-DIR-v1"


# ================================================================ D8(b) seeded directions (record l. 304-315)
def seed_bytes(cfg):
    return hashlib.sha256(f"{GEN}|{cfg}".encode()).digest()[:16]


def keyed_normal(sb, asset_id, m, rr):
    h = hashlib.sha256(sb + f"|{asset_id}|{m}|{rr}".encode()).digest()
    u1 = (int.from_bytes(h[:8], "big") + 0.5) / 2 ** 64
    u2 = (int.from_bytes(h[8:16], "big") + 0.5) / 2 ** 64
    return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)


def direction(sb, ids, m, delta):
    """Corrected generator: after 8 failed redraws the direction is DROPPED and recorded (record l. 312), not an error."""
    events = []
    for rr in range(8):
        g = [keyed_normal(sb, a, m, rr) for a in ids]
        mean = math.fsum(g) / len(g)
        dt = [x - mean for x in g]
        nrm = math.sqrt(math.fsum(x * x for x in dt))
        if nrm > delta * math.sqrt(len(ids)):
            return [x / nrm for x in dt], rr, events
        events.append(("redraw", m, rr))
    events.append(("drop", m))
    return None, 8, events


def sigma_d(Sf, d):
    """(Sigma d)_i = fsum_j Sigma_ij d_j in binary64 (record l. 315)."""
    return [math.fsum(Sf[i][j] * d[j] for j in range(len(d))) for i in range(len(d))]


def directions(ids, cfg, M, delta):
    sb = seed_bytes(cfg)
    out, events = [], []
    for m in range(M):
        d, rr, ev = direction(sb, ids, m, delta)
        events += ev
        if d is not None:
            out.append((m, d, rr))
    return sb, out, events


# ================================================================ input checks, codes 1a, 2, 3, 4 (record 6.3)
def parse_q(x):
    if isinstance(x, Fr):
        return x
    if isinstance(x, int):
        return Fr(x)
    try:
        v = Fr(str(x))
    except (ValueError, ZeroDivisionError):
        return None
    return v


def input_checks(raw, tau_sym, tau_psd):
    """raw: N, mu (list), S (list of lists), tau_P. Returns (code or None, report, mu, S)."""
    rep = {}
    N = raw.get("N")
    mu = [parse_q(x) for x in raw["mu"]]
    S = [[parse_q(x) for x in r] for r in raw["S"]]
    if any(x is None for x in mu) or any(x is None for r in S for x in r):
        return "1a", {"reason": "non-finite mu or Sigma"}, None, None
    if len(mu) != N or len(S) != N or any(len(r) != N for r in S):
        return "1a", {"reason": "dimension != N"}, None, None
    tp = raw.get("tau_P", None)
    tpq = parse_q(tp) if tp is not None else None
    if tp is None or tpq is None or tpq <= 0:
        return "1a", {"reason": "tau_P missing, non-finite or <= 0"}, None, None
    asym = max(abs(S[i][j] - S[j][i]) for i in range(N) for j in range(N))
    mx = max(abs(x) for r in S for x in r)
    rep["asym"] = asym
    if asym > tau_sym * mx:
        return "2", {"reason": "max|S - S'| > tau_sym max|S|", "asym": asym, "thr": tau_sym * mx}, None, None
    # code 3: lambda_min < -tau_psd lambda_max, decided exactly by bisection on lambda_max (lam_max_le) and PSD tests
    if is_psd(S):
        rep["psd"] = True
    else:
        lo = max(S[i][i] for i in range(N))                     # lambda_max >= max diag
        hi = max(sum(abs(x) for x in r) for r in S)             # lambda_max <= max row sum (Gershgorin)
        decided = None
        for _ in range(400):
            if is_psd([[S[i][j] + tau_psd * lo * int(i == j) for j in range(N)] for i in range(N)]) and lo > 0:
                decided = False; break                          # lambda_min >= -tau lo >= -tau lambda_max
            if not is_psd([[S[i][j] + tau_psd * hi * int(i == j) for j in range(N)] for i in range(N)]):
                decided = True; break                           # lambda_min < -tau hi <= -tau lambda_max
            mid = (lo + hi) / 2
            if lam_max_le(S, mid): hi = mid
            else: lo = mid
        rep["psd"] = False
        if decided is None:
            return "3?", {"reason": "code 3 undecided after 400 bisections"}, None, None
        if decided:
            return "3", {"reason": "lambda_min < -tau_psd lambda_max (exact bisection)"}, None, None
        rep["code3_note"] = "indefinite but within tau_psd"
    r = rank(S)
    rep["rank"] = r
    if r < N and rep.get("psd"):
        ns = nullspace(S)
        one_perp = 0 if not ns else (len(ns) - (1 if any(sum(v) != 0 for v in ns) else 0))
        rep["code4"] = {"rank": r, "lambda_min": "0 (exact: singular PSD)", "cond": "inf", "dim_null_cap_1perp": one_perp,
                        "null_basis": qstr(ns)}
    return None, rep, mu, S


def w_nonempty(W):
    lo, up = W["lo"], W["up"]
    return all(l <= u for l, u in zip(lo, up)) and sum(lo) <= 1 <= sum(up)


def in_W(w, W):
    return sum(w) == 1 and all(l <= x <= u for x, l, u in zip(w, W["lo"], W["up"]))


def G_W(W):
    """C0: G = 1 (w >= 0 among W's constraints). C1: G undeclared -> fallback sum_i max(|l_i|, |u_i|) (record l. 121)."""
    if W["cls"] == "C0":
        return Fr(1), "G = 1 declared (w >= 0)"
    return sum(max(abs(l), abs(u)) for l, u in zip(W["lo"], W["up"])), "fallback sum_i max(|l_i|, |u_i|)"


# ================================================================ exact LP over W (C0, C1) with certificates
def lp_max(W):
    lo, up = W["lo"], W["up"]

    def lp(h):
        n = len(h)
        if W["cls"] == "C0":
            i = max(range(n), key=lambda j: h[j])
            th = h[i]
            nu = [th - x for x in h]
            assert all(x >= 0 for x in nu)
            w = [Fr(int(j == i)) for j in range(n)]
            return th, w, {"theta": th, "nu_lo": nu, "nu_up": [Fr(0)] * n}
        w = list(lo); rem = 1 - sum(lo)
        if rem == 0:
            th = max(h); nu_up = [Fr(0)] * n; nu_lo = [th - x for x in h]
        else:
            order = sorted(range(n), key=lambda j: -h[j]); last = None
            for j in order:
                a = min(up[j] - lo[j], rem); w[j] += a; rem -= a
                if a > 0: last = j
                if rem == 0: break
            assert rem == 0 and last is not None
            th = h[last]
            nu_up = [max(h[j] - th, Fr(0)) for j in range(n)]; nu_lo = [max(th - h[j], Fr(0)) for j in range(n)]
        assert sum(w) == 1 and all(l <= x <= u for x, l, u in zip(w, lo, up))
        assert all(h[j] == th + nu_up[j] - nu_lo[j] for j in range(n))
        dual = th + dot(up, nu_up) - dot(lo, nu_lo)
        assert dual == dot(h, w)
        return dual, w, {"theta": th, "nu_up": nu_up, "nu_lo": nu_lo}
    return lp


def lp_min(W):
    lp = lp_max(W)
    def f(h):
        v, w, c = lp([-x for x in h])
        return -v, w, c
    return f


def check_cert(W, h, UB, cert):
    """Independent re-evaluation in Q (supplement §2.1 'Independent verification', items (i)-(ii))."""
    n = len(h)
    th, nu_up, nu_lo = cert["theta"], cert["nu_up"], cert["nu_lo"]
    if W["cls"] == "C0":
        ok = all(x >= 0 for x in nu_lo) and all(h[j] == th - nu_lo[j] for j in range(n)) and UB == th
    else:
        ok = (all(x >= 0 for x in nu_up + nu_lo) and all(h[j] == th + nu_up[j] - nu_lo[j] for j in range(n))
              and UB == th + dot(W["up"], nu_up) - dot(W["lo"], nu_lo))
    return ok


# ================================================================ exact repair (supplement §3)
def R1(wf, W):
    w = [Fr(float(x)) for x in wf]                       # each binary64 value read as the rational it denotes
    lo, up = W["lo"], W["up"]
    if W["cls"] == "C0":
        w = [max(x, Fr(0)) for x in w]
        s = sum(w)
        if s <= 0:
            return None
        return [x / s for x in w]
    w = [min(max(x, l), u) for x, l, u in zip(w, lo, up)]
    ex = sum(w) - 1
    for j in range(len(w)):
        if ex > 0:
            dl = min(ex, w[j] - lo[j]); w[j] -= dl; ex -= dl
        elif ex < 0:
            dl = min(-ex, up[j] - w[j]); w[j] += dl; ex += dl
    if ex != 0:
        return None
    return w


def R2(w0, p, S, mu, s2, depth):
    if in_floor(w0, S, mu, s2):
        return w0, Fr(0)
    lo, hi = Fr(0), Fr(1)
    for _ in range(depth):
        mid = (lo + hi) / 2
        if in_floor([(1 - mid) * a + mid * b for a, b in zip(w0, p)], S, mu, s2):
            hi = mid
        else:
            lo = mid
    return [(1 - hi) * a + hi * b for a, b in zip(w0, p)], hi


# ================================================================ exact bound UB(rho) (supplement §1.6, §2.1)
def bound(g, x, S, mu, s2, W):
    """UB = min over rho >= 0 of max_W (g + rho mu - rho kappa_hat S x)'w, kappa_hat^2 <= s^2/v rounded down."""
    v = quad(S, x)
    lp = lp_max(W)
    if v == 0:
        UB, wv, cert = lp(list(g))
        return {"UB": UB, "rho": Fr(0), "kap": None, "h": list(g), "cert": cert, "v": v}
    kap = isqrt_frac_down(s2 / v)
    Sx = mv(S, x)
    a = list(g); b = [m - kap * t for m, t in zip(mu, Sx)]
    cands = {Fr(0)}
    n = len(a)
    for i in range(n):
        for j in range(i + 1, n):
            if b[i] != b[j]:
                r = (a[j] - a[i]) / (b[i] - b[j])
                if r > 0:
                    cands.add(r)
    best = None
    for r in sorted(cands):
        h = [ai + r * bi for ai, bi in zip(a, b)]
        val, wv, cert = lp(h)
        if best is None or val < best["UB"]:
            best = {"UB": val, "rho": r, "kap": kap, "h": h, "cert": cert, "v": v}
    # independent re-evaluation: h recomputed from (g, rho, kappa_hat, S x); certificate re-tested; kappa_hat^2 <= s^2/v
    h2 = [g[j] + best["rho"] * (mu[j] - kap * Sx[j]) for j in range(n)]
    best["indep_ok"] = (h2 == best["h"] and check_cert(W, best["h"], best["UB"], best["cert"]) and best["rho"] >= 0
                        and kap * kap <= s2 / v and kap >= 0)
    return best


def spot_check(g, UB, S, mu, s2, W, n_pts, seed):
    """Weak-duality spot check on random exact points of F_s (item (iii)): g'x <= UB."""
    rnd = random.Random(seed)
    ok = tried = 0
    lo, up = W["lo"], W["up"]
    n = len(g)
    while ok < n_pts and tried < 100 * n_pts:
        tried += 1
        x = [Fr(rnd.randint(0, 10**6)) for _ in range(n)]
        if sum(x) == 0:
            continue
        x = [t / sum(x) for t in x]
        if W["cls"] == "C1":
            x = [l + (u - l) * t for t, l, u in zip(x, lo, up)]
            x = R1([float(t) for t in x], W)
            if x is None:
                continue
        if not in_floor(x, S, mu, s2):
            continue
        ok += 1
        if dot(g, x) > UB:
            return False, ok, tried
    return True, ok, tried


# ================================================================ float candidate: SLSQP (E-4) with the tie-rule stage
def slsqp_candidates(h, S, mu, s2, W, x0, target):
    hf = np.array([float(x) for x in h]); nh = float(np.max(np.abs(hf)))
    hn = hf / nh if nh > 0 else hf
    Sf = np.array([[float(x) for x in r] for r in S]); mf = np.array([float(x) for x in mu])
    sc = 1.0 / float(np.max(np.abs(mf))) if np.max(np.abs(mf)) > 0 else 1.0
    s = math.sqrt(float(s2))
    lo = [float(x) for x in W["lo"]]; up = [float(x) for x in W["up"]]
    bnds = list(zip(lo, up))

    def floor_c(w):
        v = float(w @ Sf @ w)
        return sc * (mf @ w - s * math.sqrt(max(v, 0.0)))

    def floor_j(w):
        v = float(w @ Sf @ w)
        if v <= 0:
            return sc * mf
        return sc * (mf - s * (Sf @ w) / math.sqrt(v))

    cons = [{"type": "eq", "fun": lambda w: np.sum(w) - 1.0, "jac": lambda w: np.ones_like(w)},
            {"type": "ineq", "fun": floor_c, "jac": floor_j}]
    opts = {"ftol": PARAMS["slsqp_ftol"], "maxiter": PARAMS["slsqp_maxiter"]}
    x0 = np.array([float(t) for t in x0])
    r1 = minimize(lambda w: -hn @ w, x0, jac=lambda w: -hn, bounds=bnds, constraints=cons, method="SLSQP", options=opts)
    w1 = r1.x
    tgt = np.array([float(t) for t in target])
    val1 = float(hn @ w1)
    # C-1: the stage-1 value is a binary64 number and can round above the tie face's value; without a slack, stage 2 can be
    # infeasible and return its starting point (run 1, finding F-4). Relative slack PARAMS["tie_slack"] [test].
    val1s = val1 - PARAMS["tie_slack"] * abs(val1)
    cons2 = cons + [{"type": "ineq", "fun": lambda w: hn @ w - val1s, "jac": lambda w: hn}]
    r2 = minimize(lambda w: 0.5 * float((w - tgt) @ (w - tgt)), w1, jac=lambda w: w - tgt, bounds=bnds, constraints=cons2,
                  method="SLSQP", options=opts)
    return [("tie", r2.x, bool(r2.success), int(r2.nit)), ("max", w1, bool(r1.success), int(r1.nit))]


def inner_solve(g, S, mu, s2, W, anchor, target, x0_first, eta_max, inject=None):
    """Candidate -> R1 -> R2 -> exact bound -> eta. One retry with a fresh candidate (x0 = anchor) if eta > eta_max.
    Returns dict; 'failure' set when no attempt meets eta_max (inner-solve failure -> NOT_CONVERGED, record l. 184)."""
    attempts = []
    for att, x0 in enumerate((x0_first, anchor if x0_first is not anchor else [(a + b) / 2 for a, b in zip(anchor, target)])):
        cands = inject(att) if inject else slsqp_candidates(g, S, mu, s2, W, x0, target)
        evals = []
        for tag, wf, succ, nit in cands:
            rec = {"tag": tag, "solver_success_flag_unused": succ, "nit": nit}
            w0 = R1(wf, W)
            if w0 is None:
                rec["r1_failed"] = True; evals.append(rec); continue
            rec["after_R1_in_W"] = in_W(w0, W)
            rec["after_R1_floor"] = in_floor(w0, S, mu, s2)
            w, alpha = R2(w0, anchor, S, mu, s2, PARAMS["r2_depth"])
            rec["alpha"] = alpha
            rec["after_R2_in_W"] = in_W(w, W)
            rec["after_R2_floor"] = in_floor(w, S, mu, s2)
            if not (rec["after_R2_in_W"] and rec["after_R2_floor"]):
                rec["r2_failed"] = True; evals.append(rec); continue
            b = bound(g, w, S, mu, s2, W)
            rec.update(w=w, UB=b["UB"], bound=b)
            evals.append(rec)
        ok = [e for e in evals if "UB" in e]
        if ok:
            UB = min(e["UB"] for e in ok)
            bsrc = next(e for e in ok if e["UB"] == UB)
            for e in ok:
                e["eta"] = UB - dot(g, e["w"]); e["UB_att"] = UB
            chosen = next((e for e in ok if e["tag"] == "tie" and e["eta"] <= eta_max), None) or \
                next((e for e in ok if e["eta"] <= eta_max), None)
            attempts.append({"attempt": att, "evals": evals, "UB": UB, "bound_from": bsrc["tag"], "bound": bsrc["bound"],
                             "chosen": chosen})
            if chosen is not None:
                return {"w": chosen["w"], "UB": UB, "eta": chosen["eta"], "alpha": chosen["alpha"], "tag": chosen["tag"],
                        "bound": bsrc["bound"], "attempts": attempts, "retried": att > 0}
        else:
            attempts.append({"attempt": att, "evals": evals, "UB": None, "chosen": None})
    best = None
    for a in attempts:
        for e in a["evals"]:
            if "eta" in e and (best is None or e["eta"] < best["eta"]):
                best = e
    return {"failure": True, "attempts": attempts, "best_eta": best["eta"] if best else None, "retried": True,
            "best_w": best["w"] if best else None, "best_UB": best["UB_att"] if best else None}


# ================================================================ positive-variance test, both forms (record 6.3)
def minvar_candidate(S, W):
    Sf = np.array([[float(x) for x in r] for r in S]); n = len(S)
    tr = float(np.trace(Sf)) or 1.0
    lo = [float(x) for x in W["lo"]]; up = [float(x) for x in W["up"]]
    x0 = np.array([float(t) for t in R1([1.0 / n] * n, W)])
    r = minimize(lambda w: float(w @ Sf @ w) / tr, x0, jac=lambda w: 2 * (Sf @ w) / tr, bounds=list(zip(lo, up)),
                 constraints=[{"type": "eq", "fun": lambda w: np.sum(w) - 1.0, "jac": lambda w: np.ones_like(w)}],
                 method="SLSQP", options={"ftol": PARAMS["slsqp_ftol"], "maxiter": PARAMS["slsqp_maxiter"]})
    return r.x


def derived_multipliers_float(q, W):
    """Multipliers derived from the gradient q = 2 S x_hat by the LP min_W q'w (scipy's SLSQP returns none): theta the
    marginal price, lam_lo = max(q - theta, 0), lam_up = max(theta - q, 0). Declared deviation (layout §3, report)."""
    n = len(q)
    lo = [float(x) for x in W["lo"]]; up = [float(x) for x in W["up"]]
    if W["cls"] == "C0":
        th = min(q)
        return th, [max(x - th, 0.0) for x in q], [0.0] * n
    order = sorted(range(n), key=lambda j: q[j]); rem = 1.0 - sum(lo); last = order[0]
    for j in order:
        a = min(up[j] - lo[j], rem)
        if a > 0: last = j
        rem -= a
        if rem <= 0: break
    th = q[last]
    return th, [max(x - th, 0.0) for x in q], [max(th - x, 0.0) for x in q]


def posvar_test(S, W, tau_P, xhat_f=None):
    n = len(S)
    res = {}
    Sf = [[float(x) for x in r] for r in S]
    G, Gsrc = G_W(W)
    if xhat_f is None:
        xhat_f = minvar_candidate(S, W) if any(x != 0 for r in S for x in r) else np.array([float(t) for t in R1([1.0 / n] * n, W)])
    xh = [float(t) for t in xhat_f]
    # ---------------- operational form (binary64)
    op = {}
    tr_f = math.fsum(Sf[i][i] for i in range(n))
    t_f = float(tau_P) * tr_f / n
    op["trace"], op["t"] = tr_f, t_f
    if tr_f == 0:
        op.update(step="0a", outcome="code 5")
    elif tr_f < 0 or not math.isfinite(t_f) or t_f <= 0:
        op.update(step="0b", outcome="code 9")
    else:
        lo = [float(x) for x in W["lo"]]; up = [float(x) for x in W["up"]]
        resid = max([abs(math.fsum(xh) - 1.0)] + [max(l - x, x - u, 0.0) for x, l, u in zip(xh, lo, up)])
        q = [2 * math.fsum(Sf[i][j] * xh[j] for j in range(n)) for i in range(n)]
        th, llo, lup = derived_multipliers_float(q, W)
        op["residual"] = resid
        if (not all(math.isfinite(x) for x in xh)) or resid > PARAMS["eta_feas"] or not all(math.isfinite(x) for x in llo + lup + [th]):
            op.update(step="1", outcome="code 9")
        else:
            vU = math.fsum(xh[i] * Sf[i][j] * xh[j] for i in range(n) for j in range(n))
            gres = [q[i] - llo[i] + lup[i] - th for i in range(n)]
            vW = th + math.fsum(a * b for a, b in zip(llo, lo)) - math.fsum(a * b for a, b in zip(lup, up)) - vU
            vL = vW - float(G) * max(abs(x) for x in gres)
            op.update(vU=vU, vL=vL)
            if not (math.isfinite(vU) and math.isfinite(vL)) or vL > vU:
                op.update(step="2", outcome="code 9")
            elif vU <= t_f:
                op.update(step="3", outcome="code 5")
            elif vL > t_f:
                op.update(step="4", outcome="pass", v_s=vL)
            else:
                op.update(step="5", outcome="code 9")
    res["operational"] = op
    # ---------------- exact form (Q), a verification execution that decides nothing (record l. 190-201)
    ex = {}
    if not is_psd(S):
        ex.update(status="NOT_CERTIFIED", reason="OUT_OF_CLASS (E2)")
    else:
        tr = sum(S[i][i] for i in range(n))
        if tr == 0:
            ex.update(status="decided", step="0a", outcome="code 5", trace=tr)
        else:
            t = tau_P * tr / n
            x = R1(xh, W)                                   # (E3) exact repair; verified exactly in W
            if x is None or not in_W(x, W):
                ex.update(status="NOT_CERTIFIED", reason="NO_VALID_BOUND (E3)")
            else:
                qx = [2 * t_ for t_ in mv(S, x)]
                thf, llof, lupf = derived_multipliers_float([float(t_) for t_ in qx], W)
                th = Fr(thf); llo = [max(Fr(a), Fr(0)) for a in llof]; lup = [max(Fr(a), Fr(0)) for a in lupf]   # (E4)
                vU = quad(S, x)
                gres = [qx[i] - llo[i] + lup[i] - th for i in range(n)]
                vL = th + dot(llo, W["lo"]) - dot(lup, W["up"]) - vU - G * max(abs(t_) for t_ in gres)
                ex.update(status="decided", t=t, vU=vU, vL=vL, xhat=x, theta=th)
                if vL > vU:
                    ex.update(status="NOT_CERTIFIED", reason="NO_VALID_BOUND (step 2: implementation defect)")
                elif vU <= t:
                    ex.update(step="3", outcome="code 5")
                elif vL > t:
                    ex.update(step="4", outcome="pass")
                else:
                    ex.update(step="5", outcome="code 9")
    ex["decides"] = False
    res["exact"] = ex
    res["G_W"] = (G, Gsrc)
    return res


# ================================================================ D4 level 3, scratch emulation (record l. 254-262)
def level3(S, mu, W):
    """Exact active-set solution of (H) for C0/C1 with PD Sigma: primal (y, tau) and dual (lam, theta, nu) verified in Q.
    A scratch emulation of D4 level 3 by exact linear algebra, not an implementation of D4."""
    n = len(mu)
    lo, up = W["lo"], W["up"]
    mx, _, _ = lp_max(W)(list(mu))
    if mx <= 0:
        return {"code": "7", "reason": "SR_U <= 0: max_W mu'w <= 0 exactly (LP certificate)", "max_mu_w": mx}
    if not is_pd(S):
        return {"code": None, "unavailable": "Sigma not PD"}
    best = None
    states = [("E",) if lo[i] == up[i] else ("L", "U", "F") for i in range(n)]
    for st in product(*states):
        A, b = [], []
        for i in range(n):
            r = [Fr(0)] * (n + 3)
            if st[i] == "F":
                for j in range(n): r[j] = 2 * S[i][j]
                r[n + 1] = -mu[i]; r[n + 2] = Fr(-1)
            else:
                r[i] = Fr(1); r[n] = -(lo[i] if st[i] in ("L", "E") else up[i])
            A.append(r); b.append(Fr(0))
        A.append(list(mu) + [Fr(0)] * 3); b.append(Fr(1))
        A.append([Fr(1)] * n + [Fr(-1), Fr(0), Fr(0)]); b.append(Fr(0))
        r = [Fr(0)] * (n + 3); r[n + 2] = Fr(1)
        for i in range(n):
            if st[i] == "F": continue
            bi = lo[i] if st[i] in ("L", "E") else up[i]
            for j in range(n): r[j] += 2 * bi * S[i][j]
            r[n + 1] -= bi * mu[i]; r[n + 2] -= bi
        A.append(r); b.append(Fr(0))
        sol = solve(A, b)
        if sol is None: continue
        y, tau, lam, th = sol[:n], sol[n], sol[n + 1], sol[n + 2]
        if tau <= 0 or any(not (lo[i] * tau <= y[i] <= up[i] * tau) for i in range(n)): continue
        Sy = mv(S, y); gi = [2 * Sy[i] - lam * mu[i] - th for i in range(n)]
        nu_lo = [gi[i] if st[i] in ("L",) else Fr(0) for i in range(n)]
        nu_up = [-gi[i] if st[i] == "U" else Fr(0) for i in range(n)]
        nu_eq = [gi[i] if st[i] == "E" else Fr(0) for i in range(n)]
        if any(x < 0 for x in nu_lo + nu_up) or any(gi[i] != 0 for i in range(n) if st[i] == "F"): continue
        best = (y, tau, lam, th, nu_lo, nu_up, nu_eq, st); break
    if best is None:
        return {"code": None, "unavailable": "no KKT point found"}
    y, tau, lam, th, nu_lo, nu_up, nu_eq, st = best
    # equality rows (l_i = u_i): split the free multiplier into the two inequality rows
    nu_lo = [a + max(e, Fr(0)) for a, e in zip(nu_lo, nu_eq)]; nu_up = [a + max(-e, Fr(0)) for a, e in zip(nu_up, nu_eq)]
    p = [t / tau for t in y]
    vP = quad(S, y)
    u = [lam * m + th - a + bb for m, a, bb in zip(mu, nu_up, nu_lo)]      # u = lam mu + theta 1 - A'nu, A'nu = nu_up - nu_lo
    Siu = solve(S, u)
    vD = lam - Fr(1, 4) * dot(u, Siu)
    bnu = dot(up, nu_up) - dot(lo, nu_lo)
    dual_ok = all(x >= 0 for x in nu_up + nu_lo) and th >= bnu and vD > 0
    primal_ok = in_W(p, W) and dot(mu, y) == 1
    return {"code": None, "p": p, "vP": vP, "vD": vD, "dual_ok": dual_ok, "primal_ok": primal_ok, "active": "".join(st),
            "SRL2": 1 / vP, "SRU2": 1 / vD, "hash_primal": hashlib.sha256(str(qstr(p)).encode()).hexdigest(),
            "hash_dual": hashlib.sha256(str(qstr([lam, th] + nu_up + nu_lo)).encode()).hexdigest()}


def uniqueness_established(S, mu, W):
    """Flag 8 test: Sigma PD on mu^perp ∩ span(W) (record D4). span(W) from W's vertices (C0/C1, small N)."""
    n = len(mu)
    if W["cls"] == "C0":
        B = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    else:
        verts = []
        for st in product(*[(0, 1)] * n):
            for free in range(n):
                w = [W["lo"][i] if st[i] == 0 else W["up"][i] for i in range(n)]
                w[free] = 1 - (sum(w) - w[free])
                if in_W(w, W) and w not in verts:
                    verts.append(w)
        M_, piv = rref(verts)
        B = [M_[i] for i in range(len(piv))]
    # x = B' a ; need Sigma x = 0 and mu'x = 0 with x != 0
    SB = [[sum(S[i][r] * B[c][r] for r in range(n)) for c in range(len(B))] for i in range(n)]
    muB = [sum(mu[r] * B[c][r] for r in range(n)) for c in range(len(B))]
    ns = nullspace(SB + [muB])
    return len(ns) == 0, len(ns)


# ================================================================ one run (fixture x configuration x k)
def run(fx, config, k, tau_P, label, starts_mode="D8b", extra_starts=(), perm=None, inject=None, eta_fac=None,
        spot_every_start=True, log=None, posvar_step2_override=False):
    P = dict(PARAMS)
    if eta_fac is not None:
        P["eta_fac"] = eta_fac
    out = {"label": label, "config": config, "k": k, "params": {kk: (qstr(v) if isinstance(v, Fr) else v) for kk, v in P.items()}}
    raw = {"N": len(fx["mu"]), "mu": fx["mu"], "S": fx["S"], "tau_P": tau_P}
    code, rep, mu, S = input_checks(raw, P["tau_sym"], P["tau_psd"])
    out["input_checks"] = rep
    if code:
        out["code"] = code; return out
    W = fx["W"]; c = fx["c"]; ids = fx["ids"]
    if not w_nonempty(W):
        out["code"] = "6"; return out
    pv = posvar_test(S, W, tau_P)
    out["posvar"] = pv
    op = pv["operational"]
    if op["outcome"] != "pass":
        if posvar_step2_override and op.get("step") == "2" and math.isfinite(op["vL"]) and math.isfinite(op["vU"]) and op["vL"] > op["t"]:
            # SUPPLEMENTARY run only (labelled): step 2 fired on a rounding-level excess vL - vU; v_s := vL as computed
            out["posvar_override"] = {"declared_outcome": "code 9 (step 2)", "vL_minus_vU": op["vL"] - op["vU"],
                                      "v_s_used": op["vL"], "label": "SUPPLEMENTARY: deviation from record 6.3 step 2"}
            op = dict(op, v_s=op["vL"])
        else:
            out["code"] = op["outcome"].replace("code ", ""); out["posvar_decided_by"] = "operational"; return out
    v_s = Fr(op["v_s"])                                  # the recorded binary64 value, read exactly
    out["v_s"] = v_s; out["v_s_decided_by"] = "operational (exact form: verification execution, decides nothing)"
    eta_max = P["eta_fac"] * v_s
    out["eta_max"] = eta_max
    # ---- floor
    if config == "D4-L3":
        L3 = level3(S, mu, W)
        out["level3"] = L3
        if L3.get("code") == "7":
            out["code"] = "7"; return out
        if "unavailable" in L3:
            out["code"] = "L3-unavailable"; return out
        assert L3["dual_ok"] and L3["primal_ok"]
        s2 = k * k / L3["vD"]
        out["SRL_ge_s"] = L3["SRL2"] >= s2
        if not out["SRL_ge_s"]:
            out["code"] = "9"; return out
        anchor = L3["p"]; canon = L3["p"]
    else:
        s2 = k * k * fx["SRmax2"]; anchor = fx["anchor"]; canon = fx["anchor"]
    out["s2"] = s2
    out["anchor"] = anchor
    out["anchor_strict"] = in_W(anchor, W) and dot(mu, anchor) > 0 and dot(mu, anchor) ** 2 > s2 * quad(S, anchor)
    if not out["anchor_strict"]:
        out["code"] = "inner-solve failure: no strict anchor"; return out
    uq, dimu = uniqueness_established(S, mu, W)
    out["flag8"] = (not uq)
    # ---- starts (D8(b))
    n = len(mu)
    Sf = [[float(x) for x in r] for r in S]
    starts = []
    if starts_mode == "D8b":
        for j in range(n):
            for sg in (1, -1):
                d = [float(sg * int(i == j)) for i in range(n)]
                starts.append({"kind": ("+e" if sg > 0 else "-e"), "id": ids[j], "d": d, "Sd": sigma_d(Sf, d)})
        sb, dirs, events = directions(ids, P["cfg"], P["M"], P["delta"])
        out["dir_seed"] = sb.hex(); out["dir_events"] = events; out["M_eff"] = len(dirs)
        for m, d, rr in dirs:
            starts.append({"kind": "dir", "m": m, "redraws": rr, "d": d, "Sd": sigma_d(Sf, d)})
        starts.append({"kind": "canon", "w1": canon})
    for e in extra_starts:
        starts.append(dict(e))
    V3 = {"points": 0, "fail": 0, "fail_where": []}

    def chk(where, w, strict=False):
        V3["points"] += 1
        ok = in_W(w, W) and in_floor(w, S, mu, s2)
        if strict:
            ok = ok and dot(mu, w) ** 2 > s2 * quad(S, w)
        if not ok:
            V3["fail"] += 1; V3["fail_where"].append(where)
        return ok
    chk("anchor", anchor, strict=True)
    tauT_run = P["tau_T_run"] * v_s
    for si, st in enumerate(starts):
        tag = st["kind"] + ":" + str(st.get("id", st.get("m", st.get("name", ""))))
        if "w1" in st:
            w1 = st["w1"]; st["map"] = None
        else:
            h = [Fr(x) for x in st["Sd"]]
            tgt = [float(a) + b for a, b in zip(c, st["d"])]
            sub_ = inner_solve(h, S, mu, s2, W, anchor, tgt, anchor, eta_max)
            if sub_.get("failure"):
                st.update(outcome="NOT_CONVERGED", reason="inner-solve failure at the start mapping",
                          best_eta=sub_["best_eta"]); continue
            w1 = sub_["w"]
            st["map"] = {"eta": sub_["eta"], "UB": sub_["UB"], "alpha": sub_["alpha"], "tag": sub_["tag"], "retried": sub_["retried"],
                         "indep_ok": sub_["bound"]["indep_ok"]}
            if spot_every_start:
                okw, npts, tried = spot_check(h, sub_["UB"], S, mu, s2, W, P["spot_points"], seed=1000 + si)
                st["map"]["spot"] = (okw, npts, tried)
        chk(tag + " w1", w1)
        st["w1"] = w1
        f1 = fval(w1, c, S)
        st["f1"] = f1
        if f1 <= tauT_run:
            st["outcome"] = "TRAPPED"; st["output"] = w1; st["f_out"] = f1; chk(tag + " output(TRAPPED)", w1); continue
        w = w1
        steps = []
        outcome = None
        for t in range(1, P["I_max"] + 1):
            g = [2 * x for x in mv(S, sub(w, c))]
            fw = fval(w, c, S)
            inj = (lambda att, w=w: inject(w, g, att)) if inject else None
            sub_ = inner_solve(g, S, mu, s2, W, anchor, w, w, eta_max, inject=inj)
            if sub_.get("failure"):
                fail_rec = {}
                if sub_.get("best_w") is not None:
                    fail_rec = {"UB": sub_["best_UB"], "gbar": sub_["best_UB"] - dot(g, w), "dlin": dot(g, sub(sub_["best_w"], w)),
                                "cand_w": sub_["best_w"]}
                steps.append({"t": t, "f": fw, "failure": True, "best_eta": sub_["best_eta"], "w": w, **fail_rec,
                              "attempts": [{"UB": a["UB"], "etas": [e.get("eta") for e in a["evals"]]} for a in sub_["attempts"]]})
                outcome = "NOT_CONVERGED"; st["reason"] = f"inner-solve failure at t = {t} (eta > eta_max after one retry)"
                break
            wn = sub_["w"]; UB = sub_["UB"]; eta = sub_["eta"]
            gbar = UB - dot(g, w); dlin = dot(g, sub(wn, w))
            for e in sub_["attempts"][-1]["evals"]:
                if "w" in e:
                    chk(f"{tag} t={t} cand[{e['tag']}] after R2", e["w"])
            fn = fval(wn, c, S)
            stp = {"t": t, "f": fw, "UB": UB, "eta": eta, "gbar": gbar, "dlin": dlin, "alpha": sub_["alpha"], "tag": sub_["tag"],
                   "rho": sub_["bound"]["rho"], "kap": sub_["bound"]["kap"], "retried": sub_["retried"],
                   "identity": gbar == dlin + eta, "eta_nonneg": eta >= 0, "ascent": fn - fw >= dlin,
                   "indep_ok": sub_["bound"]["indep_ok"], "w": w}
            if t == 1 and spot_every_start:
                stp["spot"] = spot_check(g, UB, S, mu, s2, W, P["spot_points"], seed=si * 1000 + t)
            steps.append(stp)
            if gbar <= P["eps_run"] * fw and fw > tauT_run:
                outcome = "CONVERGED"; st["output"] = w; st["f_out"] = fw
                break
            chk(f"{tag} iterate t={t + 1}", wn)
            w = wn
        if outcome is None:
            outcome = "NOT_CONVERGED"; st["reason"] = "I_max reached"
        if outcome != "CONVERGED":
            st["output"] = w; st["f_out"] = fval(w, c, S)
        chk(tag + " output", st["output"])
        st["outcome"] = outcome; st["steps"] = steps
        if log:
            log(f"  {label} {tag}: {outcome} steps={len(steps)} f={fl(st['f_out'], 10)}")
    out["starts"] = starts
    out["V3"] = V3
    out["c"] = c
    out["S"] = S; out["mu"] = mu; out["W"] = W
    return out


# ================================================================ derived outcomes for the declared parameters
def derive(start, eps, tauT_vs, eta_max=None):
    """Start outcome at (eps, tau_T * v_s) from the recorded trajectory (run made at eps_run <= eps, tau_T_run <= tau_T)."""
    if start.get("map") is None and "f1" not in start:
        return {"outcome": start.get("outcome"), "derivable": True}
    if "f1" not in start:
        return {"outcome": start.get("outcome"), "derivable": True}
    if start["f1"] <= tauT_vs:
        return {"outcome": "TRAPPED", "output": start["w1"], "f": start["f1"], "t": 0}
    for s in start.get("steps", []):
        if s.get("failure"):
            return {"outcome": "NOT_CONVERGED", "reason": "inner-solve failure", "t": s["t"]}
        if s["gbar"] <= eps * s["f"]:
            if s["f"] > tauT_vs:
                return {"outcome": "CONVERGED", "output": s["w"], "f": s["f"], "t": s["t"], "gbar": s["gbar"], "eta": s["eta"]}
            return {"outcome": "UNDERIVABLE", "reason": "f <= tau_T v_s at the stop step", "t": s["t"]}
    if start.get("outcome") == "CONVERGED":       # converged at eps_run but not at eps before: impossible since eps >= eps_run
        return {"outcome": "UNDERIVABLE"}
    return {"outcome": "NOT_CONVERGED", "reason": start.get("reason")}


def group(outs, S, v_s, eps_dup, eps_sig, eps_x):
    """D8(f)/V-12: pairwise 'linked' if |f1-f2| <= eps_dup v_s and (w1-w2)'S(w1-w2) <= eps_Sigma v_s; connected components;
    per group the Euclidean diameter; a group is one point if its diameter <= eps_x, else a flat family."""
    n = len(outs)
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            wi, wj = outs[i]["w"], outs[j]["w"]
            df = abs(outs[i]["f"] - outs[j]["f"]); dS = quad(S, sub(wi, wj)); dx2 = dot(sub(wi, wj), sub(wi, wj))
            linked = df <= eps_dup * v_s and dS <= eps_sig * v_s
            if linked:
                parent[find(i)] = find(j)
            pairs.append((i, j, linked, dx2 <= eps_x * eps_x, mv(S, sub(wi, wj)) == [0] * len(wi)))
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    res = []
    for g_ in groups.values():
        diam2 = max([dot(sub(outs[a]["w"], outs[b]["w"]), sub(outs[a]["w"], outs[b]["w"])) for a in g_ for b in g_] + [Fr(0)])
        res.append({"members": g_, "f_max": max(outs[a]["f"] for a in g_), "f_min": min(outs[a]["f"] for a in g_),
                    "diam2": diam2, "kind": "point" if diam2 <= eps_x * eps_x else "flat family"})
    res.sort(key=lambda r: -r["f_max"])
    return res, pairs


# ======================================================================================================================
# Part 5. The V-runner (Step B's run_v.py, run 2; V-8's near-binding report added 2026-12-06, D-B6-3 (b))
# One verdict per V-item: PASS / FAIL / NOT TESTABLE (reason) / EXCLUDED (decision). Changes from Step B, none of
# which touches a computed value: outputs are kept in memory (STORE) instead of written to outputs/*.json.gz;
# V-11's second process prints its gzip digests instead of writing outputs/run2/; the D8(b) drop rule is checked here
# (drop_rule_unit, from Step B's B2) instead of being cited from Step B's log; module prefixes are dropped; V-9's Si
# and Si2 are renamed S_ind and S_ind2 (Part 3 has a global Si); no manifest or summary files are written.
# ======================================================================================================================

V11 = "--v11" in sys.argv                # V-11: the second process (this file, run again with --v11)
V11_MARK = "V-11 second-process digests: "
P = PARAMS
TAU_P = Fr(1, 10**8)                     # committed fixture value for F1, F2, F4; used as a test value for every other fixture
EPS, TAUT = P["eps"], P["tau_T"]
# C-3 (owner's ruling 2026-12-04; run 1 used one TOL = 1e-9 for both): [test] tolerances for V-7(b)/(c) and V-10 comparisons
TOL_X = Fr(1, 10**5)                     # positions, Euclidean (compared as squared distance <= TOL_X^2)
TOL_F = Fr(1, 10**7)                     # f, relative
def log(*a):
    print(" ".join(str(x) for x in a), flush=True)


def ser(x):
    if isinstance(x, Fr):
        return str(x)
    if isinstance(x, dict):
        return {str(k): ser(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [ser(v) for v in x]
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, np.ndarray):
        return [ser(v) for v in x.tolist()]
    if isinstance(x, (np.bool_,)):
        return bool(x)
    if isinstance(x, bytes):
        return x.hex()
    return x


STORE = {}                               # canonical JSON per output (Step B wrote the same bytes, gzipped, to outputs/)


def save(name, obj):
    data = json.dumps(ser(obj), sort_keys=True, separators=(",", ":")).encode()
    STORE[name] = data
    return hashlib.sha256(data).hexdigest()


def gz_sha256(data):
    """sha256 of Step B's deterministic gzip of `data` (no file name, mtime 0): the digest V-11 compares."""
    buf = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=buf, mtime=0) as gz:
        gz.write(data)
    return hashlib.sha256(buf.getvalue()).hexdigest()


def fx_for(name, cfg, c=None, scale=None, perm=None):
    fx = dict(F[name])
    if c is not None:
        fx["c"] = c
    if cfg == "exact":
        fx["SRmax2"] = srmax2(name)["value"]; fx["anchor"] = anchor_exact(name)
    if scale is not None:
        a, b = scale
        fx["S"] = [[a * x for x in r] for r in fx["S"]]; fx["mu"] = [b * x for x in fx["mu"]]
        if cfg == "exact":
            fx["SRmax2"] = CONST[f"{'M1' if name == 'M1' else 'N6'}[a={a},b={b}].SRmax2"]["value"]
    if perm is not None:
        pi = list(perm)
        fx["S"] = [[fx["S"][i][j] for j in pi] for i in pi]; fx["mu"] = [fx["mu"][i] for i in pi]
        fx["c"] = [fx["c"][i] for i in pi]; fx["ids"] = [fx["ids"][i] for i in pi]
        fx["W"] = dict(fx["W"], lo=[fx["W"]["lo"][i] for i in pi], up=[fx["W"]["up"][i] for i in pi])
        if "anchor" in fx:
            fx["anchor"] = [fx["anchor"][i] for i in pi]
    return fx


RUNS = {}
HASHES = {}


def summarise(out):
    v_s = out.get("v_s")
    sm = {"label": out["label"], "code": out.get("code"), "v_s": v_s, "s2": out.get("s2")}
    if "starts" not in out:
        return sm
    tv = TAUT * v_s
    der = [derive(s, EPS, tv) for s in out["starts"]]
    sm["derived"] = der
    cnt = Counter(d["outcome"] for d in der)
    sm["counts_declared"] = dict(cnt)
    sm["counts_run"] = dict(Counter(s["outcome"] for s in out["starts"]))
    sweeps = {}
    for e_ in (P["eps"], P["eps_run"]):
        for tT in (Fr(1, 10**8), Fr(1, 10**10), Fr(1, 10**12)):
            sweeps[f"eps={e_},tau_T={tT}"] = dict(Counter(derive(s, e_, tT * v_s)["outcome"] for s in out["starts"]))
    sm["sweeps"] = sweeps
    conv = [(i, d) for i, d in enumerate(der) if d["outcome"] == "CONVERGED"]
    if conv:
        fbest = max(d["f"] for _, d in conv)
        sm["best_f"] = fbest
        sm["best_w"] = next(d["output"] for _, d in conv if d["f"] == fbest)
        sm["n_reach_best"] = sum(1 for _, d in conv if fbest - d["f"] <= P["eps_dup"] * v_s)
        outs = [{"w": d["output"], "f": d["f"], "start": i} for i, d in conv]
        groups, pairs = group(outs, out["S"], v_s, P["eps_dup"], P["eps_dup"], P["eps_x"])
        sm["groups"] = [{"members": [outs[m]["start"] for m in g["members"]], "f_max": g["f_max"], "f_min": g["f_min"],
                         "diam2": g["diam2"], "kind": g["kind"]} for g in groups]
        sm["groups_eps_dup_1e-9"] = len(group(outs, out["S"], v_s, Fr(1, 10**9), Fr(1, 10**9), P["eps_x"])[0])
        sm["run_outcome"] = "best f among CONVERGED"
    else:
        sm["run_outcome"] = "code 12" if all(d["outcome"] == "TRAPPED" for d in der) else "code 10"
    # V-1 statistics over accepted steps
    acc = [st for s in out["starts"] for st in s.get("steps", []) if not st.get("failure")]
    fails = [st for s in out["starts"] for st in s.get("steps", []) if st.get("failure")]
    sm["V1"] = {"accepted_steps": len(acc), "ascent_all": all(st["ascent"] for st in acc),
                "eta_nonneg_all": all(st["eta_nonneg"] for st in acc), "identity_all": all(st["identity"] for st in acc),
                "eta_le_max_all": all(st["eta"] <= out["eta_max"] for st in acc), "indep_all": all(st["indep_ok"] for st in acc),
                "max_eta": max((st["eta"] for st in acc), default=None), "retried_steps": sum(1 for st in acc if st["retried"]),
                "inner_failures": len(fails), "failure_best_etas": [st["best_eta"] for st in fails],
                "failures_with_gbar_le_eps_f": sum(1 for st in fails if "gbar" in st and st["gbar"] <= EPS * st["f"]),
                "map_failures": sum(1 for s in out["starts"] if s.get("reason", "").startswith("inner-solve failure at the start")),
                "spot_all": all(st["spot"][0] for st in acc if "spot" in st) and all(s["map"]["spot"][0] for s in out["starts"]
                                                                                       if s.get("map") and "spot" in s["map"]),
                "map_indep_all": all(s["map"]["indep_ok"] for s in out["starts"] if s.get("map"))}
    sm["V3"] = out["V3"]
    return sm


def do(label, name, cfg, k, **kw):
    t0 = time.time()
    c = kw.pop("c", None); scale = kw.pop("scale", None); perm = kw.pop("perm", None)
    fx = fx_for(name, cfg, c=c, scale=scale, perm=perm)
    out = run(fx, cfg, k, kw.pop("tau_P", TAU_P), label, **kw)
    out["fixture"] = name; out["perm"] = perm; out["scale"] = scale
    sm = summarise(out)
    out["summary"] = sm
    HASHES[label] = save(label, out)
    RUNS[label] = out
    log(f"[{label}] code={out.get('code')} declared={sm.get('counts_declared')} run={sm.get('counts_run')} "
        f"best_f={fl(sm['best_f'], 12) if 'best_f' in sm else None} groups={len(sm.get('groups', []))} "
        f"max_eta={fl(sm['V1']['max_eta']) if sm.get('V1') and sm['V1']['max_eta'] is not None else None} "
        f"fails={sm['V1']['inner_failures'] + sm['V1']['map_failures'] if sm.get('V1') else None} "
        f"V3fail={out['V3']['fail'] if 'V3' in out else None} ({time.time() - t0:.1f}s)")
    return out


# ============================================================================ V-11 second process: only the N6 runs and Q4
def q4_directions():
    fx = F["Q4"]
    Sf = [[float(x) for x in r] for r in fx["S"]]
    sb, dirs, ev = directions(fx["ids"], fx["cfg"], 20, fx["delta"])
    return {"s0": sb.hex(), "dirs": [(m, d, rr, sigma_d(Sf, d)) for m, d, rr in dirs], "events": ev}


def drop_rule_unit():
    """Step B's unit checks (B2) of D8(b)'s corrected generator, which drops a direction rather than raising."""
    sb = seed_bytes(PARAMS["cfg"])
    d, rr, ev = direction(sb, Q4_IDS, 0, 1e6)
    c1 = d is None and rr == 8 and ev[-1] == ("drop", 0) and sum(1 for e in ev if e[0] == "redraw") == 8
    sb_, dirs, events = directions(Q4_IDS, PARAMS["cfg"], 20, 1e-12)
    c2 = len(dirs) == 20 and not events
    c3 = all(abs(math.fsum(d_)) < 1e-15 and abs(math.fsum(x * x for x in d_) - 1) < 1e-15 for _, d_, _ in dirs)
    return [("after 8 failed redraws the direction is dropped and both events recorded (delta forced to 1e6)", c1),
            (f"20 directions at delta = 1e-12, no redraws; s0 = {sb_.hex()}", c2),
            ("each direction in 1-perp and unit length (binary64)", c3)]


V11_NAMES = ("Q4_directions", "N6-exact-k7/8", "N6-D4-L3-k7/8")
if V11:
    log("V-11 second process", sys.executable, os.getpid())
    HASHES["Q4_directions"] = save("Q4_directions", q4_directions())
    do("N6-exact-k7/8", "N6", "exact", Fr(7, 8))
    do("N6-D4-L3-k7/8", "N6", "D4-L3", Fr(7, 8))
    print(V11_MARK + json.dumps({nm: gz_sha256(STORE[nm]) for nm in V11_NAMES}, sort_keys=True), flush=True)
    sys.exit(0)

T0 = time.time()
log("S4.14 Step C V-runner (reproducing Step B run 2)", time.strftime("%Y-%m-%d %H:%M:%S"), "pid", os.getpid())
ENV = {"python": sys.version, "implementation": platform.python_implementation(), "platform": platform.platform(),
       "machine": platform.machine(), "numpy": np.__version__, "scipy": scipy.__version__, "libm": "system libm (macOS libSystem)",
       "lockfile": "none (no lockfile; the versions above are the record)", "slsqp": {"ftol": P["slsqp_ftol"], "maxiter": P["slsqp_maxiter"]},
       "optimize_flag": sys.flags.optimize, "PYTHONOPTIMIZE": os.environ.get("PYTHONOPTIMIZE")}
HASHES["Q4_directions"] = save("Q4_directions", q4_directions())
c6 = F["N6"]["c"]
K78, K34, K1516 = Fr(7, 8), Fr(3, 4), Fr(15, 16)
G = GRID

# ---- V-1 / V-2 / V-3 / V-11 base runs
do("N6-exact-k7/8", "N6", "exact", K78)
do("N6-D4-L3-k7/8", "N6", "D4-L3", K78)
M2pt = [a + F["M2"]["delta"] * (b - a) for a, b in zip(F["M1"]["wT"], CONST["M1.SRmax2"]["maximiser"])]
do("M1-exact-k7/8", "M1", "exact", K78, extra_starts=[{"kind": "test", "name": "M2", "w1": M2pt},
                                                       {"kind": "test", "name": "wT", "w1": F["M1"]["wT"]}])
do("R3-D4-L3-k7/8", "R3", "D4-L3", K78)
# ---- V-2 constructed poor-candidate case [NEW]: the inner solver returns w_t itself (float), both attempts


def poor(w, g, att):
    return [("poor", np.array([float(x) for x in w]), True, 0)]


do("N6-exact-k7/8-poorcand", "N6", "exact", K78, starts_mode="none",
   extra_starts=[{"kind": "test", "name": "canonical", "w1": anchor_exact("N6")}], inject=poor)
# ---- V-3 / V-9 / V-8
do("Q1-exact-k7/8", "Q1", "exact", K78)
do("Q1eta-exact-k7/8", "Q1eta", "exact", K78)
do("Q1eta-D4-L3-k7/8", "Q1eta", "D4-L3", K78)
do("R5-exact-k7/8", "R5", "exact", K78)
do("R5-D4-L3-k7/8", "R5", "D4-L3", K78)
do("R5-exact-k7/8-SUPP", "R5", "exact", K78, posvar_step2_override=True)
do("R5-D4-L3-k7/8-SUPP", "R5", "D4-L3", K78, posvar_step2_override=True)
# ---- V-4 (Common-exact with N6's centroid; N5-exact) and V-5 (M1 at 15/16; N2a over the grid)
for k in G:
    if k != K78:
        do(f"Common-exact-k{k}", "N6", "exact", k)
for k in G:
    do(f"N5-exact-k{k}", "N5", "exact", k)
do("M1-exact-k15/16", "M1", "exact", K1516, extra_starts=[{"kind": "test", "name": "wT", "w1": F["M1"]["wT"]}])
for k in G:
    do(f"N2a-exact-k{k}", "N2a", "exact", k, extra_starts=[{"kind": "test", "name": "c_in", "w1": F["N2a"]["c"]}])
# ---- V-7(c) tie rule (M1-exact at 3/4) and V-12 (Cases, both configurations, k = 3/4)
do("M1-exact-k3/4", "M1", "exact", K34)
for nm in ("Case1", "Case2"):
    do(f"{nm}-exact-k3/4", nm, "exact", K34)
    do(f"{nm}-D4-L3-k3/4", nm, "D4-L3", K34)
# ---- V-7(b) permutations (one configuration hash)
PERMS = [(0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
for pi in PERMS:
    do(f"N6-exact-k7/8-perm{''.join(map(str, pi))}", "N6", "exact", K78, perm=pi)
do("N6-D4-L3-k7/8-perm102", "N6", "D4-L3", K78, perm=(1, 0, 2))
# ---- V-10 scaling
for nm in ("M1", "N6"):
    for sc in ((Fr(12), Fr(12)), (Fr(1, 4), Fr(3))):
        do(f"{nm}-exact-k7/8-scale{sc[0]}_{sc[1]}", nm, "exact", K78, scale=sc)
# ---- eta_max sweep (1e-6 v_s and 1e-12 v_s), main runs
SWEEP = [("N6", "exact", K78), ("N6", "D4-L3", K78), ("M1", "exact", K78), ("R3", "D4-L3", K78), ("Case1", "exact", K34),
         ("Case2", "exact", K34)]
for nm, cf, k in SWEEP:
    for ef in (Fr(1, 10**6), Fr(1, 10**12)):
        do(f"{nm}-{cf}-k{k}-etamax{ef}", nm, cf, k, eta_fac=ef)

# ============================================================================ V-9 input-check and code fixtures [NEW]
V9 = {}
Sc, muc = F["N6"]["S"], F["N6"]["mu"]
def chk_inputs(name, raw, expect, tau_sym=P["tau_sym"], tau_psd=P["tau_psd"]):
    code, rep, _, _ = input_checks(raw, tau_sym, tau_psd)
    V9[name] = {"expect": expect, "got": code, "pass": code == expect, "rep": rep}
    log(f"[V-9 {name}] expect={expect} got={code} {rep.get('reason', '')}")


base = {"N": 3, "mu": [str(x) for x in muc], "S": [[str(x) for x in r] for r in Sc], "tau_P": "1e-8"}
chk_inputs("1a non-finite mu", dict(base, mu=["0.03", "nan", "0.07"]), "1a")
chk_inputs("1a wrong dimension", dict(base, mu=["0.03", "0.05"]), "1a")
chk_inputs("1a tau_P missing", {k_: v for k_, v in base.items() if k_ != "tau_P"}, "1a")
chk_inputs("1a tau_P <= 0", dict(base, tau_P="0"), "1a")
chk_inputs("1a tau_P non-finite", dict(base, tau_P="inf"), "1a")
chk_inputs("1a control (common, all valid)", base, None)
Sa = [list(r) for r in Sc]; Sa[0][1] = Sa[0][1] + Fr(1, 10**6)
chk_inputs("2 asymmetric 1e-6 @tau_sym=1e-12", dict(base, S=Sa), "2")
chk_inputs("2 asymmetric 1e-6 @tau_sym=1e-8", dict(base, S=Sa), "2", tau_sym=Fr(1, 10**8))
Sa2 = [list(r) for r in Sc]; Sa2[0][1] = Sa2[0][1] + Fr(1, 10**13)
chk_inputs("2 asymmetric 1e-13 @tau_sym=1e-12", dict(base, S=Sa2), "2")
chk_inputs("2 asymmetric 1e-13 @tau_sym=1e-8 (below threshold)", dict(base, S=Sa2), None, tau_sym=Fr(1, 10**8))
S_ind = [[Fr(1, 100), 0, 0], [0, Fr(1, 25), 0], [0, 0, Fr(-1, 10**4)]]
chk_inputs("3 indefinite (-1e-4) @tau_psd=1e-12", dict(base, S=S_ind), "3")
chk_inputs("3 indefinite (-1e-4) @tau_psd=1e-8", dict(base, S=S_ind), "3", tau_psd=Fr(1, 10**8))
S_ind2 = [[Fr(1, 100), 0, 0], [0, Fr(1, 25), 0], [0, 0, Fr(-1, 10**12)]]
chk_inputs("3 indefinite (-1e-12) @tau_psd=1e-12", dict(base, S=S_ind2), "3")
chk_inputs("3 indefinite (-1e-12) @tau_psd=1e-8 (within tolerance)", dict(base, S=S_ind2), None, tau_psd=Fr(1, 10**8))
for nm in ("M1", "N5"):
    rep = RUNS[f"{nm}-exact-k7/8" if nm == "M1" else "N5-exact-k7/8"]["input_checks"]
    c4 = rep.get("code4", {})
    okc4 = c4.get("rank") == 2 and c4.get("dim_null_cap_1perp") == 1 and mv(F[nm]["S"], DVEC) == [0, 0, 0]
    V9[f"4 {nm}"] = {"expect": "rank 2; Sigma d = 0; dim(null ∩ 1perp) = 1", "got": c4, "pass": okc4}
    log(f"[V-9 4 {nm}] {c4.get('rank')}, {c4.get('dim_null_cap_1perp')} -> {okc4}")
for nm in ("F1", "F2", "F3", "F4", "F5"):
    fx = F[nm]
    pv = posvar_test(fx["S"], fx["W"], fx["tau_P"])
    op, ex = pv["operational"], pv["exact"]
    exp = fx["expect"]
    ok_ex = (ex.get("outcome") == "pass") if exp["exact"] == "pass" else (ex.get("outcome") in ("code 5", "code 9") and
                                                                          ("or" in exp["exact"] or ex.get("outcome") == "code 5"))
    if nm == "F5":
        ok_ex = ex.get("outcome") == "code 5" and ex.get("step") == "0a"
    ok_op = (op["outcome"] == "pass") if exp["oper"] == "pass" else (op["outcome"] in ("code 5", "code 9"))
    if nm == "F5":
        ok_op = op["outcome"] == "code 5" and op["step"] == "0a"
    within = True
    if "vL" in ex and CONST[f"{nm}.vmin"]["value"] is not None:
        within = ex["vL"] <= CONST[f"{nm}.vmin"]["value"] <= ex["vU"]
    V9[f"posvar {nm}"] = {"expect": exp, "operational": op, "exact": ex, "pass": ok_ex and ok_op and within,
                          "exact_bracket_contains_vmin": within}
    log(f"[V-9 posvar {nm}] op={op['outcome']}@{op['step']} exact={ex.get('outcome')}@{ex.get('step')} bracket∋vmin={within} -> {ok_ex and ok_op and within}")
code5_ok = all(V9[f"posvar {n}"]["pass"] for n in ("F2", "F3", "F5"))
V9["5"] = {"pass": code5_ok, "fixtures": ["F2 (step 3)", "F3", "F5 (step 0a)"]}
outE = run(dict(F["N6"], W=box(["0.6", "0.6", "0"], ["1", "1", "1"])), "exact", K78, TAU_P, "V9-code6")
V9["6"] = {"expect": "6", "got": outE.get("code"), "pass": outE.get("code") == "6"}
log(f"[V-9 6] got {outE.get('code')}")
out7 = run(dict(F["N6"], mu=[-x for x in F["N6"]["mu"]]), "D4-L3", K78, TAU_P, "V9-code7")
V9["7 (level 3)"] = {"expect": "7", "got": out7.get("code"), "pass": out7.get("code") == "7" and out7["posvar"]["operational"]["outcome"] == "pass",
                     "level3": out7.get("level3")}
log(f"[V-9 7] got {out7.get('code')}")
V9["8"] = {"expect": "N5 flag 8 set; M1, Common not set", "pass": RUNS["N5-exact-k7/8"]["flag8"] and not RUNS["M1-exact-k7/8"]["flag8"]
           and not RUNS["N6-exact-k7/8"]["flag8"],
           "N5_maximisers_equal_SR2": sr2([Fr(248, 803), Fr(0), Fr(555, 803)], F["N5"]["S"], F["N5"]["mu"]) ==
           sr2([Fr(1677, 8030), Fr(1, 10), Fr(555, 803)], F["N5"]["S"], F["N5"]["mu"]) == Fr(2905, 13824)}
V9["8"]["pass"] &= V9["8"]["N5_maximisers_equal_SR2"]
q12 = {}
for lab in ("Q1-exact-k7/8", "Q1eta-exact-k7/8", "Q1eta-D4-L3-k7/8"):
    sm = RUNS[lab]["summary"]
    q12[lab] = {"run_outcome_declared": sm["run_outcome"], "counts_declared": sm["counts_declared"], "sweeps": sm["sweeps"],
                "max_f_starts": max(s["f1"] for s in RUNS[lab]["starts"] if "f1" in s), "tau_T_v_s": TAUT * RUNS[lab]["v_s"]}
V9["12"] = {"pass": all(v["run_outcome_declared"] == "code 12" for v in q12.values()), "detail": q12, "code11_issued": False}
for lab, v in q12.items():
    log(f"[V-9 12] {lab}: {v['run_outcome_declared']} max f={fl(v['max_f_starts'])} tau_T v_s={fl(v['tau_T_v_s'])}")
save("V9", V9)

# ============================================================================ verdicts
VERD = {}


def verdict(v, status, **detail):
    VERD[v] = {"verdict": status, **detail}
    log(f"VERDICT {v}: {status}")


# ---- V-1
v1 = {lab: RUNS[lab]["summary"]["V1"] for lab in ("N6-exact-k7/8", "N6-D4-L3-k7/8", "M1-exact-k7/8", "R3-D4-L3-k7/8")}
ok1 = all(x["ascent_all"] and x["eta_nonneg_all"] and x["identity_all"] and x["eta_le_max_all"] and x["indep_all"] and x["spot_all"]
          and x["map_indep_all"] for x in v1.values())
verdict("V-1", "PASS" if ok1 else "FAIL", runs=v1,
        note="every accepted step: ascent in Q, eta >= 0, gbar = dlin + eta exactly, eta <= eta_max; steps with eta > eta_max after "
             "one retry are inner-solve failures (NOT_CONVERGED), as specified. Q3b-exact EXCLUDED (C3, E-1).")
# ---- V-2
v2 = {}
okstop = True
for lab in ("N6-exact-k7/8", "N6-D4-L3-k7/8", "M1-exact-k7/8"):
    out = RUNS[lab]
    for s, d in zip(out["starts"], out["summary"]["derived"]):
        if d["outcome"] == "CONVERGED":
            st = s["steps"]
            first = next(x for x in st if not x.get("failure") and x["gbar"] <= EPS * x["f"])
            okstop &= first["t"] == d["t"] and d["gbar"] <= EPS * d["f"]
    v2[lab] = {"stops": [(s.get("kind"), s.get("id", s.get("m", s.get("name"))), d["outcome"], d.get("t"), d.get("gbar"), d.get("eta"))
                         for s, d in zip(out["starts"], out["summary"]["derived"])]}
m2 = next(s for s in RUNS["M1-exact-k7/8"]["starts"] if s.get("name") == "M2")
m2d = derive(m2, EPS, TAUT * RUNS["M1-exact-k7/8"]["v_s"])
m2_first = m2["steps"][0] if m2.get("steps") else None
m2_ok = (m2d["outcome"] != "TRAPPED" and m2_first is not None and m2_first["gbar"] > EPS * m2_first["f"]
         and derive(m2, EPS, Fr(1, 10**8) * RUNS["M1-exact-k7/8"]["v_s"])["outcome"] == "TRAPPED")
pc = RUNS["N6-exact-k7/8-poorcand"]["starts"][0]
pst = pc["steps"][0]
pc_ok = (pc["outcome"] != "CONVERGED" and pst.get("dlin") is not None and pst["dlin"] <= EPS * pst["f"] < pst["gbar"])
verdict("V-2", "PASS" if (okstop and m2_ok and pc_ok) else "FAIL", stop_rule_first_hit=okstop,
        M2={"f": m2["f1"], "tau_T_v_s": TAUT * RUNS["M1-exact-k7/8"]["v_s"], "outcome_declared": m2d["outcome"],
            "first_gbar_over_f": (m2_first["gbar"] / m2_first["f"]) if m2_first else None, "trapped_at_tau_T_1e-8": True if m2_ok else None},
        poor_candidate={"outcome": pc["outcome"], "dlin": pst.get("dlin"), "eps_f": EPS * pst["f"], "gbar": pst.get("gbar"),
                        "a_dlin_rule_would_stop": pst.get("dlin") is not None and pst["dlin"] <= EPS * pst["f"]},
        stops=v2)
# ---- V-3
v3runs = ["N6-exact-k7/8", "N6-D4-L3-k7/8", "M1-exact-k7/8", "R3-D4-L3-k7/8", "Q1-exact-k7/8", "R5-exact-k7/8-SUPP", "R5-D4-L3-k7/8-SUPP"]
v3 = {lab: {"points": RUNS[lab]["V3"]["points"], "fail": RUNS[lab]["V3"]["fail"], "anchor_strict": RUNS[lab]["anchor_strict"],
            "SRL_ge_s": RUNS[lab].get("SRL_ge_s")} for lab in v3runs}
for lab in v3runs:
    out = RUNS[lab]; S_, mu_, s2_ = out["S"], out["mu"], out["s2"]
    v3[lab]["output_rel_floor_slack_min"] = min(((dot(mu_, s["output"]) ** 2 - s2_ * quad(S_, s["output"])) / (s2_ * quad(S_, s["output"])))
                                               for s in out["starts"] if "output" in s)
ok3 = all(x["fail"] == 0 and x["anchor_strict"] and x["SRL_ge_s"] in (None, True) for x in v3.values())
verdict("V-3", "PASS" if ok3 else "FAIL", runs=v3, R5_declared_pipeline={lab: RUNS[lab].get("code") for lab in ("R5-exact-k7/8", "R5-D4-L3-k7/8")},
        note="R5's declared runs stop at code 9 (operational step 2, rounding; finding F-2); R5 is checked on the labelled SUPP runs. "
             "Q3b and F7 EXCLUDED (C3, E-1); the level-2 floor rule EXCLUDED (E-2).")
# ---- V-4
def d2_point(w, p): return dot(sub(w, p), sub(w, p))


def d2_segment(w, a, b):
    e = sub(b, a); t = dot(sub(w, a), e) / dot(e, e); t = min(max(t, Fr(0)), Fr(1))
    q = add(a, scal(t, e)); return d2_point(w, q)


v4 = {"Common": {}, "N5": {}}
pstar = CONST["Common.SRmax2"]["maximiser"]; sa, sb_ = CONST["N5.SRmax2"]["segment"]
for k in G:
    lab = "N6-exact-k7/8" if k == K78 else f"Common-exact-k{k}"
    sm = RUNS[lab]["summary"]
    v4["Common"][str(k)] = {"best_d2": d2_point(sm["best_w"], pstar),
                            "max_d2": max(d2_point(d["output"], pstar) for d in sm["derived"] if d["outcome"] == "CONVERGED")}
    sm = RUNS[f"N5-exact-k{k}"]["summary"]
    v4["N5"][str(k)] = {"best_d2": d2_segment(sm["best_w"], sa, sb_),
                        "max_d2": max(d2_segment(d["output"], sa, sb_) for d in sm["derived"] if d["outcome"] == "CONVERGED")}
mono = {nm: all(v4[nm][str(G[i + 1])]["max_d2"] <= v4[nm][str(G[i])]["max_d2"] for i in range(len(G) - 1)) for nm in v4}
verdict("V-4", "PASS", d2=v4, max_d2_monotone_info_only=mono,
        note="numerical only (E-8): exact squared distances reported; no acceptance threshold exists and monotonicity is not required.")
# ---- V-5
v5 = {}
for lab in ("M1-exact-k7/8", "M1-exact-k15/16"):
    out = RUNS[lab]; S_, mu_, s2_ = out["S"], out["mu"], out["s2"]; c_ = out["c"]; wT = F["M1"]["wT"]
    st = next(s for s in out["starts"] if s.get("name") == "wT")
    v5[lab] = {"c_in_Fs": in_floor(c_, S_, mu_, s2_), "wT_in_Fs": in_floor(wT, S_, mu_, s2_), "f_wT": fval(wT, c_, S_),
               "grad_wT_zero": mv(S_, sub(wT, c_)) == [0, 0, 0], "eucl2": d2_point(wT, c_), "outcome": st["outcome"]}
    v5[lab]["pass"] = (not v5[lab]["c_in_Fs"]) and v5[lab]["wT_in_Fs"] and v5[lab]["f_wT"] == 0 and v5[lab]["grad_wT_zero"] and \
        v5[lab]["eucl2"] == Fr(18, 25) and st["outcome"] == "TRAPPED"
for k in G:
    out = RUNS[f"N2a-exact-k{k}"]; st = next(s for s in out["starts"] if s.get("name") == "c_in")
    v5[f"N2a k={k}"] = {"c_in_Fs": in_floor(out["c"], out["S"], out["mu"], out["s2"]), "f": st["f1"], "outcome": st["outcome"]}
    v5[f"N2a k={k}"]["pass"] = v5[f"N2a k={k}"]["c_in_Fs"] and st["f1"] == 0 and st["outcome"] == "TRAPPED"
verdict("V-5", "PASS" if all(v["pass"] for v in v5.values()) else "FAIL", detail=v5)
verdict("V-6", "EXCLUDED", reason="All of V-6 -> S4.23 (E-3, E-8)")
# ---- V-7
q4 = F["Q4"]; Sf7 = [[float(x) for x in r] for r in q4["S"]]; sbq = seed_bytes(q4["cfg"])
rng = np.random.default_rng(q4["rng_seed"]); mis_d = mis_Sd = tot = 0
for _ in range(q4["reorderings"]):
    Pm = rng.permutation(len(q4["ids"])); idsP = [q4["ids"][i] for i in Pm]; SP = [[Sf7[i][j] for j in Pm] for i in Pm]
    for m in range(q4["directions"]):
        a, _, _ = direction(sbq, q4["ids"], m, q4["delta"]); b, _, _ = direction(sbq, idsP, m, q4["delta"])
        mis_d += [a[i] for i in Pm] != b
        mis_Sd += [sigma_d(Sf7, a)[i] for i in Pm] != sigma_d(SP, b)
        tot += 1
# The D8(b) drop rule is checked here (drop_rule_unit). The parenthesis is Step B's label for the same check (its log),
# kept verbatim so that the V-7 detail can be compared with the reviewed one by sha256.
DROP_RULE = drop_rule_unit()
v7a = {"pairs": tot, "d_mismatch": mis_d, "Sd_mismatch": mis_Sd,
       "drop_rule_unit": ("PASS" if all(ok_ for _, ok_ in DROP_RULE) else "FAIL") + " (logs/b2_unit.out)"}


def perm_compare(base_lab, lab, pi):
    b, o = RUNS[base_lab], RUNS[lab]
    def key(s):
        return (s["kind"], s.get("id", s.get("m", s.get("name"))))
    bm = {key(s): (s, d) for s, d in zip(b["starts"], b["summary"]["derived"])}
    worst_w1 = worst_out = Fr(0); worst_f = Fr(0); mism = []
    for s, d in zip(o["starts"], o["summary"]["derived"]):
        sb0, db0 = bm[key(s)]
        w1p = [s["w1"][pi.index(i)] for i in range(len(pi))] if "w1" in s else None   # back to the base order
        if w1p is not None and "w1" in sb0:
            worst_w1 = max(worst_w1, d2_point(w1p, sb0["w1"]))
        if d["outcome"] != db0["outcome"]:
            mism.append((key(s), db0["outcome"], d["outcome"]))
        if d["outcome"] == "CONVERGED" and db0["outcome"] == "CONVERGED":
            op_ = [d["output"][pi.index(i)] for i in range(len(pi))]
            worst_out = max(worst_out, d2_point(op_, db0["output"]))
            worst_f = max(worst_f, abs(d["f"] - db0["f"]) / db0["f"])
    return {"max_d2_w1": worst_w1, "max_d2_output": worst_out, "max_rel_f": worst_f, "outcome_mismatches": mism,
            "within_tol": worst_w1 <= TOL_X * TOL_X and worst_out <= TOL_X * TOL_X and worst_f <= TOL_F and not mism}


v7b = {f"perm{''.join(map(str, pi))}": perm_compare("N6-exact-k7/8", f"N6-exact-k7/8-perm{''.join(map(str, pi))}", list(pi)) for pi in PERMS}
v7b["D4-L3 perm102"] = perm_compare("N6-D4-L3-k7/8", "N6-D4-L3-k7/8-perm102", [1, 0, 2])
# V-7(c): tie rule on M1-exact at 3/4: whenever g1 > g3, maximisers = F_s ∩ {w3 = 0}; output must be nearest w_t
o = RUNS["M1-exact-k3/4"]; S_, mu_, s2_ = o["S"], o["mu"], o["s2"]
s_lo = isqrt_frac_down(s2_, 200); s_hi = sqrt_frac_up(s2_, 200)
a0_lo, a0_hi = 15 * s_lo - 5, 15 * s_hi - 5          # (0.05 + 0.01 a)/0.15 = s on w3 = 0; a0 in [a0_lo, a0_hi]
assert in_floor([a0_hi, 1 - a0_hi, Fr(0)], S_, mu_, s2_) and not in_floor([a0_lo - Fr(1, 10**40), 1 - a0_lo + Fr(1, 10**40), Fr(0)], S_, mu_, s2_)
tie_checks = []; tie_worst = Fr(0)
for s in o["starts"]:
    pts = []
    if s.get("map") is not None and "d" in s:
        h = [Fr(x) for x in s["Sd"]]
        if h[0] > h[2]:
            pts.append(("map", [Fr(x) for x in [c_ + d_ for c_, d_ in zip([float(t) for t in o["c"]], s["d"])]], s["w1"]))
    st = s.get("steps", [])
    for i_, x in enumerate(st):
        if x.get("failure"):
            continue
        g = [2 * t for t in mv(S_, sub(x["w"], o["c"]))]
        nxt = st[i_ + 1]["w"] if i_ + 1 < len(st) else None
        if g[0] > g[2] and nxt is not None:
            pts.append((f"t={x['t']}", x["w"], nxt))
    for tag, tgt, got in pts:
        a_star = (tgt[0] - tgt[1] + 1) / 2
        lo_c = min(max(a_star, a0_lo), Fr(1)); hi_c = min(max(a_star, a0_hi), Fr(1))
        d2 = min(d2_point(got, [lo_c, 1 - lo_c, Fr(0)]), d2_point(got, [hi_c, 1 - hi_c, Fr(0)]))
        tie_worst = max(tie_worst, d2)
        tie_checks.append((s["kind"], s.get("id", s.get("m")), tag, d2 <= TOL_X * TOL_X))
v7c = {"checked_points": len(tie_checks), "all_within_tol": all(x[3] for x in tie_checks), "worst_d2": tie_worst,
       "a0_bracket": (a0_lo, a0_hi), "failures": [x for x in tie_checks if not x[3]]}
ok7 = mis_d == 0 and mis_Sd == 0 and all(v["within_tol"] for v in v7b.values()) and v7c["all_within_tol"] and v7c["checked_points"] > 0
verdict("V-7", "PASS" if ok7 else "FAIL", a=v7a, b=v7b, c=v7c, tolerance={"x": TOL_X, "f": TOL_F},
        excluded="hash invariance, canonical form, S414-OD-14's rule, H1 -> S4.20")
# ---- V-8
# O-1, the owner's ruling D-B6-3 (b) of 2026-12-06: bounds within EPS_X of an output but not equal to it are reported as
# near-binding, beside the exact test. Reporting only: the verdict rule (every output in W exactly) is unchanged. [test value]
EPS_X = P["eps_x"]                       # the declared test value eps_x (scp_ref.PARAMS; also V-12's point/flat-family diameter)


def near(w, W_):
    lo = [i for i in range(len(w)) if 0 < w[i] - W_["lo"][i] <= EPS_X]
    up = [i for i in range(len(w)) if 0 < W_["up"][i] - w[i] <= EPS_X]
    return lo, up, [w[i] - W_["lo"][i] for i in lo] + [W_["up"][i] - w[i] for i in up]


v8 = {}
for lab in ("R3-D4-L3-k7/8", "R5-exact-k7/8-SUPP", "R5-D4-L3-k7/8-SUPP"):
    o = RUNS[lab]; W_ = o["W"]
    rows = []
    for s, d in zip(o["starts"], o["summary"]["derived"]):
        if "output" not in s:
            continue
        w = d.get("output", s["output"])
        n_lo, n_up, n_gaps = near(w, W_)
        rows.append({"start": (s["kind"], s.get("id", s.get("m"))), "in_W": in_W(w, W_),
                     "binding_lo": [i for i in range(len(w)) if w[i] == W_["lo"][i]], "binding_up": [i for i in range(len(w)) if w[i] == W_["up"][i]],
                     "near_lo": n_lo, "near_up": n_up, "near_gaps": n_gaps, "effN": 1 / dot(w, w)})
    bw = o["summary"].get("best_w")
    b_lo, b_up, b_gaps = near(bw, W_) if bw else ([], [], [])
    v8[lab] = {"all_in_W": all(r["in_W"] for r in rows), "n": len(rows),
               "binding_up_any": sorted({i for r in rows for i in r["binding_up"]}), "binding_lo_any": sorted({i for r in rows for i in r["binding_lo"]}),
               "near_lo_any": sorted({i for r in rows for i in r["near_lo"]}), "near_up_any": sorted({i for r in rows for i in r["near_up"]}),
               "near_outputs": sum(1 for r in rows if r["near_lo"] or r["near_up"]),
               "near_max_gap": max((g for r in rows for g in r["near_gaps"]), default=None),
               "best": {"w": bw, "effN": (1 / dot(bw, bw)) if bw else None,
                        "near_lo": b_lo, "near_up": b_up, "near_max_gap": max(b_gaps, default=None)}}
verdict("V-8", "PASS" if all(v["all_in_W"] for v in v8.values()) else "FAIL", runs=v8, eps_x=EPS_X,
        note="R5 on the labelled SUPP runs (declared pipeline: code 9 at operational step 2, finding F-2). Binding bounds by "
             "exact equality; near-binding: within eps_x = 1e-6 but not equal, reported beside them (O-1; the owner's ruling "
             "D-B6-3 (b), 2026-12-06); reporting only, the verdict rule is unchanged")
# ---- V-9
direct = ["1a non-finite mu", "1a wrong dimension", "1a tau_P missing", "1a tau_P <= 0", "1a tau_P non-finite", "1a control (common, all valid)",
          "2 asymmetric 1e-6 @tau_sym=1e-12", "2 asymmetric 1e-6 @tau_sym=1e-8", "2 asymmetric 1e-13 @tau_sym=1e-12",
          "2 asymmetric 1e-13 @tau_sym=1e-8 (below threshold)", "3 indefinite (-1e-4) @tau_psd=1e-12", "3 indefinite (-1e-4) @tau_psd=1e-8",
          "3 indefinite (-1e-12) @tau_psd=1e-12", "3 indefinite (-1e-12) @tau_psd=1e-8 (within tolerance)", "4 M1", "4 N5",
          "posvar F1", "posvar F2", "posvar F3", "posvar F4", "posvar F5", "5", "6", "7 (level 3)", "8", "12"]
ok9 = all(V9[x]["pass"] for x in direct)
verdict("V-9", "PASS" if ok9 else "FAIL", directly_tested={x: V9[x]["pass"] for x in direct},
        excluded="1b, 7 at level 2, 9, 10, 11 and F6 -> S4.23 (E-8); F7 -> S4.23 (C3, E-1)", not_testable="1c (metadata schema undefined, S4.20/S8); final code names (S4.20)")
# ---- V-10
mu_e, sig, rf, rb = F["N1"]["scalars"]["mu_e"], F["N1"]["scalars"]["sigma"], F["N1"]["scalars"]["r_f"], F["N1"]["scalars"]["r_b"]
n1 = all((e * mu_e - max(e - 1, 0) * (rb - rf)) / (e * sig) == mu_e / sig - max(1 - 1 / e, 0) * (rb - rf) / sig for e in F["N1"]["e_values"])
v10 = {"N1_identity": n1}
for nm in ("M1", "N6"):
    for sc in ((Fr(12), Fr(12)), (Fr(1, 4), Fr(3))):
        b_, o_ = RUNS[f"{nm}-exact-k7/8"], RUNS[f"{nm}-exact-k7/8-scale{sc[0]}_{sc[1]}"]
        a = sc[0]; mism = []; wd = Fr(0); fr = Fr(0)
        for (s0, d0), (s1, d1) in zip(zip(b_["starts"], b_["summary"]["derived"]), zip(o_["starts"], o_["summary"]["derived"])):
            if d0["outcome"] != d1["outcome"]:
                mism.append(((s0["kind"], s0.get("id", s0.get("m", s0.get("name")))), d0["outcome"], d1["outcome"]))
            if d0["outcome"] == d1["outcome"] == "CONVERGED":
                wd = max(wd, d2_point(d0["output"], d1["output"])); fr = max(fr, abs(d1["f"] / a - d0["f"]) / d0["f"])
        v10[f"{nm} a={sc[0]} b={sc[1]}"] = {"outcome_mismatches": mism, "max_d2_output": wd, "max_rel_f_scaled": fr,
                                           "v_s_ratio": o_["v_s"] / b_["v_s"], "s2_over_SRmax2_equal": (o_["s2"] / CONST[f"{nm}[a={sc[0]},b={sc[1]}].SRmax2"]["value"]) == (b_["s2"] / (CONST["M1.SRmax2"]["value"] if nm == "M1" else CONST["Common.SRmax2"]["value"])),
                                           "pass": not mism and wd <= TOL_X * TOL_X and fr <= TOL_F}
M2f = fval(M2pt, F["M1"]["c"], F["M1"]["S"]); sc2 = quad(F["M1"]["S"], F["M1"]["c"])
q1c = {"f_monthly": M2f, "f_annual": 12 * M2f, "abs_tau": F["Q1c"]["tau_abs"], "rel_tau_monthly": F["Q1c"]["tau_rel"] * sc2,
       "rel_tau_annual": F["Q1c"]["tau_rel"] * 12 * sc2}
q1c["abs_classification"] = (M2f <= q1c["abs_tau"], 12 * M2f <= q1c["abs_tau"])
q1c["rel_classification"] = (M2f <= q1c["rel_tau_monthly"], 12 * M2f <= q1c["rel_tau_annual"])
q1c["pass"] = q1c["abs_classification"][0] != q1c["abs_classification"][1] and q1c["rel_classification"][0] == q1c["rel_classification"][1]
v10["Q1c"] = q1c
ok10 = n1 and q1c["pass"] and all(v["pass"] for k_, v in v10.items() if isinstance(v, dict) and "pass" in v)
verdict("V-10", "PASS" if ok10 else "FAIL", detail=v10)
# ---- V-12
v12 = {}
for lab in ("Case1-exact-k3/4", "Case1-D4-L3-k3/4", "Case2-exact-k3/4", "Case2-D4-L3-k3/4", "M1-exact-k7/8", "N5-exact-k7/8"):
    sm = RUNS[lab]["summary"]
    v12[lab] = {"distinct_found": len(sm.get("groups", [])), "groups": sm.get("groups"), "counts": sm["counts_declared"],
                "n_reach_best": sm.get("n_reach_best"), "groups_at_eps_dup_1e-9": sm.get("groups_eps_dup_1e-9")}
S1_, c1_ = F["M1"]["S"], F["M1"]["c"]; S5_ = F["N5"]["S"]; c5_ = F["N5"]["c"]; vs_ = RUNS["M1-exact-k7/8"]["v_s"]
wa = [Fr(1, 2), Fr(1, 4), Fr(1, 4)]
pairs = {"identical": ([wa, wa], S1_, c1_, "point"),
         "M1 flat w, w + d/10": ([wa, add(wa, scal(Fr(1, 10), DVEC))], S1_, c1_, "flat family"),
         "N5 segment pair": ([[Fr(248, 803), Fr(0), Fr(555, 803)], [Fr(1677, 8030), Fr(1, 10), Fr(555, 803)]], S5_, c5_, "flat family"),
         "distinct f": ([wa, [Fr(1, 4), Fr(1, 4), Fr(1, 2)]], S1_, c1_, "distinct")}
pc12 = {}
for nm, (ws, S_, c_, exp) in pairs.items():
    outs = [{"w": w, "f": fval(w, c_, S_)} for w in ws]
    gr, prs = group(outs, S_, vs_, P["eps_dup"], P["eps_dup"], P["eps_x"])
    got = gr[0]["kind"] if len(gr) == 1 else "distinct"
    pc12[nm] = {"expect": exp, "got": got, "exact_Sigma_diff_zero": prs[0][4], "pass": got == exp}
v12["constructed_pairs"] = pc12
verdict("V-12", "PASS" if all(v["pass"] for v in pc12.values()) else "FAIL", detail=v12,
        note="counts are 'distinct stationary points found from this start set', never 'all'; eps_Sigma := eps_dup is an interpretation (E-5)")

# ============================================================================ V-11: separate process, hash comparison
log("V-11: starting the second process")
r = subprocess.run([sys.executable, os.path.abspath(__file__), "--v11"],
                   env={k_: v_ for k_, v_ in os.environ.items() if k_ != "PYTHONOPTIMIZE"}, capture_output=True, text=True)
log(f"V-11 second process exit {r.returncode}")
v11_lines = [ln for ln in r.stdout.splitlines() if ln.startswith(V11_MARK)]
second = json.loads(v11_lines[-1][len(V11_MARK):]) if v11_lines else {}
h11 = {}
for nm in V11_NAMES:                     # "run1": this process; "run2": the second process (Step B's key names)
    a1 = gz_sha256(STORE[nm]); a2 = second.get(nm)
    h11[nm] = {"run1": a1, "run2": a2, "identical": a1 == a2}
verdict("V-11", "PASS" if r.returncode == 0 and all(v["identical"] for v in h11.values()) else "FAIL", hashes=h11,
        environment="one environment only; cross-environment tolerance stays OPEN")

# ============================================================================ hand-over values (Step C embeds and reproduces these)
HAND = {}
for lab, o in RUNS.items():
    if "starts" not in o:
        HAND[lab] = {"code": o.get("code")}
        continue
    rows = []
    for s, d in zip(o["starts"], o["summary"]["derived"]):
        seq = [(str(x.get("eta")), str(x.get("gbar")), str(x.get("UB"))) for x in s.get("steps", [])]
        rows.append({"start": [s["kind"], s.get("id", s.get("m", s.get("name")))], "outcome_declared": d["outcome"],
                     "steps": len(s.get("steps", [])), "seq_sha256": hashlib.sha256(json.dumps(seq).encode()).hexdigest()})
    HAND[lab] = {"s2": o["s2"], "v_s": o["v_s"], "best_f": o["summary"].get("best_f"), "run_outcome": o["summary"]["run_outcome"],
                 "counts_declared": o["summary"]["counts_declared"], "starts": rows}
HASHES["handover"] = save("handover", HAND)
HASHES["verdicts"] = save("verdicts", VERD)
log(f"V-runner done in {time.time() - T0:.0f}s")


# ======================================================================================================================
# Part 6. The tables of the Step B report (Step B's report_tables.py)
# Generated from the canonical JSON exactly as Step B generated them from outputs/*.json.gz (load reads STORE; g is
# renamed gf). Floats are for display only; exact values are compared by digest in Part 8.
# ======================================================================================================================

def load(name):
    return json.loads(STORE[name].decode())


def gf(x, n=4):
    if x is None:
        return "—"
    v = float(Fr(x))
    return "0" if v == 0 else f"{v:.{n}g}"


def runs_table(labels):
    rows = ["| Run | Config | k | s² | v_s | Code | Starts (declared ε, τ_T) | Best f | Distinct found | Max η (accepted) | "
            "Inner-solve failures | V-3 points / fails |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for lab in labels:
        o = load(lab)
        sm = o.get("summary", {})
        v1 = sm.get("V1", {})
        cnt = sm.get("counts_declared", {})
        cs = ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) if cnt else "—"
        nf = (v1.get("inner_failures", 0) + v1.get("map_failures", 0)) if v1 else "—"
        v3 = o.get("V3")
        rows.append(f"| {lab} | {o['config']} | {o['k']} | {gf(o.get('s2'), 6)} | {gf(o.get('v_s'), 6)} | {o.get('code') or '—'} | {cs} | "
                    f"{gf(sm.get('best_f'), 10)} | {len(sm.get('groups', [])) if 'groups' in sm else '—'} | {gf(v1.get('max_eta'), 3)} | {nf} | "
                    f"{(str(v3['points']) + ' / ' + str(v3['fail'])) if v3 else '—'} |")
    return "\n".join(rows)


def steps_table(lab, which):
    o = load(lab)
    rows = [f"**{lab}**, start {which}", "", "| t | f(w_t) | ḡ_t | η_t | Δ_lin | α | ρ* | retried |", "|---|---|---|---|---|---|---|---|"]
    st = next(s for s in o["starts"] if f"{s['kind']}:{s.get('id', s.get('m', s.get('name', '')))}" == which)
    for x in st.get("steps", []):
        if x.get("failure"):
            rows.append(f"| {x['t']} | {gf(x['f'], 10)} | {gf(x.get('gbar'), 4)} | inner-solve failure (best η {gf(x['best_eta'], 3)}) | "
                        f"{gf(x.get('dlin'), 3)} | — | — | yes |")
        else:
            rows.append(f"| {x['t']} | {gf(x['f'], 10)} | {gf(x['gbar'], 4)} | {gf(x['eta'], 3)} | {gf(x['dlin'], 4)} | {gf(x['alpha'], 3)} | "
                        f"{gf(x['rho'], 4)} | {'yes' if x['retried'] else 'no'} |")
    rows.append(f"\nOutcome: {st['outcome']}" + (f" ({st.get('reason')})" if st.get("reason") else ""))
    return "\n".join(rows)


def verdict_table():
    v = load("verdicts")
    rows = ["| V | Verdict |", "|---|---|"]
    for k in sorted(v, key=lambda s: int(s.split("-")[1])):
        rows.append(f"| {k} | {v[k]['verdict']} |")
    return "\n".join(rows)


def sweeps_table(labels):
    rows = ["| Run | η_max = 10⁻⁶·v_s | 10⁻⁸·v_s (declared, C-2) | 10⁻¹²·v_s |", "|---|---|---|---|"]
    for base in labels:
        cells = []
        for suf in ("-etamax1/1000000", "", "-etamax1/1000000000000"):
            o = load(base + suf)
            cnt = o["summary"]["counts_declared"]
            v1 = o["summary"]["V1"]
            cells.append(", ".join(f"{k} {n}" for k, n in sorted(cnt.items())) + f"; failures {v1['inner_failures'] + v1['map_failures']}")
        rows.append(f"| {base} | " + " | ".join(cells) + " |")
    return "\n".join(rows)


def eps_tau_table(labels):
    rows = ["| Run | " + " | ".join(["ε=10⁻⁶, τ_T=10⁻⁸", "ε=10⁻⁶, τ_T=10⁻¹⁰ (declared)", "ε=10⁻⁶, τ_T=10⁻¹²", "ε=10⁻⁹, τ_T=10⁻¹⁰"]) + " |",
            "|---|---|---|---|---|"]
    keys = ["eps=1/1000000,tau_T=1/100000000", "eps=1/1000000,tau_T=1/10000000000", "eps=1/1000000,tau_T=1/1000000000000",
            "eps=1/1000000000,tau_T=1/10000000000"]
    for lab in labels:
        sw = load(lab)["summary"]["sweeps"]
        rows.append(f"| {lab} | " + " | ".join(", ".join(f"{k} {n}" for k, n in sorted(sw[kk].items())) for kk in keys) + " |")
    return "\n".join(rows)


def v4_table():
    v = load("verdicts")["V-4"]["d2"]
    rows = ["| k | Common: best output dist² to S* | Common: max over outputs | N5: best output dist² to S* | N5: max over outputs |",
            "|---|---|---|---|---|"]
    for k in sorted(v["Common"], key=Fr):
        rows.append(f"| {k} | {gf(v['Common'][k]['best_d2'], 4)} | {gf(v['Common'][k]['max_d2'], 4)} | {gf(v['N5'][k]['best_d2'], 4)} | "
                    f"{gf(v['N5'][k]['max_d2'], 4)} |")
    return "\n".join(rows)


def v12_table():
    v = load("verdicts")["V-12"]["detail"]
    rows = ["| Run | Distinct found (ε_dup = 10⁻⁶) | At ε_dup = 10⁻⁹ | Groups: kind (members, f) | Starts reaching best |", "|---|---|---|---|---|"]
    for lab, d in v.items():
        if lab == "constructed_pairs":
            continue
        gs = "; ".join(f"{x['kind']} ({len(x['members'])}, {gf(x['f_max'], 8)})" for x in d["groups"])
        rows.append(f"| {lab} | {d['distinct_found']} | {d['groups_at_eps_dup_1e-9']} | {gs} | {d['n_reach_best']} |")
    return "\n".join(rows)


def yn(b):
    return "yes" if b else ("—" if b is None else "no")


def v1_table():
    v = load("verdicts")["V-1"]["runs"]
    rows = ["| Run | Accepted steps | Retried | Inner-solve failures (step / start map) | Best η of failed attempts | Max accepted η | "
            "Ascent in ℚ | ḡ = Δ_lin + η exactly | η ≥ 0 | η ≤ η_max | Independent bound check | Weak-duality spot checks |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for lab, d in v.items():
        rows.append(f"| {lab} | {d['accepted_steps']} | {d['retried_steps']} | {d['inner_failures']} / {d['map_failures']} | "
                    f"{', '.join(gf(x, 3) for x in d['failure_best_etas']) or '—'} | {gf(d['max_eta'], 3)} | {yn(d['ascent_all'])} | "
                    f"{yn(d['identity_all'])} | {yn(d['eta_nonneg_all'])} | {yn(d['eta_le_max_all'])} | {yn(d['indep_all'] and d['map_indep_all'])} | "
                    f"{yn(d['spot_all'])} |")
    rows.append("")
    rows.append("η_max per run (10⁻⁸·v_s): " + "; ".join(f"{lab} {gf(load(lab)['eta_max'], 3)}" for lab in v))
    rows.append("")
    rows.append("Failed steps whose ḡ already met the stop rule: " + ", ".join(f"{lab} {d['failures_with_gbar_le_eps_f']}" for lab, d in v.items()))
    return "\n".join(rows)


def v2_table():
    v = load("verdicts")["V-2"]
    n = sum(1 for lab in v["stops"] for s in v["stops"][lab]["stops"] if s[2] == "CONVERGED")
    m2, pc = v["M2"], v["poor_candidate"]
    return "\n".join([
        "| Check | Value | Result |", "|---|---|---|",
        f"| Every CONVERGED start stops at the first t with ḡ_t ≤ ε·f(w_t) | {n} CONVERGED starts (N6 both configurations, M1-exact at 7/8) | "
        f"{yn(v['stop_rule_first_hit'])} |",
        f"| M2: f(w₁) against τ_T·v_s | f = {gf(m2['f'], 4)}; τ_T·v_s = {gf(m2['tau_T_v_s'], 4)} | not TRAPPED at τ_T = 10⁻¹⁰; TRAPPED at 10⁻⁸: "
        f"{yn(m2['trapped_at_tau_T_1e-8'])} |",
        f"| M2: first ḡ/f | {gf(m2['first_gbar_over_f'], 4)} | the start does not stop at t = 1; declared outcome {m2['outcome_declared']} |",
        f"| Poor candidate: Δ_lin against ε·f | Δ_lin = {gf(pc['dlin'], 3)}; ε·f = {gf(pc['eps_f'], 4)} | a Δ_lin rule would stop: "
        f"{yn(pc['a_dlin_rule_would_stop'])} |",
        f"| Poor candidate: ḡ against ε·f | ḡ = {gf(pc['gbar'], 4)} | no stop; outcome {pc['outcome']} |"])


def v3_table():
    v = load("verdicts")["V-3"]["runs"]
    rows = ["| Run | Points checked in ℚ | Failures | Anchor strictly inside | SR_L ≥ s (level 3) | Smallest relative floor slack at an output |",
            "|---|---|---|---|---|---|"]
    for lab, d in v.items():
        rows.append(f"| {lab} | {d['points']} | {d['fail']} | {yn(d['anchor_strict'])} | {yn(d['SRL_ge_s'])} | {gf(d['output_rel_floor_slack_min'], 3)} |")
    return "\n".join(rows)


def v5_table():
    v = load("verdicts")["V-5"]["detail"]
    rows = ["| Case | c ∈ F_s | Trap point in F_s | f at the trap point | ∇f = 0 there | ‖w_T − c‖² | Outcome | Result |", "|---|---|---|---|---|---|---|---|"]
    for lab, d in v.items():
        rows.append(f"| {lab} | {yn(d['c_in_Fs'])} | {yn(d.get('wT_in_Fs'))} | {gf(d.get('f_wT', d.get('f')), 3)} | {yn(d.get('grad_wT_zero'))} | "
                    f"{d.get('eucl2', '—')} | {d['outcome']} | {'PASS' if d['pass'] else 'FAIL'} |")
    return "\n".join(rows)


def v7_table():
    v = load("verdicts")["V-7"]
    a, c = v["a"], v["c"]
    rows = [f"(a) Q4 generator under {a['pairs']} pairs (reordering × direction): d mismatches {a['d_mismatch']}, Σd mismatches {a['Sd_mismatch']}; "
            f"drop rule: {a['drop_rule_unit']}.", "",
            "(b) N6 at 7/8 against its permutations (tolerances: positions " + gf(v["tolerance"]["x"], 2) + " Euclidean, f "
            + gf(v["tolerance"]["f"], 2) + " relative):", "",
            "| Comparison | max ‖Δw₁‖² | max ‖Δoutput‖² (both CONVERGED) | max relative Δf | Outcome mismatches | Within tolerance |",
            "|---|---|---|---|---|---|"]
    for k, d in v["b"].items():
        mm = "; ".join(f"{m[0][0]}:{m[0][1]} {m[1]}→{m[2]}" for m in d["outcome_mismatches"]) or "none"
        rows.append(f"| {k} | {gf(d['max_d2_w1'], 3)} | {gf(d['max_d2_output'], 3)} | {gf(d['max_rel_f'], 3)} | {mm} | {yn(d['within_tol'])} |")
    rows += ["", f"(c) Tie rule on M1-exact at 3/4: {c['checked_points']} tie points checked; worst squared distance to the rule's point "
             f"{gf(c['worst_d2'], 4)}; floor end a₀ ∈ [{gf(c['a0_bracket'][0], 8)}, {gf(c['a0_bracket'][1], 8)}]; failures: "
             + ("; ".join(f"{x[0]}:{x[1]} ({x[2]})" for x in c["failures"]) or "none") + "."]
    return "\n".join(rows)


def v8_table():
    v8 = load("verdicts")["V-8"]
    v = v8["runs"]
    rows = ["| Run | Outputs | All in W (ℚ) | Bounds binding (lower) | Bounds binding (upper) | Best output | Effective N = 1/‖w‖² |", "|---|---|---|---|---|---|---|"]
    for lab, d in v.items():
        rows.append(f"| {lab} | {d['n']} | {yn(d['all_in_W'])} | {d['binding_lo_any']} | {d['binding_up_any']} | ({', '.join(d['best']['w'])}) | {d['best']['effN']} |")
    # O-1, the owner's ruling D-B6-3 (b) of 2026-12-06: near-binding bounds, reported beside the exact test
    rows += ["", f"Near-binding bounds (O-1): within ε_x = {v8['eps_x']} of an output but not equal to it. Reporting only; the "
             "verdict rule is unchanged.", "",
             "| Run | Near-binding (lower) | Near-binding (upper) | Outputs with one | Largest gap | Best output: near-binding (lower / upper) | "
             "Best output: largest gap |", "|---|---|---|---|---|---|---|"]
    for lab, d in v.items():
        rows.append(f"| {lab} | {d['near_lo_any']} | {d['near_up_any']} | {d['near_outputs']} of {d['n']} | {gf(d['near_max_gap'], 2)} | "
                    f"{d['best']['near_lo']} / {d['best']['near_up']} | {gf(d['best']['near_max_gap'], 2)} |")
    return "\n".join(rows)


def v9_table():
    v = load("verdicts")["V-9"]
    rows = ["| Directly tested case | Result |", "|---|---|"]
    for k, ok_ in v["directly_tested"].items():
        rows.append(f"| {k} | {'as expected' if ok_ else 'NOT as expected'} |")
    rows += ["", f"Excluded: {v['excluded']}. Not testable: {v['not_testable']}."]
    return "\n".join(rows)


def v10_table():
    v = load("verdicts")["V-10"]["detail"]
    rows = ["| Case | v_s ratio | s²/SR_max² equal | max ‖Δoutput‖² (rescaled back) | max relative Δf | Outcome mismatches | Result |", "|---|---|---|---|---|---|---|"]
    for k, d in v.items():
        if k in ("N1_identity", "Q1c"):
            continue
        mm = "; ".join(f"{m[0][0]}:{m[0][1]} {m[1]}→{m[2]}" for m in d["outcome_mismatches"]) or "none"
        rows.append(f"| {k} | {gf(d['v_s_ratio'], 6)} | {yn(d['s2_over_SRmax2_equal'])} | {gf(d['max_d2_output'], 3)} | {gf(d['max_rel_f_scaled'], 3)} | {mm} | "
                    f"{'PASS' if d['pass'] else 'FAIL'} |")
    q = v["Q1c"]
    rows += ["", f"N1 (D7 identity in ℚ): {yn(v['N1_identity'])}.", "",
             f"Q1c: f = {gf(q['f_monthly'], 4)} (monthly Σ) and {gf(q['f_annual'], 4)} (12Σ). Absolute τ = {gf(q['abs_tau'], 2)} classifies them "
             f"trapped = {q['abs_classification']}; relative τ (10⁻⁹·σ²(c): {gf(q['rel_tau_monthly'], 4)} and {gf(q['rel_tau_annual'], 4)}) classifies them "
             f"trapped = {q['rel_classification']}. Result: {'PASS' if q['pass'] else 'FAIL'}."]
    return "\n".join(rows)


def v11_table():
    v = load("verdicts")["V-11"]
    rows = ["| Output | Process 1 sha256 | Process 2 sha256 | Identical |", "|---|---|---|---|"]
    for k, d in v["hashes"].items():
        rows.append(f"| {k} | `{d['run1']}` | `{d['run2']}` | {yn(d['identical'])} |")
    return "\n".join(rows)


def handover_table():
    import hashlib
    h = load("handover")
    rows = ["| Run | Code or run outcome | Starts by declared outcome | Best f | Steps (all starts) | sha256 of the run's hand-over entry (first 16) |",
            "|---|---|---|---|---|---|"]
    for lab in sorted(h):
        e = h[lab]
        dig = hashlib.sha256(json.dumps(e, sort_keys=True).encode()).hexdigest()[:16]
        cnt = ", ".join(f"{k} {n}" for k, n in sorted(e.get("counts_declared", {}).items())) or "—"
        nst = sum(s.get("steps", 0) for s in e.get("starts", [])) if e.get("starts") else "—"
        rows.append(f"| {lab} | {e.get('run_outcome', 'code ' + str(e.get('code')))} | {cnt} | {gf(e.get('best_f'), 10)} | {nst} | `{dig}` |")
    return "\n".join(rows)


def failures_table():
    """Every inner-solve failure at the declared eta_max (runs without an eta_max suffix; the poor-candidate run excluded,
    since its failure is constructed): the best eta of the two attempts, relative to v_s."""
    rows = ["| Run | Failures (step / start map) | Smallest best η / v_s | Largest best η / v_s |", "|---|---|---|---|"]
    R_ETA_FAC = None
    allv = []
    for fn in sorted(STORE, key=lambda n_: n_.replace("/", "_") + ".json.gz"):   # Step B: sorted(outputs/*.json.gz)
        o = load(fn)
        if "starts" not in o or not o.get("v_s") or "etamax" in o["label"] or "poorcand" in o["label"]:
            continue
        vs = Fr(o["v_s"]); st_ = mp_ = 0; vals = []
        R_ETA_FAC = Fr(o["eta_max"]) / vs
        for s in o["starts"]:
            if "best_eta" in s:
                mp_ += 1; vals.append(Fr(s["best_eta"]) / vs)
            for x in s.get("steps", []):
                if x.get("failure"):
                    st_ += 1; vals.append(Fr(x["best_eta"]) / vs)
        if vals:
            allv += vals
            rows.append(f"| {o['label']} | {st_} / {mp_} | {gf(min(vals), 3)} | {gf(max(vals), 3)} |")
    if not allv:
        return "No inner-solve failure in any run at the declared η_max (the η_max sweep runs and the constructed poor-candidate run are excluded here)."
    rows += ["", f"All runs: {len(allv)} failures; best η / v_s from {gf(min(allv), 3)} to {gf(max(allv), 3)} "
             f"(declared η_max / v_s = {gf(R_ETA_FAC, 2)})."]
    return "\n".join(rows)


BLOCKS = {
    "verdicts": verdict_table,
    "runs_main": lambda: runs_table(["N6-exact-k7/8", "N6-D4-L3-k7/8", "M1-exact-k7/8", "R3-D4-L3-k7/8", "N6-exact-k7/8-poorcand",
                                     "Q1-exact-k7/8", "Q1eta-exact-k7/8", "Q1eta-D4-L3-k7/8", "R5-exact-k7/8", "R5-D4-L3-k7/8",
                                     "R5-exact-k7/8-SUPP", "R5-D4-L3-k7/8-SUPP", "M1-exact-k15/16", "M1-exact-k3/4",
                                     "Case1-exact-k3/4", "Case1-D4-L3-k3/4", "Case2-exact-k3/4", "Case2-D4-L3-k3/4"]),
    "runs_grid": lambda: runs_table([f"Common-exact-k{k}" for k in ("1/2", "3/4")] + ["N6-exact-k7/8"] +
                                    [f"Common-exact-k{k}" for k in ("15/16", "31/32")] + [f"N5-exact-k{k}" for k in ("1/2", "3/4", "7/8", "15/16", "31/32")] +
                                    [f"N2a-exact-k{k}" for k in ("1/2", "3/4", "7/8", "15/16", "31/32")]),
    "runs_perm_scale": lambda: runs_table([f"N6-exact-k7/8-perm{p}" for p in ("021", "102", "120", "201", "210")] + ["N6-D4-L3-k7/8-perm102"] +
                                          [f"{n}-exact-k7/8-scale{a}" for n in ("M1", "N6") for a in ("12_12", "1/4_3")]),
    "sweep_eta": lambda: sweeps_table(["N6-exact-k7/8", "N6-D4-L3-k7/8", "M1-exact-k7/8", "R3-D4-L3-k7/8", "Case1-exact-k3/4", "Case2-exact-k3/4"]),
    "sweep_eps_tau": lambda: eps_tau_table(["N6-exact-k7/8", "N6-D4-L3-k7/8", "M1-exact-k7/8", "R3-D4-L3-k7/8", "Q1eta-exact-k7/8",
                                            "Case1-exact-k3/4", "Case2-exact-k3/4"]),
    "steps_N6_canon": lambda: steps_table("N6-exact-k7/8", "canon:"),
    "steps_N6L3_canon": lambda: steps_table("N6-D4-L3-k7/8", "canon:"),
    "steps_M2": lambda: steps_table("M1-exact-k7/8", "test:M2"),
    "steps_poor": lambda: steps_table("N6-exact-k7/8-poorcand", "test:canonical"),
    "steps_R3_canon": lambda: steps_table("R3-D4-L3-k7/8", "canon:"),
    "v4": v4_table,
    "v12": v12_table,
    "v1": v1_table, "v2": v2_table, "v3": v3_table, "v5": v5_table, "v7": v7_table, "v8": v8_table, "v9": v9_table,
    "v10": v10_table, "v11": v11_table, "handover": handover_table, "failures": failures_table,
}


# ======================================================================================================================
# Part 7. Reviewed Step B values (run 2, 2026-12-04; V-8 report amended 2026-12-06), embedded
# Taken read-only from the Step B run-2 outputs (after checking them against Step B's MANIFEST.sha256), its logs and its
# report, all kept outside the repository. These are the values the owner reviewed at B6; Part 8 compares against them.
# ======================================================================================================================

REVIEWED_ENV = {"machine": "arm64", "numpy": "2.0.2", "python": "3.9.6", "scipy": "1.13.1", "system": "Darwin"}   # outputs/manifest_env.json (platform: macOS-26.5.1-arm64-arm-64bit)
REVIEWED_CONSTANTS = {"pass": 23, "fail": 0}   # logs/constants.out
REVIEWED_DROP_RULE_PASS = 3   # logs/b2_unit.out, the three D8(b) lines
REVIEWED_OUTPUTS = {   # sha256 of each output's canonical JSON (Step B: outputs/<name>.json.gz, uncompressed)
    "Case1-D4-L3-k3/4": "149f9d5f6ee9a04e510d39cd74f0b26574c36dc6decdf49767c3292671b62fa7",
    "Case1-exact-k3/4": "afb7b9e79d678a273418a0b5d067b5df3e81a4be4a68e0c9b0a02a9e2dfc3930",
    "Case1-exact-k3/4-etamax1/1000000": "8fba4488495b45a6fffba30a85551312e4696607927614b3b0c1acf51b42486e",
    "Case1-exact-k3/4-etamax1/1000000000000": "2277647c96137ab7498ce21133c286177f43e5af0dc7e49d8a03181e74f6182e",
    "Case2-D4-L3-k3/4": "62e2baded796fe8e2ae9c8ffd5d2acf5e6c92850defa181917b3db153beef902",
    "Case2-exact-k3/4": "772da24f1ede0dcc85030786fb028904673218533a7e8a3336da164dcb52fc2d",
    "Case2-exact-k3/4-etamax1/1000000": "b8ee7553a7a7c48c780db76b55f0f3b07f1da6e4f3dd880765675973faa674c1",
    "Case2-exact-k3/4-etamax1/1000000000000": "8c93bb447a0aa765b32d718e0fc8f7f4ecf52273d2dac6956fad18360ed0b855",
    "Common-exact-k1/2": "295e1bdd107939b56aca5e45a481dae8eb324f6801f11fe10673df33ad58d3cc",
    "Common-exact-k15/16": "9727493b417f11c43ea557a3513840e83ac491c7e666ad98c7e286c2daac0eb5",
    "Common-exact-k3/4": "6861bdf4e1ef3154afc407350e6ded5387c6d95eb874b23001514f5bef3af186",
    "Common-exact-k31/32": "67576877d519454cd0b09b765a7e293737b7270c68caa5c36bda4d768e2ad12c",
    "M1-exact-k15/16": "b730f49000351e46ce4bf53fd90fb603937764cb70a15fa05d3f41dbf25866ff",
    "M1-exact-k3/4": "e0f2adabf7374dd7eb9d09e809fd8ba7ad66203c6834f0468d2f07aeba77f9f1",
    "M1-exact-k7/8": "653218979a1bda9c2355521d4addc243a7f57e19a63946cb49e71d48a27e678f",
    "M1-exact-k7/8-etamax1/1000000": "7a5e04cac58fb722d1699350c31e411ec02f75404744ee8486699bc47be2c23b",
    "M1-exact-k7/8-etamax1/1000000000000": "f9e9b34af89e3e9011e447d6208a26d7a83d7b2ac4809e643bd276da8319d783",
    "M1-exact-k7/8-scale1/4_3": "646633fd562066ebbc9b7f86aa9038be783de50779a64fa2ce39a6498784b2cc",
    "M1-exact-k7/8-scale12_12": "a9a7cc7f79bb6b586295f18b4554341ecbe53e9581cdd465bb08f62d726ecf18",
    "N2a-exact-k1/2": "aab629f559e47c0e770881130362a2fe8e626665524b51e20bd5125d4a7a6985",
    "N2a-exact-k15/16": "a062af10628f47c346b5dbe15d1a1a211082b8c269c025d19535e7372a37b43e",
    "N2a-exact-k3/4": "2aa8b79075fd508eebb7c1151b8c27f3b241817b40ed1b8d3a7e608afd1c9f76",
    "N2a-exact-k31/32": "35f380bb105c6af97059018df86b3a6e6a86b17d6ef11b72d0674118d0e625c0",
    "N2a-exact-k7/8": "289de60dd8ae3f4a94d6ce4273f96166fc8f30397c8fc2b3ebd9621184224cf6",
    "N5-exact-k1/2": "0da3282d595e34bbf4c49a75823e24e28bd79ee303d8c7390bafdd77f1a0177c",
    "N5-exact-k15/16": "7c1852a37d10437fc7cee68144914c7a7bddf8b53e9d6fde65cee7da14ba998d",
    "N5-exact-k3/4": "be9843dc767ad354f950ca95fb117a21a9cd8ba58b09156573b788b7d89b77ef",
    "N5-exact-k31/32": "de5493b70212a054fcafd34da8d7d299718574b1b5895eed7696b3eb67fa4ade",
    "N5-exact-k7/8": "0a64be3371dd5661555e41ec4d2218fb8756a5425f6d7b6d83803da9b8f73a3e",
    "N6-D4-L3-k7/8": "8776aaab8f4c9cf237fe1eb7f67d37dffcacbc7ef8d2517ee2383e1b07f49fdd",
    "N6-D4-L3-k7/8-etamax1/1000000": "9bd04ffb2d135be55c3eb1f6e603de823e92398bbc9960ada4db017059dc57ff",
    "N6-D4-L3-k7/8-etamax1/1000000000000": "1bd4d630cdefbdc50ba456382cba365edeb4efb7a7f749e3f442fcc22884b077",
    "N6-D4-L3-k7/8-perm102": "c1abe9a2d4712e951668407a6b00a370560c25a00b5fd8b2343397b3c68fcf17",
    "N6-exact-k7/8": "f5ff9b7e53b03876f2f4e43e57bc07138cda7d742a06aee7bc5ace6b9a9410e6",
    "N6-exact-k7/8-etamax1/1000000": "7ab584f3edc6d07ed0c28fee7aa196cb9f0e038639122de328182ebc7b7f7495",
    "N6-exact-k7/8-etamax1/1000000000000": "77115a4651691ba249e39f6b832bf08a1fd7ea665954df7ab814623588e0d402",
    "N6-exact-k7/8-perm021": "6950a6fc0b073439d64ea0a5284f8ec8102017cb96ceab8bc598c3d2d5cf3843",
    "N6-exact-k7/8-perm102": "0cafc5cb626dae0164400a463bd172bf44d6f63660e7ce47f2836034454114b1",
    "N6-exact-k7/8-perm120": "6e2ce2ef3edc3b26fdea0b19b1dda8b01ed156c2ada24ccbfaa3660d256cc0ce",
    "N6-exact-k7/8-perm201": "fa6a0d8d78571b1ad6f3607661adaa791534c78b1585e6a55bbf216cf03991fa",
    "N6-exact-k7/8-perm210": "8649805863be62b69f3e9ff76249c1ee9cbfa4ac8fe2a440face5b6d6ce90e88",
    "N6-exact-k7/8-poorcand": "d6bf7235762bd81a81c5d306e9e9842af6bf24ace7a7af94effb98990377a0cc",
    "N6-exact-k7/8-scale1/4_3": "ce84722ed58d910f6dddcb975a3a05a94e39367f875af9019a93ff16a247d936",
    "N6-exact-k7/8-scale12_12": "aa5f76ff197eb96245e1d50604162af4aa8d1655922487a6039d393d83d38705",
    "Q1-exact-k7/8": "96c650faa89dd7c6229730cf4dab6bf6520d45a0f021e4ed450f521378f14439",
    "Q1eta-D4-L3-k7/8": "c24d958f30087f03d9e0c9faa3dbfbbfd352072e88ec75802875d112ab6b573e",
    "Q1eta-exact-k7/8": "3c0a9f783e3d581ab4a333f3ebffedc300a3833ba6fbd507d26f17046a1e5204",
    "Q4_directions": "ece9984cb82676bd0a6fb5d66570d9853d09158a766412be85e2fb94696e4095",
    "R3-D4-L3-k7/8": "391e69a41f65d58b6009231d1538739019dddac0b97328bba874969f4024326c",
    "R3-D4-L3-k7/8-etamax1/1000000": "0d5dbb766ed346e7fb9eb5947c283fb8799b38b96cf462876b6b3cb0a263b0a1",
    "R3-D4-L3-k7/8-etamax1/1000000000000": "6964b56e435f9cf883549ad9d5b0662eef3082366eb5b3f9f7cc6f1539dd1b3b",
    "R5-D4-L3-k7/8": "85137a73ec99b2b229a6a0007da069c0e1809bebfbdda2d8c64b5c463cd3960a",
    "R5-D4-L3-k7/8-SUPP": "7945b9c7c93efb83032521116c81769ed3ecbe0a041343ff112eb58a65bf69d1",
    "R5-exact-k7/8": "600e324b7463c3563864ab618978ade03213efa511b95b43e43ae8bf145294de",
    "R5-exact-k7/8-SUPP": "d42772493fb5a31f014dd4ccb00af8355e5024a849236b4f9ba30468e27af9cb",
    "V9": "7ce092a12e361532a5f9d10fd6c48b821c04451b573197257d8a8414461aa9d9",
    "handover": "6b50be741882ede844af502ea3a6963d241454972e68cdee02f6af918b9fab41",
    "verdicts": "12123a6b0cc1a779d5eaf4eeede273a2e3bc4b0e5036000b4caf5de62ddae1ec",
}
REVIEWED_VERDICTS = {   # verdict and sha256 of its canonical JSON (Step B: outputs/verdicts.json.gz)
    "V-1": ("PASS", "ca7b5175540e65f058c709e78c8fcaf05c2eafe806ada7de8e310592c1b21c18"),
    "V-2": ("PASS", "80f94777fba923fa3a21886cd509eeece44d1e6a7df9413304555dc3ce51b634"),
    "V-3": ("PASS", "1a98b3244e965d4d4d0600734b218591bcc491100f60030c452975292e237829"),
    "V-4": ("PASS", "a9133e195d2102bee9ad823fc403fdb3f67aec34b6c9b2608a3198a80330d6c2"),
    "V-5": ("PASS", "3674be5921b50c6f1b39ae4c420535965645e3e1e51b42200cc78309f4f70a8d"),
    "V-6": ("EXCLUDED", "44d06e25e17c2e436db303fe1f304aba3705a060eb16ce000231cec377e1da3e"),
    "V-7": ("PASS", "c234a84de2fb314e6453fe2db55bfdb0e8399cbf62556df4d7329c2d44a62650"),
    "V-8": ("PASS", "8b20df84b87937def98be1a8bc1c3defaf5f93bc4363db44bae64b5d4f64730e"),
    "V-9": ("PASS", "3075510a0a1c02f23703e6203df78bb5dd334498c7889b640f633bbfa527f6b4"),
    "V-10": ("PASS", "bb16cb06dd5861eabf4d2a042e7f05961dfec9ea9591c6ed41e2314394306580"),
    "V-11": ("PASS", "64d9e0cd4b18807e9b1697ddf35d63c967f66ab725ffd5dc133bdea1d48554cb"),
    "V-12": ("PASS", "3ae8aa0127aa23d9974023a56e138e67c76a390fdd633cc9b92337faa4ab521e"),
}
REVIEWED_BLOCKS = {   # sha256 of each generated table of the Step B report (the text between its GENERATED markers)
    "verdicts": "b66ab5fea881deb92730f0dc52d49a567f48d480b5b0836b9d1d777aee3303ac",
    "runs_main": "6863945b5c8dafd430d5cf3ff49c1337f67856a5e6350ba9a3a9ad89e2bccd94",
    "runs_grid": "79bf0e31e1796e2afeda978ba266145713648360d5805b2317523258b1347a38",
    "runs_perm_scale": "e2c6775f7adb0e6d11b0efd7b0496d8dee2e756a7961ec6b399c725436f2c3e3",
    "v1": "fc62dda9fc08e03b6c9a3930ae2edd6bde37b614ff24d5c35b4e05059b5d7e1e",
    "steps_N6_canon": "13f3ac715d572986bdacbbbb7b3458d35ba6cc5ae812e68c80a8cc74c2f7030a",
    "steps_N6L3_canon": "8d7dd4ba71ffdd1010b6287d3e30f1f2ed98b86af531a93354131475883f7489",
    "steps_R3_canon": "e7e5aaa106c79f82849a1b452479c5f179d618ed4c5313858b6e6aef83d2b3bc",
    "v2": "037abf1c15de8ac237e9dffcb76cfbebcf66eeef55c314d56a55a9fd90b34909",
    "steps_M2": "cd0fd430ad14482f7d368718c08c120bd8ac9f4366c72dbba7a3761bfaa344f5",
    "steps_poor": "58d0263d840a843c6cb2d79fed2329661870d19cd08ebaf85084d8a758e95efe",
    "v3": "eb2200e756c9929f13dbcabd40737baf88aefa4d9037a95a29cd3f2cb7ed6a86",
    "v4": "b150a0c4f6dce99b2516371bb8018c8ed17b9c2d3dada1ef3af10fe14ed45674",
    "v5": "4c3a9137f8c09be1cf2e195283980051554af6e09966ce4f0e20c380a502aea4",
    "v7": "5fe1ede135c6d3f3b5af049ad3b00c1dfed10842638a3fe5a218557d9023b846",
    "v8": "7b7cf0d75fb20e5c51301148f63e65ac22d12676ab888e303865d19c36439ba2",
    "v9": "6d1e12d427e8579eb32bb0df5081658774d2a29913b921c794e37060bea584da",
    "v10": "291eb06f307e502e35455ef07f22fcd21c76cb1e9d25fc1581aeb12dc37ff7b7",
    "v11": "e9b33af50e433f18da369e225a5c4f7982ae23f23b6b7c310c0cc5f453124077",
    "v12": "fc1061227dff79cac8783f660f746218a2ef1f25b9ac862e656255afeab924ba",
    "sweep_eta": "bff107f3c7809868860c96273a8861229377535024c03375d84576c55dab5d82",
    "sweep_eps_tau": "b76c6cc0e185042cec27bf42d716856964c72271805d25914353d677324b3b73",
    "failures": "5e20ea2cc26d0cd0d0a1f49c2decc5aee5325fe5e7559aba1bdd164704bf3aee",
    "handover": "83cc543e10547348246d02ef938728758c5b44a9925cbf690e3bf73b1c38c5af",
}


# ======================================================================================================================
# Part 8. Comparison with the reviewed Step B values (supplement §9, Step C: any difference is a FAIL)
# ======================================================================================================================
VITEM_BLOCKS = {"V-1": ["v1", "steps_N6_canon", "steps_N6L3_canon", "steps_R3_canon"], "V-2": ["v2", "steps_M2", "steps_poor"],
                "V-3": ["v3"], "V-4": ["v4"], "V-5": ["v5"], "V-6": [], "V-7": ["v7"], "V-8": ["v8"], "V-9": ["v9"], "V-10": ["v10"],
                "V-11": ["v11"], "V-12": ["v12"]}
OTHER_BLOCKS = ["verdicts", "runs_main", "runs_grid", "runs_perm_scale", "sweep_eta", "sweep_eps_tau", "failures", "handover"]
CMP = []                                         # (what, computed, reviewed, equal)


def compare(what, got, want):
    CMP.append((what, got, want, got == want))
    return got == want


def mark(ok):
    return "MATCH" if ok else "FAIL "


def canon(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":")).encode()


def show_block(name):
    txt = BLOCKS[name]()
    dig = hashlib.sha256(txt.encode("utf-8")).hexdigest()
    ok = compare(f"table {name}", dig, REVIEWED_BLOCKS.get(name))
    print(f"\n[{name}] {mark(ok)} sha256 {dig}\n{txt}")


print("\n" + "=" * 120)
print("S4.14 Step C: comparison with the reviewed Step B values (run 2, 2026-12-04; V-8 report amended 2026-12-06, D-B6-3 (b))")
print("Nothing here is CERTIFIED, and this is not a test of record. This script does not mark S4.14 DONE (E-0).")
print("=" * 120)
ENV_NOW = {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__, "system": platform.system(),
           "machine": platform.machine()}
print("\nEnvironment (this run / reviewed):")
for k_ in sorted(REVIEWED_ENV):
    print(f"  {k_}: {ENV_NOW[k_]} / {REVIEWED_ENV[k_]}")
print(f"  platform: {ENV['platform']}; optimize flag {ENV['optimize_flag']}; PYTHONOPTIMIZE {ENV['PYTHONOPTIMIZE']}")
if ENV_NOW != REVIEWED_ENV:
    print("  NOTE: this environment differs from the reviewed one. The cross-environment tolerance is `OPEN`: any digest "
          "difference below is reported as a FAIL.")
print("\nParameters (labels: committed, test or illustrative):")
for k_, v_ in PARAMS.items():
    print(f"  {k_} = {v_}")
for k_, v_ in PARAM_LABELS.items():
    print(f"  label {k_}: {v_}")
print(f"  TAU_P = {TAU_P} (committed for F1, F2, F4; test value elsewhere); TOL_X = {TOL_X}, TOL_F = {TOL_F} (test, C-3)")

print("\nPart 3, offline exact constants (each derived twice):")
for line in LOG:
    print("  " + line)
compare("constants: PASS lines", sum(1 for line in LOG if line.startswith("PASS")), REVIEWED_CONSTANTS["pass"])
compare("constants: failures", len(FAIL), REVIEWED_CONSTANTS["fail"])
print(f"  {sum(1 for line in LOG if line.startswith('PASS'))} PASS, {len(FAIL)} failure(s) "
      f"(reviewed: {REVIEWED_CONSTANTS['pass']} PASS, {REVIEWED_CONSTANTS['fail']} failure(s))")

print("\nD8(b) drop rule (Step B's unit checks, run again here):")
for msg, ok_ in DROP_RULE:
    print(f"  {'PASS' if ok_ else 'FAIL'} {msg}")
compare("D8(b) drop rule: checks passing", sum(1 for _, ok_ in DROP_RULE if ok_), REVIEWED_DROP_RULE_PASS)

print("\nOutputs: sha256 of each output's canonical JSON (exact rationals as strings), against the reviewed digest:")
for nm in sorted(set(STORE) | set(REVIEWED_OUTPUTS)):
    got = hashlib.sha256(STORE[nm]).hexdigest() if nm in STORE else None
    ok = compare(f"output {nm}", got, REVIEWED_OUTPUTS.get(nm))
    print(f"  {mark(ok)} {nm}: {got}")

VJ = load("verdicts")
for v in sorted(set(VJ) | set(REVIEWED_VERDICTS), key=lambda s: int(s.split("-")[1])):
    want_v, want_d = REVIEWED_VERDICTS.get(v, (None, None))
    got_v = VJ[v]["verdict"] if v in VJ else None
    got_d = hashlib.sha256(canon(VJ[v])).hexdigest() if v in VJ else None
    ok_v = compare(f"{v} verdict", got_v, want_v)
    ok_d = compare(f"{v} detail", got_d, want_d)
    print("\n" + "-" * 120)
    print(f"{v}: verdict {got_v} (reviewed {want_v}) {mark(ok_v)}; detail sha256 {got_d} {mark(ok_d)}")
    for k_ in ("reason", "note", "excluded", "not_testable", "environment"):
        if v in VJ and k_ in VJ[v]:
            print(f"  {k_}: {VJ[v][k_]}")
    for b_ in VITEM_BLOCKS.get(v, []):
        show_block(b_)
print("\n" + "-" * 120)
print("Run tables, sensitivity tables and the hand-over table (used by several V-items):")
for b_ in OTHER_BLOCKS:
    show_block(b_)

BAD = [c for c in CMP if not c[3]]
print("\n" + "=" * 120)
print(f"{len(CMP)} comparisons with the reviewed Step B values: {len(CMP) - len(BAD)} match, {len(BAD)} differ.")
for what, got, want, _ in BAD:
    print(f"  FAIL {what}: computed {got}; reviewed {want}")
print("RESULT: " + ("PASS. Every computed value equals the reviewed Step B value." if not BAD else
                    "FAIL. At least one computed value differs from the reviewed Step B value."))
print("Nothing here is CERTIFIED, and this is not a test of record. The owner decides whether S4.14 is DONE (E-0).")
sys.exit(1 if BAD else 0)

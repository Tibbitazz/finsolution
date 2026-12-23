# S4 Equation Register

**Document status:** LIVING (created at S4.5, 2026-10-08; S4.6 and S4.7 entries added 2026-10-08; S4.8 and S4.9 entries added 2026-10-15; S4.9 entries revised and EQ-TC-1 added 2026-10-18; S4.10 and S4.11 entries added 2026-10-18; S4.12a entries (EQ-NT-1 … 3, EQ-DS-1, 2, EQ-SCN-1) and the S4.12b entry EQ-NT-4 added 2026-10-18; EQ-MAP-5 added 2026-10-25 (owner decision REN-D3); EQ-SCN-1 annotated 2026-10-28 (owner decision F-1); appended at every Section 2 step; reconciled at S4.19; S4.14 entries EQ-AG-1 … EQ-AG-4 added 2026-11-22; S4.19 reconciliation applied 2026-12-23 (owner decisions S419-D1 … D6: §0, the index and the "S4.19 cross-references", the family headers and reconciliation blocks, EQ-EPO-6 and the closing "S4.19 reconciliation record"; S4.19 not yet formally closed; *[2026-12-23]* S4.19 DONE 2026-12-23, formal closure recorded at the start of the closing record)) · **Basis:** S4_PLAN §F (equation checklist), `S4_METHODS_OUTLINE.md` §1 stage 2 · **Verification:** `verification/s45_*.py` (and later steps' scripts)

**What this register is:**
- One entry per equation a roster method needs, with the fields set in the outline: source equation and page, source notation, canonical notation, dimensions, units, assumptions, constraints, parameter authority, limiting cases, numerical tests.
- Entries carry the source's own equation numbers and printed pages. Where a source is internally inconsistent, the register states it and gives the reading we implement (V0 = the source's intended meaning, with the inconsistency recorded).
- Sub-equations (e.g. EQ-H-1a) are supporting results used by verification, diagnostics or later steps. They keep the S4_PLAN §F numbering intact.

**What it is not:**
- Not a contract. Typed contracts are written at S4.20.
- Not a selection. No equation here ranks methods.

---

## 0. Canonical notation (S4.19, 2026-12-22)

*[2026-12-22, S4.19; conventions approved by the owner at Owner Review 1]*
- **What this section is:** the canonical notation, replacing the provisional table of 2026-10-08. That table is kept unchanged as §0.8, for reading entries written before S4.19.
- **Where canonical symbols are used:** each entry's canonical-notation field and the family headers.
- **Source notation:** each entry's source-notation field keeps the source's symbols. Collisions are resolved by explicit maps in the family headers and reconciliation blocks; source text is never rewritten.
- **S4.14 (EQ-AG):** the text is preserved verbatim; its local symbols are mapped.
- **Concordance:** every map is listed in the "S4.19 reconciliation record" (B.2) at the end of this register.
- **Labels and file abbreviations** used in the S4.19 texts (OR1, OR2, Q-n, C-n; REG, PLAN, SRCINV, MVOF and others) are listed at the start of that record.

**Reading entries written before S4.19 (the w/p alignment).**
- §0.8 used w_t for final risky weights and w_{0,t} for cash; EQ-SPLIT-1 used p for the risky mix.
- From S4.19 the register follows `S4_CRO_CONTRACT.md` (l. 93), `S4_AGENTIC_PC.md` (l. 108) and `S4_DELIBERATION_REQUIREMENTS.md` (P-7): **w is the risky mix before the exposure rule, and p is the final portfolio.**
- No mathematics changes. Each reconciliation block maps its entry.

### 0.1 Indices, universe, time

| Symbol | Meaning |
|---|---|
| N | Number of risky assets in the method's universe; cash excluded unless stated |
| i, j; 0 | Risky-asset index 1 … N; index 0 = cash |
| t; (t, t+1] | Decision date; holding period |
| F_t | Information at t; all weights for (t, t+1] are F_t-measurable |
| T; T_eff | Observations in an estimation window; effective sample size (`S4_RISK_DEPENDENCIES.md` §5) |
| h | Horizon multiple in periods (as RO-1 in `S4_RISK_DEPENDENCIES.md`) |

### 0.2 Portfolio objects

| Symbol | Meaning | Source maps |
|---|---|---|
| **w** | **Risky mix** proposed by a method before the exposure rule, 1′w = 1. For zero-net long/short mixes, the normalisation is S4.20's | §0.8 / EQ-SPLIT-1 "p" → w |
| **p**; p₀ | **Final portfolio** after the exposure rule (risky weights as fractions of wealth); cash p₀ = 1 − 1′p (negative = borrowing at r_b) | §0.8 w_t, w_{0,t} → p_t, p_{0,t}; EQ-SPLIT-1 "k·p" → k·w |
| p̃_t | Final weights just before rebalancing (drifted) | §0.8 w̃_t → p̃_t; EQ-H-T |
| k | Exposure multiplier of the risky mix | EQ-SPLIT-1 k; the CIO inventory's "e" → k |
| x | Generic decision variable inside an optimisation problem | PBL x; mapped to w or p by the method's output type |
| a; b | Anchor portfolio (EQ-ANC-1); benchmark (EQ-TEV, EQ-MAP-5) | — |
| W | CIO proposal matrix | `S4_CIO_INVENTORY.md` §4–§6; EQ-ENS cross-references only |
| w̄ | Centroid of eligible proposals | EQ-AG-1 "c" (local symbol kept in the AG text); alias only |

### 0.3 Returns, beliefs, signals

| Symbol | Meaning | Source maps |
|---|---|---|
| r_{t+1} | Risky returns **in excess of the cash rate** over (t, t+1]; the basis per §0.6 | r^e (EQ-EPO-6) ≙ r |
| R | Compounded or total return where a source uses it | S4.8 notation R_{i,a:b} |
| r_f; r_b | Cash rate (S46-D1); borrowing rate | — |
| μ_t; **μₑ** | Generic conditional mean of r; the **authoritative** expected excess return of the problem, consumed by ID (ADR-0027 D3.9, OD) | μₑ wherever an entry consumes S9's input |
| s | Signal in expected-excess-return units per period of Σ (R-2), the EPO input | PBL s |
| z; α; ω | Standardised score; active expected residual return; residual volatility | Grinold α = IC·ω·z |
| IC; IR | Information coefficient; information ratio, each **with its period stated** | — |
| N vs **BR** vs **N_eff** | Three distinct symbols:<br>• N: assets;<br>• BR: **Grinold breadth**, the number of independent bets per year at average skill IC: a rate, not a count of assets (Q-18);<br>• N_eff: the **model-implied equivalent breadth** under the IC-variance-floor model, N/(1 + Nσ_F²) | Grinold 1994 "BR" |
| SR₀ | Constant Sharpe ratio per asset in EQ-MAP-1, period stated | PBL 0.1 monthly |

### 0.4 Risk objects, operators and intensities

**Operators:**
- Dg(M) is the diagonal matrix of M's diagonal.
- R_t(M) = (1 − t)M + t·Dg(M) is diagonal-preserving shrinkage.

| Symbol | Role | Source maps |
|---|---|---|
| **Σ** | The problem's **authoritative conventional covariance object**, consumed by ID (ADR-0027 D3.1, OD). Used for construction inputs, σ*, limits and CRO evaluation, and for anchor calibration (AC-5) | — |
| Σ̂ | Raw sample covariance estimate (COV-1) | — |
| Σ₀ | Enhanced base object R_{θ_R}(Σ̂) (S419-D2). Under D3.1 (OD), Σ = Σ₀ whenever the problem's estimator is COV-1. The two roles stay named separately for provenance | PBL Σ̃ ≙ Σ₀ |
| Σ_{θE} | EPO optimisation matrix R_{θ_E}(Σ) | PBL Σ_w |
| V | Dg(Σ) | PBL V |
| **C** | Correlation matrix. Ω is kept for BL's view-uncertainty matrix (EQ-BL-2; EQ-EPO-4 "Ω = Λ") | PBL Ω → C |
| σ_i; σ(p) | √Σ_ii; √(p′Σp) | — |
| S⁻ | Raw lower partial second co-moment matrix, (1/T)R⁻′R⁻, with R⁻ = min(r, 0) and the threshold at the cash rate (EQ-EPO-6) | Estrada Σ_B (B = r_f); thesis Σ_DD |
| S⁻₀; S⁻_{θE} | R_{θ_R}(S⁻); R_{θ_E}(S⁻₀) | thesis Σ_DD (5% shrunk); Σ_DD,θ |
| V⁻; d_i; D⁻; C⁻ | Dg(S⁻₀); √S⁻_ii (downside deviation at the cash rate); diag(d); D⁻⁻¹S⁻D⁻⁻¹ (downside dependence matrix, not a Pearson correlation) | — |
| SV_p(x) | Exact portfolio semivariance at the cash-rate threshold | EQ-DS-1 target semivariance (MAR c) |
| κ(M) | Condition number of the matrix diagnosed | EQ-MVO-E1; `S4_CRO_CONTRACT.md` §7.1 |
| **θ_R** | **Initial risk-model regularisation intensity** at the risk-estimation layer: baseline 0.05 under S419-D2; θ_R = 0 is the raw control | PBL θ |
| **θ_E** | **EPO shrinkage intensity**, method-internal (S47-D2) | PBL w; thesis θ |
| θ_eff | θ_R + (1 − θ_R)θ_E, the total shrinkage *of the matrix* only; never in an anchor or signal term | — |
| γ | Mean–variance risk-aversion scalar, in two distinct roles; entries state which applies:<br>• **(i) scale or frontier parameter** of return-based methods with a homogeneous objective, Simple EPO included (COV and SEMI). γ is scale-only (S47-D6), and the unconstrained path in γ is a ray;<br>• **(ii) endogenous calibration** of Anchored EPO (COV and SEMI). γ is fixed by eq. (21) on the problem's Σ (AC-5); the unconstrained path in γ is affine, not a ray; and γ is not varied again for exposure without explicit authority (S4.20, C3-2) | BL δ ≙ γ (source symbol kept) |
| τ; Λ; λ | BL/PBL prior scale; PBL Λ = λV; Lagrange multipliers (canonical λ) | MAP-5 scale λ and PBL λ mapped locally |
| σ*; σ*_{A5}; σ*_MOP | Engine risk target (EQ-SPLIT-1; C-09); PC-A5's own target (EQ-H-4); MOP's 40% per-instrument scale constant (EQ-SIG-2) | earlier entries use σ* for all three |
| L | Leverage cap | — |

### 0.5 Signal and lookback symbols

| Symbol | Meaning | Source maps |
|---|---|---|
| ℓ | Lookback in months | MOP and EQ-SIG-2 "k" |
| ν | Volatility exponent of the MAP family (weights ∝ sign·σ^(ν−2)) | EQ-MAP-1/2 "k" |
| k_ω | mean(ω)/sd(ω) in Grinold's fn. 9 benchmark | EQ-MAP-3 "k" |
| k_SR | Sharpe-floor fraction | EQ-AG-3 "k" (local symbol kept) |
| c_t; c_z | XSMOM normaliser (PBL); clip bound on z (S48-D1) | EQ-MAP-2 "c_t"; EQ-MAP-1 "c" |

### 0.6 Return-basis identification rules

**R-B1. Identify, never select.** Each entry states which basis the equation requires, assumes or leaves free. No universal basis is chosen.

**R-B2. Six declared fields** (ADR-0027 D5, OD, including the sixth field of S42-D2). Each is stated per entry as *required*, *assumed by the source*, *free (inputs on one common basis)* or *inherits: family header*:
1. currency;
2. hedging;
3. horizon and period;
4. arithmetic or geometric;
5. nominal or real;
6. total or excess, with its reference rate.

**R-B3. Kind of equation.**

| Equation kind | Requirement |
|---|---|
| Basis-free identities | Inputs on one common basis |
| Basis-declaring source forms | The source basis is recorded, plus the conversion requirement where FinSol differs (e.g. EQ-SIG-2: excess returns in the instrument's currency) |
| Investor-basis equations | Excess over r_f (S46-D1); r_b separate |
| Risk-object equations | Σ (or S⁻) is the problem's object by ID, on the same period as μₑ or s (R-2) |

**R-B4. Period consistency.** σ*, σ(p), s, μₑ and Σ are on one period (ADR-0027 D5). Ratios of variances are unit-free.

**R-B5. Lower partial moments.**
- **Conventional covariance** (Owner Review 1, Q-11). With additive aggregation (the h-period return is the sum of the period returns), Cov(Σ_{j=1}^{h} r_j) = Σ_i Σ_j Cov(r_i, r_j).
  - Identical period covariance and zero cross-period covariance are **sufficient** for h-linear scaling. Full independence and identical distribution are not necessary.
  - Exact compounding of arithmetic returns does not in general obey this identity.
- **Lower partial second moments.** S⁻, d_i and SV_p generally do **not** scale linearly with horizon, even under i.i.d. returns. The exceptions need stated assumptions (EQ-EPO-6 (g); Owner Review 2, Q-16), with additive aggregation and the covariance assumptions above:
  - **diagonal:** symmetry about zero of **both** the one-period return (LPM₂ = ½Var) and the h-period additive sum (LPM₂ = ½Var). Symmetry of each period does not by itself make the sum symmetric; independence or joint sign symmetry is sufficient;
  - **whole matrix:** zero-mean joint normality of both the one-period vector (covariance Σ₁) and the h-period sum (covariance hΣ₁).
- Both are estimated at the optimisation period, or a separately declared and authorised conversion is cited.
- RISK provisions are preserved: RO-1 reads "scaling by h valid only under i.i.d. returns `[settled: 07 §5]`", and 07 §5 item 2 labels it an `ASSUMED` boundary.
  - As a mathematical statement, i.i.d. is sufficient but not necessary. As a policy restriction it stands unchanged.
  - Operational conversion decisions go to S4.20/S10. S4.19 adds no conversion method.

**R-B6. Never silent.** Total returns are never substituted for excess returns, and no reference rate is implied without being stated.

### 0.7 Status legend

**Entry status words** (existing words only; assigned per the evidence rules of the S4.19 reconciliation record, A.5):

| Word | Meaning |
|---|---|
| **EXTRACTED** | Transcribed from the inspected source (or derived, with VERIFIED-DERIVATION) |
| **EXTRACTED · VERIFIED** | As above, and a recorded reference verification covers this construction |
| **SPECIFIED** | A FinSol specification by owner decision, with mathematical consistency inspected |

**Labels preserved as recorded:**
- "registered for S9d, not accepted" (EQ-MAP-1 … 4);
- "research lane" (EQ-AG-4);
- "diagnostic" and "diagnostic candidate";
- "not adopted" items inside entries;
- "(working version, D-3)" qualifiers.

**Method ladder** (`S4_PLAN.md` §C.1, l. 250): … MATHEMATICS EXTRACTED → **NOTATION RECONCILED** → DEPENDENCIES IDENTIFIED → CONTRACT DEFINED → COMPUTATION VERIFIED → FIXTURES DEFINED → S4 COMPLETE. "COMPUTATION VERIFIED (source level)" stays as recorded in the step records.

**What S4.19 grants.**
- Only NOTATION RECONCILED, and only to methods whose every entry is reconciled (reconciliation record, A.4).
- Nothing else: no contract, computation verification (implementation level), fixtures, admission, evaluation, implementation verification, certification or enablement.
- A supplementary configuration (PC-B6 · SEMI, PC-B7 · SEMI) first needs MATHEMATICS EXTRACTED and source-level verification.

**Index column.** Status words exactly as above. No renumbering.

### 0.8 Provisional notation of 2026-10-08 (superseded at S4.19; kept unchanged for entries written before S4.19)

| Symbol | Meaning | Dimension | Units |
|---|---|---|---|
| N | Number of risky assets in the method's universe (cash excluded unless stated) | scalar | count |
| i, j | Risky-asset index, 1 … N; index 0 = cash | — | — |
| w_t | Risky-asset weights decided at t for the period (t, t+1] | N × 1 | fraction of wealth |
| w_{0,t} | Cash weight, 1 − 1′w_t | scalar | fraction of wealth |
| w̃_t | Weights just before rebalancing at t (drifted from w_{t−1}) | N × 1 | fraction of wealth |
| r_{t+1} | Risky-asset returns in excess of the cash rate over (t, t+1] | N × 1 | decimal per period |
| r_{f,t+1} | Cash (risk-free) rate over (t, t+1] | scalar | decimal per period |
| μ_t, Σ_t | Conditional mean and covariance of r_{t+1} given F_t | N × 1, N × N | per period, per period² |
| σ_{i,t} | √(Σ_t)_{ii} | scalar | per √period |
| 1 | Vector of ones | N × 1 | — |
| F_t | Information available at t; every weight for (t, t+1] must be F_t-measurable | — | — |
| m_{i,t} | Market capitalisation of asset i at t | scalar | currency |

**Conventions:**
- **Risk object.** Σ_t and σ_{i,t} come from the authoritative risk model of the method's problem (universe × horizon × risk object; ADR-0027 D3). The method does not estimate them itself.
- **Units.** Weights are dimensionless. A ratio of variances is unit-free, so annualised and per-period inputs give the same heuristic weights (EQ-H-3 tests this). EQ-H-4's target σ* must use the same horizon unit as σ̂_t.

---

## Index

| ID | Equation | Method(s) | Source | Status |
|---|---|---|---|---|
| EQ-H-1 | Equal weight | PC-A1 | DGU 2009 §1.1, p. 1922 | EXTRACTED · VERIFIED |
| EQ-H-1a | 1/N is mean–variance optimal iff μ ∝ Σ1 | PC-A1 (diagnostic) | DGU 2009 §1.1, p. 1922 | EXTRACTED · VERIFIED |
| EQ-H-1b | Critical estimation window, Proposition 1 | PC-A1 vs sample MV (diagnostic) | DGU 2009 eqs. (18)–(27), pp. 1937–1938 | EXTRACTED · VERIFIED (reproduces the paper) |
| EQ-H-2 | Capitalisation weight | PC-A2 | Convention; Sharpe 1964 states no weighting rule (see entry) | EXTRACTED · VERIFIED |
| EQ-H-2a | Reverse optimisation: μ = λΣw_m ⇔ tangency = w_m; E(R_i) − P = B_im[E(R_m) − P] | PC-A2, links to EQ-BL-1 | Sharpe 1964 fns. 22, 25, 26, pp. 438–441 | EXTRACTED · VERIFIED |
| EQ-H-3 | Volatility timing VT(η) | PC-A3 (η = ½), PC-A4 (η = 1) | Kirby & Ostdiek eq. (14), p. 14 (working version) | EXTRACTED · VERIFIED |
| EQ-H-3a | VT(1) = minimum variance under diagonal Σ | PC-A4 | KO eq. (12), p. 13 | EXTRACTED · VERIFIED |
| EQ-H-4 | Volatility-managed scaling (V0) and the volatility-target engine form (V1) | PC-A5 | Moreira & Muir 2017 eqs. (1)–(2), p. 1616; Tables IV–V, pp. 1625–1626 | EXTRACTED · VERIFIED (V1 decided: S45-D1) |
| EQ-H-4a | Spanning alpha and Sharpe expansion | PC-A5 (diagnostic) | MM eq. (3), p. 1617; p. 1620; eq. (4), p. 1621 | EXTRACTED · VERIFIED |
| EQ-H-T | Turnover including the cash leg | All PC methods (shared) | KO eqs. (5)–(6), p. 6; DGU eq. (15), p. 1929 | EXTRACTED · VERIFIED |
| EQ-MVO-1 | Mean–variance problem: risk form (min variance for a target mean) and utility form (max w′μ − (γ/2)w′Σw); constraint sets | PC-B family, PC-C1 | Markowitz 1952 pp. 81–82; DGU 2009 eqs. (2)–(3), (18); Jorion 1986 eq. (4) | EXTRACTED · VERIFIED (S4.6) |
| EQ-MVO-2 | Budget-only frontier in closed form; two-fund separation | PC-B family | VERIFIED-DERIVATION; constants as in Jorion 1986 Table 1 | EXTRACTED · VERIFIED (S4.6) |
| EQ-MVO-2a | Long-only frontier: piecewise-linear weights (critical lines), piecewise-quadratic variance | PC-B family | Markowitz 1952 p. 87 | EXTRACTED · VERIFIED (S4.6) |
| EQ-MVO-3 | Riskless asset: tangency, capital market line, separation | PC-B1 | Tobin 1958 eqs. (3.21)–(3.25), pp. 83–85; Sharpe 1964 Part III | EXTRACTED · VERIFIED (S4.6) |
| EQ-MVO-3a | Long-only maximum Sharpe via a convex reformulation; failure conditions | PC-B1 | VERIFIED-DERIVATION | EXTRACTED · VERIFIED (S4.6) |
| EQ-MVO-4 | Global minimum variance, closed form | PC-C1 | Jorion 1986 fn. 5, eq. (14); DGNU 2009 eqs. (1)–(2) | EXTRACTED · VERIFIED (S4.6) |
| EQ-MVO-4a | Long-only GMV = unconstrained GMV of a shrunk matrix (Jagannathan–Ma); 1-norm equivalence | PC-C1 | DGNU 2009 eq. (3), Proposition 1, p. 802 | EXTRACTED · VERIFIED (S4.6) |
| EQ-MVO-E1 | Error amplification: relative weight error ≤ κ(Σ) × relative input error | Diagnostic | VERIFIED-DERIVATION; Michaud 1989 (error maximisation) | EXTRACTED · VERIFIED (S4.6) |
| EQ-MVO-E2 | Bayes–Stein expected returns and predictive covariance | Estimator (→ S4.15/S9); diagnostic | Jorion 1986 eqs. (14)–(18), pp. 285–286 | EXTRACTED · VERIFIED (Tables 1–2 reproduced) |
| EQ-MVO-3b | Maximum Sharpe under linear and tracking-error constraints (homogenisation) | PC-B1 | VERIFIED-DERIVATION; G&I 2003 eq. (39), p. 13 | EXTRACTED · VERIFIED (S4.7) |
| EQ-MVO-5 | Problem portfolios: principal components of the correlation matrix | PC-B6/B7; diagnostic | PBL 2021 eqs. (5)–(8), p. 129 | EXTRACTED · VERIFIED (S4.7) |
| EQ-EPO-1 | Shrunk correlation and risk matrices Ω̃, Σ̃, Σ_w | PC-B6/B7 | PBL eqs. (9)–(10), (19), pp. 130, 132 | EXTRACTED · VERIFIED (S4.7) |
| EQ-EPO-2 | General and simple EPO | PC-B6 | PBL eqs. (17), (18), (20), p. 132 | EXTRACTED · VERIFIED (S4.7) |
| EQ-EPO-3 | Anchored EPO with risk-matched γ | PC-B7 | PBL eqs. (21)–(22), p. 133 | EXTRACTED · VERIFIED (S4.7) |
| EQ-EPO-4 | Limits and equivalences: MVO, reverse MVO, Bayesian (BL), robust, ridge | PC-B6/B7 | PBL Props. 1–3, pp. 130–133; proofs pp. 147–148 | EXTRACTED · VERIFIED (S4.7; PBL-1) |
| EQ-EPO-5 | Signal scaling and the fully shrunk portfolio | PC-B6/B7 | PBL eqs. (23)–(27), pp. 136–137 | EXTRACTED · VERIFIED (S4.7) |
| EQ-EPO-6 | Semicovariance risk basis: the lower partial second co-moment matrix in place of Σ̃ in simple and anchored EPO | PC-B6/B7 (SEMI configurations, S419-D3) | Estrada 2008 eq. (5), p. 58 (B = cash rate); PBL eqs. (9)–(10), (18)–(22) by substitution; thesis App. A eqs. (5)–(8) (concept) | EXTRACTED · VERIFIED (S4.19 supplement) |
| EQ-BL-1 | Equilibrium returns Π = δΣW | PC-B2, CMA-3 | BL 1992 Appendix item 6, p. 42 | EXTRACTED · VERIFIED (S4.4, S4.7) |
| EQ-BL-2 | Posterior mean; full-confidence limit | PC-B2 | BL 1992 Appendix item 8, p. 42; text p. 35 | EXTRACTED · VERIFIED (S4.4, S4.7; BL-2) |
| EQ-BL-3 | Optimisation on the posterior: Σ (BL 1992, Idzorek) vs Σ + M̄⁻¹ (He & Litterman) | PC-B2 | BL 1992 fn. 4, 6, p. 43; S4.4 reproductions | EXTRACTED · VERIFIED (S4.4) |
| EQ-ROB-1 | Uncertainty sets and their regression calibration | PC-B3 | G&I 2003 eqs. (2)–(4), p. 4; (61)–(63), pp. 17–18 | EXTRACTED · VERIFIED (S4.7) |
| EQ-ROB-2 | Robust counterparts: worst cases, robust minimum variance, robust maximum Sharpe | PC-B3 | G&I eqs. (15), (26), (31)–(39), (64)–(68), pp. 7–13, 19–20 | EXTRACTED · VERIFIED (S4.7) |
| EQ-REF-1 | Resampled efficient frontier: resampling, rank association, averaging | PC-B4 | Michaud & Michaud 2008 pp. 37–39, 42–45, 51–52, 56 | EXTRACTED · VERIFIED (S4.7; specification check under D-2) |
| EQ-SPLIT-1 | Engine-level exposure rule (risk target σ*, leverage cap) | All PC candidates; CIO ensemble | Tobin 1958; Sharpe 1964 p. 433; owner decision S47-D6 | SPECIFIED (S4.7) |
| EQ-SIG-1 | Cross-sectional momentum (XSMOM): rank, linear and decile forms; overlapping cohorts | SIG-1 (signal) | JT 1993 §I, p. 68; AMP 2013 eq. (1), p. 938; PBL eqs. (24)–(25), p. 136 | EXTRACTED · VERIFIED (specification decided: S48-D1, S48-D4; value-weighted decile variant EXTRACTED) |
| EQ-SIG-1R | Residual momentum (variant) | SIG-1 variant | BHM 2011 eq. (1), ms pp. 10–12 (accepted manuscript) | EXTRACTED · VERIFIED (working version, D-3) |
| EQ-SIG-1F / EQ-SIG-2F | Factor momentum, time-series and cross-sectional (variants) | SIG-1/SIG-2 variants | G&K 2019 eq. (1), pp. 5–6; E&L NBER 2019 §3.2, p. 7 | EXTRACTED · VERIFIED (E&L part on the working version, D-3; provisional, EL-1) |
| EQ-SIG-2 | Time-series momentum (TSMOM) with EWMA sizing volatility | SIG-2 (signal) | MOP 2012 eq. (1), p. 233; eq. (5), p. 236; HOP 2017 pp. 4–5, fn. 7 (SSRN copy) | EXTRACTED · VERIFIED (specification decided: S48-D1, S48-D2; HOP part working version, D-3) |
| EQ-SIG-2T | Trend-filter family: uniform, EWMA/Kalman, crossover; two-sided smoothers (research); Mann detection | SIG-2 variant | Bruder et al. 2011 §2.2, §2.3.2, §3; Paleologo 2025 §2.3, App. 2.4 | EXTRACTED · VERIFIED (S48-D5 in principle) |
| EQ-SIG-3 | Score transformations: rank, percentile, z-score | SIG-1 output (S48-D4) | AMP eq. (1); `S4_SCORING_SORENSEN.md`; G&K eq. (1) | EXTRACTED (choice open: RQ-29, S9c) |
| EQ-SIG-4 | Strategy-level risk management of momentum: constant volatility, dynamic rule | Sleeve variant / timing model (S49-D2) | B&SC 2015 eqs. (5)–(6), p. 115; DM 2016 eqs. (6), (9), pp. 233–234, p. 236; App. C–D, p. 245 | EXTRACTED · VERIFIED (constant volatility; DM eq. (6), DM-1); DM eq. (9) forecast mean EXTRACTED |
| EQ-SIG-5 | Momentum decompositions (diagnostic) | Diagnostic | MOP eqs. (6)–(7), p. 241; JT eq. (3), p. 72 | EXTRACTED · VERIFIED (diagnostic) |
| EQ-MAP-1 | TSMOM signal s = SR₀·σ·sign(R) | Mapping (S9d) | PBL eq. (23), p. 136 | registered for S9d, not accepted (S49-D4) |
| EQ-MAP-2 | XSMOM signal c_t(R − R̄)·σ^ν, ν ∈ {0, 1, 2} | Mapping (S9d) | PBL eqs. (24)–(27), pp. 136–137 | registered for S9d, not accepted (S49-D4) |
| EQ-MAP-3 | Score to alpha α = IC·ω·z; volatility step; several signals | Mapping (S9d) | Grinold & Kahn, *Advances* ch. 3 eqs. (19)–(20); Grinold 1994 eqs. (1)–(4) | registered for S9d, not accepted (S49-D4) |
| EQ-MAP-4 | Signals as Black–Litterman views | Mapping (S9d) | BL 1992; PBL Prop. 3, p. 133 | registered for S9d, not accepted (S49-D4) |
| EQ-MAP-5 | Characteristic-premium mapping α = λ_z·z (budget-neutral exposure maximisation) | Mapping (REN-D3) | Renshaw et al. 2026; iSTOXX guide §118.1.3; P-R4 | registered: reference V0 under REN-D3; acceptance at S9d |
| EQ-TC-1 | Transfer coefficient; generalised fundamental law | Diagnostic | Grinold & Kahn, *Advances* ch. 3 eqs. (35)–(37); CdST 2002 eqs. (6)–(8), (11)–(12) | EXTRACTED · VERIFIED (diagnostic) |
| EQ-ANC-1 | Anchor slot and anchor contract; anchored EPO with a declared anchor | PC-B7 (PC-B2 equilibrium source; PC-D4 reference) | PBL eqs. (18)–(22), Prop. 3, pp. 131–133; Table 1, p. 135; p. 136 | EXTRACTED · VERIFIED (S4.10) |
| EQ-FEAS-1 | Household feasibility of an anchor or benchmark (transportation cut condition) | All anchored and benchmark-relative candidates | VERIFIED-DERIVATION | EXTRACTED · VERIFIED (S4.10; derivation) |
| EQ-TEV-1 | Minimum tracking-error-variance portfolios; beta; beta constraint | Benchmark-relative candidates (S410-D6) | Roll 1992 eqs. (1)–(5), App. A.1–A.6, pp. 15–22 | EXTRACTED · VERIFIED (S4.10; ROLL-1) |
| EQ-TEV-2 | Constant-TEV frontier and the total-risk constraint | Benchmark-relative candidates (S410-D6) | Jorion 2003 eqs. (B3)–(B6), (C6), (C17), Theorems 2a–2d, pp. 71–81 | EXTRACTED · VERIFIED (S4.10) |
| EQ-GRS-1 | Benchmark efficiency: SR²_H = SR²_B + IR²_H; GRS F statistic | Diagnostic candidate (S7, S16); not adopted | *Advances* ch. 20 eq. (4), fn. 8; GRS 1989 (not in hand) | EXTRACTED · VERIFIED (diagnostic candidate; GKA-1) |
| EQ-RS-1 | Risk contributions and equal risk contribution | PC-C2 | MRT eqs. (1)–(8), §3.5, App. A.1, A.3 (working version); Spinu eqs. (3)–(4), Thm 3.4 | EXTRACTED · VERIFIED (S4.4, S4.11; working version, D-3) |
| EQ-RS-2 | Hierarchical risk parity, V0 and V1 | PC-C3 | López de Prado 2016 pp. 5–8, App. A.3–A.4, p. 11 (working version) | EXTRACTED · VERIFIED (S4.4, S4.11; working version, D-3) |
| EQ-RS-3 | Diversification ratio and most-diversified portfolio | PC-C4 | Choueifaty & Coignard 2008 eqs. (1)–(9), (11)–(12), pp. 41–43, 47–48 | EXTRACTED · VERIFIED (S4.11) |
| EQ-RS-4 | Minimum correlation, MinCorr and MinCorr2 | PC-C5 | Varadi et al. 2012 pp. 13–16 (authors' release); Kapler code (read) | EXTRACTED · VERIFIED (S4.11; MCA-1 … 4) |
| EQ-RS-5 | Long-only minimum variance under a single-index model | PC-C1 (supporting; oracle) | CdST 2011 eqs. (1)–(2), (A-2)–(A-7), pp. 34, 43–44 | EXTRACTED · VERIFIED (S4.11) |
| EQ-NT-1 | CVaR, the scenario LP, normal closed forms | PC-D1 | R&U Theorems 1–2, eqs. (4)–(10), (17)–(19), pp. 3–10 (working version) | EXTRACTED · VERIFIED (S4.12a; working version, D-3; RU-1, RU-2) |
| EQ-NT-2 | Drawdown measures; drawdown-constrained portfolios; relative compounded form | PC-D2 | CUZ eqs. 6–7, 14, 16–17, 25, 30–31, 47, 49, 55–56 (working version); relative form a derivation | EXTRACTED · VERIFIED (S4.4, S4.12a; working version, D-3; CDD-1 … 3) |
| EQ-NT-3 | CVaR contributions, ERC-CVaR, MCC, modified CVaR | PC-D3 | BCP eqs. 2–7, 10, 11, 14, 15, 21–22 (working version) | EXTRACTED · VERIFIED (S4.4, S4.12a; working version, D-3; BCP-4, BCP-5) |
| EQ-DS-1 | Target semivariance, downside deviation, Sortino ratio | PC-B5 | S&vdM fn. 3, p. 31; MTXY (3.1a)–(3.1b), p. 311; K&S A5–A10; Cesarone et al. (1)–(2) | EXTRACTED · VERIFIED (S4.12a; Sortino & Price 1994 not in hand) |
| EQ-DS-2 | Mean–downside objectives: max Sortino, min TSV, penalised form | PC-B5 | MTXY (3.2)–(3.8), pp. 311–313; Cesarone et al. (14)–(16), Prop. 5 | EXTRACTED · VERIFIED (S4.12a) |
| EQ-SCN-1 | Scenario location and scale harmonisation | All scenario methods | Grinold, *Advances* ch. 32 eq. (10), PDF p. 671; rule S412-D6, F-1 | EXTRACTED · VERIFIED (S4.12a); rule SPECIFIED (S412-D6, F-1) |
| EQ-NT-4 | Funding decomposition, appraisal-ratio sizing, reference-relative TPA (TPA-R) | PC-D4 | ABD 2014 eq. (4), App. C (A.3); T&B 1973 eqs. (10)–(20), (25)–(32), pp. 71–81; AQR 2026 fns. 11–12 | EXTRACTED · VERIFIED (S4.12b); TPA-R a FinSol specification (S412-D4 (a)) |
| EQ-AG-1 | Centroid of the eligible proposals | PC-E2 | ANG v2 p. 10 (ANG-16); FinSol specification (S414-D5, D6) | SPECIFIED (S4.14); grouping rule S414-OD-7 |
| EQ-AG-2 | Tracking variance to the centroid (objective) | PC-E2 | ANG v2 p. 10; FinSol specification (S414-D2, D8) | SPECIFIED (S4.14) |
| EQ-AG-3 | Sharpe floor (constraint) | PC-E2 | ANG v2 p. 10 (multiple not adopted); FinSol specification (S414-D3, D4, OD-13) | SPECIFIED (S4.14); k_SR OPEN (S414-OD-6) |
| EQ-AG-4 | Cross-entropy to a prior under a mean–variance utility floor | PC-E1 (Researcher example; research lane) | Bera & Park 2008 (as recorded in the entry) | EXTRACTED (S4.14), as recorded; research lane; not SPECIFIED, not VERIFIED, no admission |

*[2026-12-22, S4.19]* Rows added for the 35 entries that had none (S4.8–S4.14) and for EQ-EPO-6 (S419-D3). The 33 existing
rows are unchanged. Their working-version qualifiers under D-3 are carried in their reconciliation blocks, which cover:
EQ-H-3, EQ-H-3a, and the KO part of EQ-H-T. Status words follow §0.7 (status legend); "registered", "research lane",
"diagnostic" and "not adopted" labels are preserved as recorded. The PLAN §F IDs that have no entry are cross-referenced in
"S4.19 cross-references" below; they are not entries.

## S4.19 cross-references: PLAN §F IDs without a register entry (S419-D1, option A; 2026-12-22)

*[2026-12-22, S4.19]* One row per PLAN §F ID that has no register entry (S419-D1, option A). A row is not extraction, reference verification, adoption, admission, implementation, certification or enablement. Statuses are those of the governing record. EQ-DIAG-8's row records owner decision S419-D6 (option C), which is distinct from S419-D1: it settles the diagnostic's inclusion, and it creates no entry and no status upgrade.

| §F ID (PLAN line) | PLAN description | Governing record | Recorded status | Destination | Outstanding dependency |
|---|---|---|---|---|---|
| EQ-CMA-1 (l. 419) | Historical ERP + r_f | `S4_UPSTREAM_INVENTORY.md` CMA-1 (l. 69, 81) | Registered (S4.15) | S9b | "+ r_f" is a conversion: μ is excess of cash (S46-D1); geometric or arithmetic and horizon to be declared |
| EQ-CMA-2 (l. 420) | Regime-conditional ERP | `S4_UPSTREAM_INVENTORY.md` CMA-2 (l. 70, 82) | Registered (source gap) | S9b with S9a | No primary source located; point-in-time regime history |
| EQ-CMA-3 (l. 421) | Grinold–Kroner building blocks | `S4_UPSTREAM_INVENTORY.md` CMA-4 (l. 72). §F's EQ-CMA-3 is the inventory's CMA-4; the inventory's CMA-3 (BL equilibrium) is EQ-BL-1 | Registered (source gap) | S9b | Gordon 1959 and Grinold & Kroner 2002 MISSING |
| EQ-CMA-4 (l. 422) | CAPE-implied ERP | `S4_UPSTREAM_INVENTORY.md` CMA-5 (l. 73) | Registered (source gap) | S9b | Campbell & Shiller 1998 MISSING |
| EQ-CMA-5 (l. 423) | Confidence-weighted auto-blend; judge bound | `S4_UPSTREAM_INVENTORY.md` CMA-7 (l. 75) | Registered | S9b | Only after UE-6; inputs per UE-5. The inventory's CMA-6 (survey) has no §F ID |
| EQ-DIAG-1 (l. 424) | Ex-ante volatility | `S4_CRO_CONTRACT.md` §6.1 (l. 190) | CRO field (S4.16 DONE; document DRAFT; at G4 registered for S12, not approved) | S4.20, S12 | P-SEC: unavailable until RO-2 (S10, RQ-14) |
| EQ-DIAG-2 (l. 425) | VaR and ES | `S4_CRO_CONTRACT.md` §6.3 (l. 204) | As EQ-DIAG-1 | S4.20, S12 | Estimator per S10; BCP-5 caution |
| EQ-DIAG-3 (l. 426) | Max drawdown | `S4_CRO_CONTRACT.md` §6.2 (l. 195) | As EQ-DIAG-1 | S4.20, S7, S12 | Computed under the S7 protocol; sampling uncertainty contingent on ADR-0027 D4.1 |
| EQ-DIAG-4 (l. 427) | Concentration (HHI, effective N per Meucci 2009) | `S4_CRO_CONTRACT.md` §6.4 (l. 213) | As EQ-DIAG-1. The field is inverse HHI, named so; Meucci's ENB not adopted (S416-D8 row 7; C-2) | S4.20, S12 | §F's "per Meucci 2009" differs from the adopted field; recorded, not changed |
| EQ-DIAG-5 (l. 428) | Tracking error | `S4_CRO_CONTRACT.md` §6.7 (l. 248) | As EQ-DIAG-1 | S4.20, S12 | Missing-benchmark convention; P-SEC unavailable (F-11) |
| EQ-DIAG-6 (l. 429) | Risk contributions | `S4_CRO_CONTRACT.md` §6.5 (l. 219) | As EQ-DIAG-1 | S4.20, S12 | — |
| EQ-DIAG-7 (l. 430) | Factor tilts | `S4_CRO_CONTRACT.md` §6.8 (l. 254) | As EQ-DIAG-1; unavailable until RO-8 (S10, F-4); agent-facing factor regression DEFERRED (RQ-59) | S10, S4.20 | RO-8 |
| EQ-DIAG-8 (l. 431) | Diversification ratio | Owner decision S419-D6 (option C, 2026-12-22); mathematical authority EQ-RS-3 (Choueifaty & Coignard 2008; PC-C4's objective); dated cross-reference `S4_CRO_CONTRACT.md` §6.9 | Not a CRO field at S4.16 (historical omission). Inclusion as a contextual CRO and candidate-card diagnostic approved 2026-12-22. Field not yet specified; not extracted here, since EQ-RS-3 is the entry | S4.20 (field contract); S4.23/S4.24 (implementation verification); S12 (any scoring role) | w/p field binding and reporting; applicability (long-only, σ(w) > 0; long–short separately); failure semantics under the S4.16 result kinds. No weight, threshold, veto or admission rule |
| EQ-ENS-1 (l. 432) | Simple average | `S4_CIO_INVENTORY.md` §4.3, ENS-1 (l. 355) | NOT EXTRACTED / NOT VERIFIED; no register entry (CIO l. 337); registered for S12 | S12 | The input matrix (CIO §3.3); duplicates gain weight by count (§5.6) |
| EQ-ENS-2 (l. 433) | Inverse-TE weighting | `S4_CIO_INVENTORY.md` §4.3, ENS-2 (l. 371) | As EQ-ENS-1 | S12 | The reference (benchmark, centroid or other; CIO l. 379); ANG's illustrative use confers no status |
| EQ-ENS-3 (l. 434) | Sharpe weighting | `S4_CIO_INVENTORY.md` §4.3, ENS-3 (l. 389) | As EQ-ENS-1 | S12, S7 | ANG gives no formula; floor, window and protocol (S7); whether uncertainty in ŜR enters |
| EQ-ENS-4 (l. 435) | Meta-optimisation over PC portfolios | `S4_CIO_INVENTORY.md` §4.3, ENS-4 (l. 405) | As EQ-ENS-1 | S12 | Objective unspecified; variants (i) (authoritative μₑ, Σ) and (ii) (backtest moments); constraints, solver, tie-breaking |
| EQ-ENS-5 (l. 436) | Regime-conditional weights | `S4_CIO_INVENTORY.md` §4.3, ENS-5 (l. 428) | As EQ-ENS-1 | S12, S9a | The mapping is unspecified; the regime method (RQ-11, S9a); variant (iii)'s use of the composite |
| EQ-ENS-6 (l. 437) | Composite-score weights | `S4_CIO_INVENTORY.md` §4.3, ENS-6 (l. 446) | As EQ-ENS-1 | S12 | The DEL-4 composite and the S12 scoring composite; g; normalisation; which score |
| EQ-ENS-7 (l. 438) | Trimmed mean | `S4_CIO_INVENTORY.md` §4.3, ENS-7 (l. 466) | As EQ-ENS-1 | S12 | Trimming fraction unspecified; variant; metric and reference; ties; for (b), the budget repair |
| EQ-DEL-1 (l. 439) | Modified Borda | `S4_DELIBERATION_REQUIREMENTS.md` DEL-3 (l. 705; §6.1–6.2, l. 493, 510); S417-D1 (l. 910) | Registration and metadata established; adoption and values not | S12 | Tie-breaking and ballot validation unspecified (l. 705) |
| EQ-DEL-2 (l. 440) | Normalisation and vote/metric blend | `S4_DELIBERATION_REQUIREMENTS.md` DEL-4 (l. 706; §6.3, l. 519; L-a l. 523) | As EQ-DEL-1 | S12 | Min–max normalisation inferred (l. 706) |
| EQ-DEL-3 (l. 441) | Diversity-constraint selection | `S4_DELIBERATION_REQUIREMENTS.md` DEL-5 (l. 707; §6.4, l. 530; S-a l. 534) | As EQ-DEL-1 | S12 | — |

---

## S4.5 entries — heuristics (`S4_HEURISTICS.md`)

**Family header (S4.19, 2026-12-22).** Applies to EQ-H-1 … EQ-H-T unless the entry states otherwise.
- **Notation:** canonical per §0. w = risky mix (1′w = 1, before the exposure rule); p = final portfolio, cash p₀ = 1 − 1′p.
  Source-notation maps:
  - DGU: x_t → p (the MV rule's final weights); eq. (1) x_t/|1′x_t| → w (the p → w normalisation); R_t → r; M → T; k, h (eqs. 25, 27) → k_DGU, h_DGU.
  - Sharpe: P → r_f; B_ig → β_ig; λ (in μ = λΣw_m) → γ (BL's δ, EQ-BL-1).
  - KO: ω̂_it → w_i; ω_{i,t}, ω̃_{i,t} (eqs. 5–6) → p_{i,t}, p̃_{i,t}; window L → ℓ; D → V = Dg(Σ); ρ → ρ₁₂ (an entry of C).
  - MM: f local; c → c_MM; α, β, ε (eq. 3) → α_MM, β, ε (α_MM is a spanning intercept, not Grinold's α).
  - S45-D1 engine form: s_t → k_t (A5's own exposure, EQ-SPLIT-1 exception); b → w_base (the base risky mix: A2, or A1 as declared fallback); w_t = s_t·b → p_t = k_t·w_base; σ* → σ*_{A5}.
- **Units and period:** weights are dimensionless (w: fraction of the risky mix; p: fraction of wealth). Moments are per period of the problem; DGU's and MM's examples are monthly. Annualisation is stated per entry (EQ-H-4a fn. 11).
- **Return basis (D5):**
  - currency: numéraire, unresolved → S5, RQ-07 (RO-1);
  - hedging: per the data contract (S5/S6), with inputs on one common basis;
  - horizon: the problem's period (P-STRAT for A1–A4; P-SHORT for A5's σ̂_t);
  - arithmetic per-period returns;
  - nominal;
  - excess over r_f (S46-D1), except EQ-H-T's drift, which uses total returns, and EQ-H-1, H-2 and H-3a's example, which need no return input.
- **Risk objects:** Σ of the problem, consumed by ID (ADR-0027 D3.1, OD): RO-1 for A3, A4 and the diagnostics; RO-3 for A5's σ̂_t. A3 and A4 use only Dg(Σ). Under S419-D2, R_{θ_R} preserves Dg(Σ).
- **Shared assumptions and constraints:** risky assets only (S45-D4); long-only and fully invested by construction (A1–A4); Policy Statement bounds by post-processing (S4.20).
- **Parameter authority:** S45-D1 … S45-D4; S46-D1 (cash rate). No agent-selectable parameters.
- **Source versions:** DGU 2009, Sharpe 1964, MM 2017 published. KO is the working version of 9 May 2010 (accepted under D-3; the JFQA 2012 version governs; differences unchecked) for EQ-H-3, EQ-H-3a and EQ-H-T's KO part.

## EQ-H-1 Equal weight (PC-A1)

- **Source equation and page:** DGU 2009 §1.1, p. 1922: "holding a portfolio weight w^ew_t = 1/N in each of the N risky assets". No equation number. Relative weights are defined in eq. (1), p. 1921: w_t = x_t / |1′_N x_t|.
- **Source notation:** w^ew_t; x_t = weights in the N risky assets, with 1 − 1′x_t in the risk-free asset; R_t = excess returns.
- **Canonical:** w_{i,t} = 1/N, i = 1 … N; w_{0,t} = 0 unless a cash allocation is set outside the method (decision S45-D4).
- **Dimensions:** N × 1. **Units:** fraction of wealth.
- **Assumptions:** none about returns. "Does not involve any optimization or estimation and completely ignores the data" (p. 1922).
- **Constraints:** long-only and fully invested by construction. Policy Statement bounds are not native (post-processing; S4.20).
- **Parameter authority:** no method parameters. N is set by the universe (S5): system/user.
- **Limiting cases:** N = 1 → w = 1. Rebalancing to 1/N each period trades because prices drift (w̃ ≠ 1/N; DGU p. 1929).
- **Numerical tests:** sum, positivity, permutation equivariance; eq. (1) sign preservation (`s45_equal_weight_dgu.py`).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: DGU 2009, published (md5 1e7d229fda18); §1.1 p. 1922 wording and eq. (1) p. 1921 as printed. No version qualifier.
  - Source notation → canonical: w^ew_t → w = (1/N)1, the risky mix. The entry's w_{0,t} reads as p₀: the method sets no cash; cash comes from EQ-SPLIT-1's k (S47-D6 item 3) or a Policy Statement allocation (S45-D4). Otherwise inherits: family header.
  - Dimensions: N × 1 · Units: fraction of the risky mix; fractions of wealth are p = k·w · Basis: free (no return input).
  - Assumptions · Constraints · Parameter authority · Limiting cases · Numerical tests: explicit.
  - Evidence: script cited; assertions verify the construction and eq. (1)'s normalisation (`s45_equal_weight_dgu.py` l. 13, 16); source re-checked; reference verification recorded (S4.5 §5, PASS). Status: EXTRACTED · VERIFIED, as recorded.
  - Research disposition: none. ANG-44 (S45-D4) and ANG-45 (framing) consistent.

## EQ-H-1a 1/N optimality condition

- **Source:** DGU §1.1, p. 1922: 1/N is the strategy that "does estimate the moments … but imposes the restriction that μ_t ∝ Σ_t 1_N", i.e. expected returns proportional to total risk.
- **Canonical:** Σ^{-1}μ / 1′Σ^{-1}μ = 1/N ⇔ μ = kΣ1, k > 0.
- **Use:** a diagnostic. 1/N is the MV portfolio exactly when the CMA vector is proportional to each asset's covariance with the 1/N portfolio. S4.16 can report how far the CMAs are from this condition.
- **Numerical tests:** 200 random Σ: equality when μ = kΣ1; inequality after a perturbation of μ.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: DGU p. 1922 ("μ_t ∝ Σ_t 1_N") as printed.
  - Source notation → canonical: "μ = kΣ1, k > 0" reads as μ ∝ Σ1 with a positive constant; that local k is not the exposure k.
  - Dimensions: μ N × 1, Σ N × N · Units: μ per period, Σ per period²; the condition is scale-free · Basis: μ and Σ in excess of r_f on one period (R-B3); Σ = the problem's Σ.
  - Assumptions: explicit, plus Σ invertible and 1′Σ⁻¹μ ≠ 0 (implicit in the canonical form) · Constraints: n/a (unconstrained identity) · Parameter authority: n/a (diagnostic) · Limiting cases: n/a (an equivalence) · Numerical tests: explicit.
  - Evidence: assertions l. 22–24; source re-checked; S4.5 §5 PASS. Status: EXTRACTED · VERIFIED, as recorded.
  - Research disposition: diagnostic for S4.16 (unchanged).

## EQ-H-1b Critical estimation window (DGU Proposition 1)

- **Source equations and pages:**
  - Utility U(x) = x′μ − (γ/2)x′Σx, eq. (18), p. 1937.
  - Expected loss L(x*, x̂) = U(x*) − E[U(x̂)], eq. (21).
  - Critical window M*_mv = inf{M : L_mv < L_ew}, eq. (22), p. 1938.
  - Conditions (23)–(27), p. 1938, with S²* = μ′Σ^{-1}μ and S²_ew = (1′μ)²/1′Σ1:
    - (23) μ unknown, Σ known: S²* − S²_ew − N/M > 0.
    - (24) μ known, Σ unknown: kS²* − S²_ew > 0, with k = (M/(M−N−2))·(2 − M(M−2)/((M−N−1)(M−N−4))) < 1 (eq. 25).
    - (26) both unknown: kS²* − S²_ew − h > 0, with h = NM(M−2)/((M−N−1)(M−N−2)(M−N−4)) (eq. 27).
- **Assumptions:** i.i.d. jointly normal excess returns; μ̂ ~ N(μ, Σ/M) and MΣ̂ ~ W(M−1, Σ), independent (p. 1937); the sample-based MV rule (1/γ)Σ̂^{-1}μ̂. 1/N is compared at its optimal scale.
- **Units:** Sharpe ratios per period (monthly in DGU); M in periods.
- **Domain:** M > N + 4.
- **Use:** a diagnostic only, for S4.6, S4.16 and S7. It is not a method and not a selection rule.
- **Numerical tests (`s45_equal_weight_dgu.py`):**
  - All 15 critical windows stated in the text and abstract are reproduced. Case 3 examples:
    - panel B (S* = 0.40, S_ew = 0.10): 270 / 534 / 1061 months for N = 25 / 50 / 100, vs 270 / 530 / 1060 in the text (p. 1940);
    - panel E (S* = 0.15, S_ew = 0.12): 3239 / 6470, vs "more than 3000" / "more than 6000" (p. 1941) and "around 3000" / "about 6000" (abstract).
  - Monte Carlo (400,000 draws, N = 3, M = 60) of E[U(x̂)] matches (S²* − N/M)/2γ, kS²*/2γ and (kS²* − h)/2γ within 4 standard errors. A 10% error in h would sit about 46 standard errors away.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: DGU eqs. (18), (21) p. 1937; eqs. (22)–(27) p. 1938, as printed.
  - Source notation → canonical: x → p (the sample MV rule's final weights); M → T (estimation window, periods); k, h (eqs. 25, 27) → k_DGU, h_DGU, which are source constants: h_DGU is not the horizon multiple h and k_DGU is not the exposure k. γ is DGU's utility risk aversion; 1/N is compared at its optimal scale, so γ cancels in the loss comparison.
  - Dimensions: S*, S_ew scalars · Units: Sharpe ratios per period (monthly in DGU); T in periods · Basis: excess returns; i.i.d. jointly normal (source assumption).
  - Assumptions · Constraints (domain T > N + 4) · Parameter authority (n/a: diagnostic) · Limiting cases · Numerical tests: explicit.
  - Scope: the closed forms hold for the raw sample estimators (μ̂, Wishart Σ̂). They are not claimed for Σ₀ = R_{θ_R}(Σ̂) (S419-D2) or any other estimator.
  - Evidence: assertions reproduce all 15 critical windows (deterministic; `s45_equal_weight_dgu.py` l. 34–46) and the Figure 1 ordering (l. 47–49). The Monte Carlo agreement (l. 62–64) is a seeded consistency check, not a proof. Source re-checked; S4.5 §5 PASS. Status: EXTRACTED · VERIFIED (reproduces the paper), as recorded.
  - Research disposition: diagnostic for S4.6, S4.16 and S7; not a selection rule (unchanged).

## EQ-H-2 Capitalisation weight (PC-A2)

- **Source equation and page:** none. ANG cites Sharpe (1964) for "market-cap weight". Sharpe derives the capital market line (Part III, pp. 433–436) and the linear relation between expected return and B_ig for any efficient combination g (fns. 22, 25, 26, pp. 438–441).
  - Sharpe never mentions market capitalisation or a market portfolio.
  - p. 435: the theory "does not imply that all investors will hold the same combination" (fn. 19 sets this against Tobin's unique optimum).
  - The step from the efficient combination g to a capitalisation-weighted portfolio rests on market clearing under homogeneous expectations. That step is not in this source (ANG-43).
- **Canonical:** w_{i,t} = m_{i,t} / Σ_j m_{j,t}, i = 1 … N.
- **Dimensions:** N × 1. **Units:** fraction of wealth (currency units cancel).
- **Assumptions:** capitalisations exist and are measurable for every asset class in the universe. For asset classes they are proxies (index float-adjusted market value, amount outstanding for bonds, and so on), set by the data contract (S6). Cash has no capitalisation in this sense (S45-D4).
- **Constraints:** long-only and fully invested by construction.
- **Parameter authority:**
  - the capitalisation source and proxy per asset class: user-authorised data-contract choice (S45-D3);
  - the numbers: system-estimated data;
  - no agent-selectable parameters.
- **Limiting cases:** between issuance and redemption events, the drifted weights equal the next cap weights, so turnover is zero.
- **Numerical tests (`s45_market_cap.py`):**
  - invariants; invariance to the currency unit;
  - 120 months of buy-and-hold with turnover < 1e-12;
  - an issuance event produces exactly 2g(1 − w_j)/(1 + g) turnover.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Sharpe 1964, published (md5 75ba440f7d6d); Part III pp. 433–436; the p. 435 quotation and fn. 19 (p. 435); fns. 22 (p. 438), 25 (p. 439) and 26 (begins p. 440), as printed. The source gives no weighting rule (ANG-43), as the entry states.
  - Source notation → canonical: m_{i,t} (capitalisation, local); w = risky mix. Otherwise inherits: family header.
  - Dimensions: N × 1 · Units: fraction of the risky mix · Basis: free; currency units cancel (verified).
  - Assumptions · Constraints · Parameter authority · Limiting cases · Numerical tests: explicit.
  - Evidence: assertions (`s45_market_cap.py` l. 16, 25, 28); source re-checked; S4.5 §5 PASS. Status: EXTRACTED · VERIFIED, as recorded.
  - Research disposition: none. ANG-43 and ANG-46 (S45-D3; partition at S5) consistent.

## EQ-H-2a Reverse optimisation and Sharpe's linear relation

- **Source:** Sharpe 1964 fn. 25, p. 439: B_ig = −P/(E_Rg − P) + E_Ri/(E_Rg − P), i.e. E(R_i) = P + B_ig[E(R_g) − P], where P = pure rate and B_ig = slope of R_i on R_g. fn. 26 (p. 441): any efficient combination may serve as g.
- **Canonical:** with g = w_m and μ = λΣw_m:
  - Σ^{-1}μ / 1′Σ^{-1}μ = w_m;
  - μ_i = β_im·(w_m′μ), with β_im = (Σw_m)_i / (w_m′Σw_m).
- **Use:** this identity makes PC-A2 the mean–variance portfolio whenever the CMAs equal equilibrium returns. It is the same identity behind Black–Litterman's Π = δΣw_mkt (EQ-BL-1; He & Litterman reproduced at S4.4).
- **Numerical tests:** 200 random (Σ, w_m, λ) cases, exact to 1e-10 (`s45_market_cap.py`).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: fn. 25 p. 439; fn. 26 begins on p. 440, with the argument continued in the text on p. 441. The entry's "fn. 26 (p. 441)" reads as pp. 440–441.
  - Source notation → canonical: P (pure rate) → r_f; B_ig → β_ig; λ in μ = λΣw_m → γ (the equilibrium risk-aversion scalar; BL's δ in EQ-BL-1; source symbols kept); μ in excess of P → μ in excess of r_f.
  - Dimensions: μ, β N × 1 · Units: μ per period; β dimensionless · Basis: excess over r_f; μ and Σ on one period; Σ = the problem's Σ.
  - Assumptions: Σ invertible, γ > 0 (implicit) · Constraints: n/a (unconstrained identity) · Parameter authority: n/a · Limiting cases: n/a (identity) · Numerical tests: explicit.
  - Evidence: assertions l. 34–36 (tangency = w_m; the linear relation); source re-checked; S4.5 §5 PASS. Status: EXTRACTED · VERIFIED, as recorded.
  - Research disposition: link to EQ-BL-1 (unchanged).

## EQ-H-3 Volatility timing VT(η) (PC-A3, PC-A4)

- **Source equation and page:** Kirby & Ostdiek eq. (14), printed p. 14 (working version 9 May 2010; the JFQA 2012 version governs, D-3; differences unchecked).
  - Source form: ω̂_it = (1/σ̂²_it)^η / Σ_i (1/σ̂²_it)^η, η ≥ 0.
  - σ̂_it = "estimated conditional volatility of the excess return".
- **Canonical:** w_{i,t} = σ_{i,t}^{−2η} / Σ_j σ_{j,t}^{−2η}.
  - PC-A3 inverse volatility: η = ½.
  - PC-A4 inverse variance: η = 1.
- **Dimensions:** N × 1. **Units:** fraction of wealth; invariant to the variance unit.
- **Assumptions:** only the diagonal of Σ is used. Correlations are ignored by design, "an aggressive form of shrinkage" (p. 14). No μ, no optimisation, no matrix inversion.
- **Constraints:** long-only, fully invested; weights strictly positive.
- **Parameter authority:**
  - η: fixed per method (A3 ½, A4 1; S45-D2);
  - σ_{i,t}: system-estimated, from the diagonal of the authoritative risk model (ADR-0027 D3). KO used 120-month rolling sample variances of monthly excess returns, rebalanced monthly (§3.1, p. 16; §5.1, p. 23). That is their implementation, not a requirement of the method.
- **Limiting cases (p. 14):**
  - η = 0 → 1/N (EQ-H-1);
  - η → ∞ → all weight on the lowest-volatility asset;
  - weight ratio w_i/w_j = (σ_j²/σ_i²)^η.
- **Numerical tests (`s45_volatility_timing_ko.py`):**
  - sum, positivity, permutation equivariance, scale invariance, monotonicity in σ;
  - limits at η = 0 and η = 400;
  - the eq. (13) worked example (p. 14);
  - the cash-degeneracy demonstration for S45-D4: with illustrative volatilities 16/18/6/7/15% and a 0.5%-volatility cash-like asset, A3 puts 80.2% and A4 98.5% in cash.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: reconciled against the KO working version of 9 May 2010 (md5 8da209076a0e), accepted under D-3 (SRCINV l. 189). The JFQA 47(2) 2012 version governs; published-version differences unchecked. As printed: eq. (14) and the two quotations on p. 14; L = 120 on p. 16 (§3.1); η = 1 as baseline, with η = 2 and 4, on p. 23 (§5.1).
  - Source notation → canonical: ω̂_it → w_i; σ̂_it → σ_{i,t} = √Σ_ii of the problem's Σ; KO's window L → ℓ = 120 months (not the leverage cap L).
  - Dimensions: N × 1 · Units: fraction of the risky mix; invariant to the variance unit · Basis: volatility of excess returns (source-declared); in FinSol, the diagonal of RO-1, in excess of the numéraire cash rate.
  - Assumptions · Constraints · Parameter authority · Limiting cases · Numerical tests: explicit.
  - Interaction: R_{θ_R} preserves Dg(Σ), so VT(η) is unchanged by S419-D2 (VERIFIED-DERIVATION).
  - Evidence: assertions (`s45_volatility_timing_ko.py` l. 20–26, 70); source re-checked (working version); S4.5 §5 PASS. Status: EXTRACTED · VERIFIED, as recorded; the D-3 qualifier is preserved.
  - Research disposition: ANG-13 resolved (a); S45-D2 fixed exponents (unchanged).

## EQ-H-3a VT(1) is minimum variance under a diagonal Σ

- **Source:** KO eq. (12), p. 13; eq. (13), p. 14 (N = 2, with correlation ρ).
  - Worked example: σ₁ = σ₂ gives (½, ½). If σ₁ doubles, the weights become (0, 1) at ρ = ½ and (1/5, 4/5) at ρ = 0.
- **Canonical:** argmin_w w′Dw s.t. 1′w = 1, with D = diag(Σ), equals VT(1).
- **Use:** PC-A4 is GMV (PC-C1, S4.11) with the off-diagonals set to zero. This relation feeds S4.11's minimum-variance record and S4.13's risk-dependency inventory (A4 needs only the variances).
- **Numerical tests:**
  - 50 numerical QP solves (SLSQP) agree with VT(1) to 1e-7;
  - eq. (13) reproduces both stated weight vectors;
  - VT(1) equals eq. (13) at ρ = 0.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: KO eq. (12) p. 13 and eq. (13) p. 14, as printed (working version; D-3 as for EQ-H-3).
  - Source notation → canonical: D = diag(Σ) → V = Dg(Σ); KO's ρ (N = 2) → ρ₁₂, an entry of C.
  - Dimensions · Units · Basis: inherit EQ-H-3.
  - Assumptions: explicit (diagonal Σ) · Constraints: budget only. VT(1) is strictly positive, so a long-only restriction does not bind (VERIFIED-DERIVATION) · Parameter authority: inherits EQ-H-3 (η = 1, S45-D2) · Limiting cases: the N = 2 examples, explicit · Numerical tests: explicit.
  - Evidence: assertions l. 34, 51–53; source re-checked (working version); S4.5 §5 PASS. Status: EXTRACTED · VERIFIED, as recorded; D-3 qualifier preserved.
  - Research disposition: feeds PC-C1 and the S4.13 inventory (unchanged).

## EQ-H-4 Volatility-managed scaling (PC-A5)

- **Source equations and pages:** Moreira & Muir 2017.
  - eq. (1), p. 1616: f^σ_{t+1} = (c / σ̂²_t(f)) · f_{t+1}. Here f is the excess return of a buy-and-hold portfolio, and c is chosen "so that the managed portfolio has the same unconditional standard deviation as the buy-and-hold portfolio". c uses the full sample; fn. 6: c does not affect the Sharpe ratio.
  - eq. (2), p. 1616: σ̂²_t = RV²_t = Σ_{d=1/22}^{1} (f_{t+d} − Σ_{d=1/22}^{1} f_{t+d}/22)².
  - Motivation (p. 1616): w*_t ∝ E_t[f_{t+1}]/σ²_t. Volatility "does not predict returns", so inverse variance approximates the conditional risk–return trade-off.
  - Multifactor (eq. 5, p. 1621): the same scaling applied to the in-sample MVE combination b′F_{t+1}, with b static.
- **Source inconsistency (MM-1).**
  - As printed, eq. (2) sums the days t + 1/22, …, t + 1, which are the days of the month being scaled. The text says "the previous month's realized variance" (p. 1616), and a real-time strategy requires F_t-measurability.
  - **V0 (implemented) = the text's meaning:** RV² of month t's 22 daily returns scales month t+1.
  - The literal reading is look-ahead (`s45_volatility_managed_mm.py` shows the weight moving with the scaled month's own data).
- **Variants reported by MM** (market portfolio; Table IV, p. 1625; Table V, p. 1626; |Δw| = average absolute monthly weight change; α in % p.a.):

  | Weight | Description | \|Δw\| | α Table IV | α Table V | Break-even cost | Sharpe | Weights P50 / P99 |
  |---|---|---|---|---|---|---|---|
  | c/RV²_t | Baseline | 0.73 | 4.86 | 4.86 | 56 bp | 0.52 | 0.93 / 6.39 |
  | c/RV_t | Realized vol | 0.38 | 3.85 | 3.30 | 84 bp | 0.53 | 1.23 / 3.36 |
  | c/E_t[RV²_{t+1}] | AR(1) on log variance | 0.37 | 3.30 | 3.85 | 74 bp | 0.51 | 1.11 / 4.58 |
  | min(c/RV²_t, 1) | No leverage | 0.16 | 2.12 | 2.12 | 110 bp | 0.52 | 0.93 / 1 |
  | min(c/RV²_t, 1.5) | — | 0.16 | 3.10 | 3.10 | 161 bp | 0.53 | 0.93 / 1.5 |

  - **MM-2 (source inconsistency):** the α values of the 1/RV and expected-variance rows are swapped between Table IV and Table V. The data needed to tell which is right are not in hand. Not material to our specification, because no α is used as a parameter.
  - **c in the capped variants:** not stated in the text. Table V's P50 of 0.93 for both capped variants equals the baseline's, which implies the baseline c is used before capping.
- **Engine form V1 (owner decision S45-D1, 2026-10-08):** for a base portfolio b (1′b = 1, long-only):
  - risky scale s_t = min(σ* / σ̂_t(b), L);
  - weights w_t = s_t·b, cash w_{0,t} = 1 − s_t.
  - σ̂_t(b) = √(b′Σ̂_t b) is the ex-ante volatility of b from the short-horizon authoritative risk model (ADR-0027 D3).
  - With L ≤ 1, cash is non-negative.
  - Compared with V0, V1 makes three changes:
    1. 1/σ instead of 1/σ², so ex-ante volatility equals σ* whenever the cap does not bind;
    2. an ex-ante target in place of the ex-post c;
    3. a leverage cap with a cash residual.
- **Dimensions:** s_t scalar; w_t N × 1. **Units:** σ* and σ̂_t on the same horizon (e.g. annualised).
- **Assumptions:**
  - V0: volatility is persistent and does not predict returns (p. 1617).
  - V1: the same, plus a declared risk target.
- **Constraints:** with L ≤ 1, long-only plus cash. Policy Statement asset bounds apply to s_t·b, so post-processing is needed if the bounds bind (S4.20).
- **Parameter authority (V1):**
  - σ*: system-estimated, the long-run volatility of b from the long-horizon risk problem (S45-D1). *[2026-10-08]* The draft classed σ* as user-authorised; the owner accepted the system-estimated target. The Policy Statement's risk controls (`S2_RISK_PREFERENCE_RESEARCH.md`; `INV.volatility_range`) apply to the final portfolio, not inside A5.
  - L: user-authorised, min(1, effective `POL.leverage` maximum) (narrowed by account capability, FX-06 / FX2-18).
  - b: A2 market cap; A1 as the declared fallback while S45-D3 is open (S45-D1).
  - σ̂_t: system-estimated (risk model).
  - Exponent (1 vs 2): S45-D1.
  - Rebalancing frequency: S13.
  - Nothing is agent-selectable.
- **Limiting cases:**
  - σ̂_t constant → constant exposure (A5 = scaled b);
  - L → ∞ with exponent 2 → MM V0;
  - cap binding in calm periods → ex-ante volatility L·σ̂_t < σ*.
- **Numerical tests (`s45_volatility_managed_mm.py`; synthetic daily data with persistent stochastic volatility):**
  - c ex post gives sd(f^σ) = sd(f);
  - fn. 6 invariance;
  - no look-ahead in V0, and the literal eq. (2) fails;
  - Table IV variants well defined; the inverse-variance leverage tail is heavier than inverse volatility's (P99/P50 7.6 vs 2.8 here; Table V gives 6.39/0.93 = 6.9 vs 3.36/1.23 = 2.7);
  - oracle-volatility check (400,000 periods): under 1/σ scaling, risk is the same in high- and low-volatility terciles (ratio 1.000). Under 1/σ², the ratio is 0.43, so risk falls when volatility rises. Sharpe ordering 1/σ² > 1/σ > unscaled when the mean is constant;
  - V1: weights in [0, L], cash ≥ 0, and realised volatility σ* (±2%) where the cap does not bind.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: MM 2017, published (md5 4e9dbe517e91). As printed: eqs. (1)–(2), the c-wording and the motivation on p. 1616; eq. (5) p. 1621; Tables IV and V on pp. 1625–1626. Page correction: the V0 assumption "volatility is highly variable, persistent, and does not predict returns" is printed on p. 1616; the Assumptions line's "(p. 1617)" reads as p. 1616.
  - Source notation → canonical: MM's c → c_MM. S45-D1 engine form: s_t → k_t (A5's own exposure; EQ-SPLIT-1 exception); b → w_base (base risky mix, 1′w_base = 1: A2, or A1 as declared fallback); w_t = s_t·b → p_t = k_t·w_base; w_{0,t} = 1 − s_t → p_{0,t} = 1 − k_t; σ* → σ*_{A5} (A5's own target, S45-D1; distinct from the engine σ* of EQ-SPLIT-1 and C-09); σ̂_t(b) → σ̂_t(w_base) = √(w_base′Σ_t w_base) on RO-3; L as A5 defines it, min(1, effective POL.leverage maximum).
  - Dimensions · Units · Basis: explicit; excess returns; P-SHORT for σ̂_t.
  - Assumptions (page as corrected above) · Constraints · Parameter authority · Limiting cases · Numerical tests: explicit.
  - Interaction: if RO-3's estimator is the raw sample covariance, σ̂_t is computed on R_{θ_R}(Σ̂) (S419-D2), and σ̂_t² = w_base′Σ̂w_base − 2θ_R Σ_{i<j} w_i w_j Σ̂_ij. RO-3's estimator is unresolved → S10. Reach is by risk dependency; no record edit.
  - Evidence: assertions (`s45_volatility_managed_mm.py` l. 27–34, 46–62); source re-checked; S4.5 §5 PASS. Status: EXTRACTED · VERIFIED (V1 decided: S45-D1), as recorded. MM-1 and MM-2 preserved.
  - Research disposition: ANG-14 sharpened (S45-D1); unchanged.

## EQ-H-4a Spanning alpha and Sharpe expansion (diagnostic)

- **Source:**
  - eq. (3), p. 1617: f^σ_{t+1} = α + βf_{t+1} + ε_{t+1};
  - p. 1620: SR_new = √(SR²_old + (α/σ_ε)²);
  - eq. (4), p. 1621: ΔU_MV = (SR²_new − SR²_old)/SR²_old;
  - annualisation: monthly appraisal ratio × √12 (fn. 11).
- **Published example:** scaled momentum, α = 12.5, RMSE "around 50", appraisal 0.875 (p. 1620). This implies RMSE = 12.5·√12/0.875 = 49.5, consistent.
- **Use:** in-sample diagnostic for S4.16 and S7. Not a selection rule (I-9).
- **Numerical tests:** the identity holds exactly in sample with consistent (ddof = 0) moments. On the synthetic series: SR 0.19 → 0.35 annualised (synthetic, not evidence).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: eq. (3) p. 1617; the SR_new expression, the example and fn. 11 on p. 1620; eq. (4) p. 1621, as printed.
  - Source notation → canonical: α, β, ε → α_MM (spanning intercept; not Grinold's α), β, ε; SR_old and SR_new local; appraisal ratio α_MM/σ_ε.
  - Dimensions: scalars · Units: monthly. Annualising by √12 (fn. 11) presumes serially uncorrelated monthly terms (source practice; ASSUMED) · Basis: excess returns.
  - Assumptions · Constraints (n/a: regression identity) · Parameter authority (n/a: diagnostic) · Limiting cases (n/a: identity) · Numerical tests: explicit.
  - Evidence: the identity is asserted in sample (l. 39), as is the p. 1620 example (l. 41); source re-checked; S4.5 §5 PASS. Status: EXTRACTED · VERIFIED, as recorded.
  - Research disposition: in-sample diagnostic for S4.16 and S7; not a selection rule (I-9; unchanged).

## EQ-H-T Turnover including the cash leg (shared)

- **Source:**
  - KO eq. (5), p. 6: w̃_{i,t} = ω_{i,t−1}(1 + R_{i,t}) / [Σ_i ω_{i,t−1}(1 + R_{i,t}) + (1 − Σ_i ω_{i,t−1})(1 + R_{f,t})].
  - KO eq. (6): τ_t = Σ_i |ω_{i,t} − w̃_{i,t}| + |Σ_i (ω_{i,t} − w̃_{i,t})|.
  - DGU eq. (15), p. 1929: average Σ_j |ŵ_{j,t+1} − ŵ_{j,t+}| over risky assets.
- **Canonical:** τ_t = Σ_{i=0}^{N} |w_{i,t} − w̃_{i,t}|, cash included as i = 0.
- **Identity (verified):**
  - KO's second term equals the change in the cash weight, so KO eq. (6) is the canonical form.
  - For fully invested portfolios the cash term is zero and KO equals DGU.
  - For PC-A5 the cash leg is material and must be counted.
- **Units:** fraction of wealth traded per rebalancing (one-way plus the other side; no halving).
- **Numerical tests:** 200 random cases each, fully invested and with cash (`s45_volatility_timing_ko.py`).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: KO eqs. (5)–(6) p. 6 (working version; D-3 as for EQ-H-3) and DGU eq. (15) p. 1929, as printed.
  - Source notation → canonical: KO ω_{i,t} → p_{i,t} (desired final weights); ω̃_{i,t} → p̃_{i,t} (drifted, before rebalancing); R_{i,t} → R_{i,t} (total return over the period); R_{f,t} → r_{f,t}; DGU ŵ → p (fully invested). Canonical τ_t = Σ_{i=0}^{N} |p_{i,t} − p̃_{i,t}|.
  - Dimensions: scalar · Units: fraction of wealth traded per rebalancing · Basis: the drift uses **total** returns R over the rebalancing interval, not excess returns (R-B6). The cash leg accrues at r_f; where p_{0,t−1} < 0 (borrowing, only where permitted) it accrues at r_b (S46-D1; EQ-SPLIT-1). KO's eq. (5) has one rate; the two-rate reading follows from existing decisions, and no new rule is introduced.
  - Assumptions · Constraints · Parameter authority · Limiting cases · Numerical tests: explicit. The existing test covers non-negative cash only.
  - Evidence: the identity is asserted (`s45_volatility_timing_ko.py` l. 56–65); source re-checked; S4.5 §5 PASS. Status: EXTRACTED · VERIFIED, as recorded.
  - Research disposition: shared by all PC methods (unchanged).

---

## S4.6 entries — mean–variance foundation

Notation: μ = expected returns in excess of the cash rate r_f (decision S46-D1); μ_raw = μ + r_f·1 where a raw form is needed. With Σ invertible: A = 1′Σ⁻¹1, B = 1′Σ⁻¹μ_raw, C = μ_raw′Σ⁻¹μ_raw, D = AC − B² > 0 (Jorion's c, b, a; his d(Y₀) = D/A).

**Family header (S4.19, 2026-12-22).** Applies to EQ-MVO-1 … EQ-MVO-E2 unless the entry states otherwise.
- **Notation:** canonical per §0. The constants A, B, C, D above are local to the S4.6 entries (Jorion's c, b, a, d). This C is a scalar, not the correlation matrix C of §0.
  - In the fully invested problems the decision vector is the risky mix w (1′w = 1).
  - Where a riskless asset is present (EQ-MVO-3), x = Σ⁻¹μ/γ are the final risky holdings p, and w_tan = x/1′x is the risky mix.
  - Homogenisation scalars (EQ-MVO-3a "κ") are κ_h, not the condition number κ(·) of EQ-MVO-E1.
  - Source maps: Markowitz X_i → w_i; Tobin x_i → p_i, r_i → μ_i (excess of cash); Jorion w, λ (eq. 14) → w_J, λ_J (shrinkage weight, prior precision); Jorion A (risk aversion of the Table 2 utility) → local; DGNU λ (eq. 3) → λ (Lagrange multipliers); DGNU δ (1-norm bound) → δ₁; EQ-MVO-4a "σ*²" → σ²_g (the GMV variance), not the engine target σ*.
- **Units and period:** μ per period; Σ per period². γ is per period⁻¹ and scale-dependent (EQ-MVO-1). Ratios of variances are unit-free.
- **Return basis (D5):**
  - currency: numéraire (→ S5, RQ-07);
  - hedging: per the data contract;
  - horizon: the problem's period;
  - arithmetic;
  - nominal;
  - μ in excess of r_f (S46-D1: after-tax, same tax and currency basis as μ); μ_raw = μ + r_f·1 where a raw form is needed; borrowing at r_b.
- **Risk objects:** the problem's Σ (RO-1 for P-STRAT), consumed by ID (ADR-0027 D3.1, OD). Under S419-D2 this is R_{θ_R}(Σ̂) when the estimator is COV-1. The closed forms hold for any PD Σ.
- **Shared assumptions and constraints:** 𝒲 = Policy Statement constraints, applied natively (EQ-MVO-1); long-only as V1 where the PC record says so.
- **Parameter authority:** S46-D1 (r_f, r_b). γ per EQ-MVO-1, read with S47-D6 (scale or frontier role for return-based methods; 07 §5 item 3).
- **Source versions:** all published (Markowitz 1952; Tobin 1958; Sharpe 1964; Jorion 1986; DGU 2009; DGNU 2009; Michaud 1989, JSTOR copy).

## EQ-MVO-1 The mean–variance problem

- **Source equations and pages:**
  - Markowitz 1952: E = Σ X_i μ_i, V = Σ Σ σ_ij X_i X_j, Σ X_i = 1, **X_i ≥ 0** ("we will exclude negative values of the X_i (i.e., short sales)", p. 81). Efficient = "minimum V for given E or more and maximum E for given V or less" (p. 82). Inputs may be "aggregates such as, say, bonds, stocks and real estate" (p. 91).
  - Utility form: DGU eqs. (2)–(3), p. 1922, and eq. (18), p. 1937: max x′μ − (γ/2)x′Σx; Jorion eq. (4), p. 282 (derived utility of mean and variance).
- **Canonical:**
  - risk form: min_w w′Σw s.t. w′μ_raw = m, 1′w = 1, w ∈ 𝒲;
  - utility form: max_w w′μ − (γ/2)w′Σw s.t. 1′w = 1, w ∈ 𝒲;
  - 𝒲 = the Policy Statement constraint set (bounds, group limits, long-only), applied natively as linear constraints.
- **Dimensions / units:** w N × 1 (fraction of wealth); μ per period; Σ per period²; γ per period⁻¹ (scale-dependent: γ's value depends on the units of μ and Σ).
- **Assumptions:** preferences over mean and variance only (Markowitz p. 89–90 discusses the third moment); moments treated as known (the certainty-equivalence step criticised by Jorion pp. 279–281).
- **Parameter authority:**
  - 𝒲: user-authorised (Policy Statement);
  - m or a target volatility, where the risk form is used: user-authorised or derived by a declared rule (per method, S4.7);
  - γ: system-estimated by an accepted calibration method, specific to this formulation and its units (`S2_RISK_PREFERENCE_RESEARCH.md`: model γ is "D (derived)", never a portable investor attribute; RQ-02).
- **Limiting cases:** γ → ∞ gives GMV (EQ-MVO-4); m = m_g gives GMV.
- **Numerical tests:** the utility form lies on the risk-form frontier at m = B/A + D/(Aγ) (`s46_mvo_closed_forms.py`).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Markowitz 1952 pp. 81 (exclusion of short sales), 82, 89–90 (third moment), 91; DGU eqs. (2)–(3) p. 1922 and (18) p. 1937; Jorion eq. (4) p. 282 — as printed.
  - Source notation → canonical: X_i → w_i; DGU x → w in the fully invested forms; inherits: family header.
  - Dimensions · Units: explicit; "w (fraction of wealth)" reads as the risky mix, equal to final weights in the fully invested problem · Basis: inherits.
  - Fields explicit. γ: the formulation's scalar; for return-based methods the engine selects the frontier point at σ* (S47-D6; EQ-SPLIT-1), so γ acts in role (i) (07 §5 item 3).
  - Evidence: `s46_mvo_closed_forms.py` l. 40 (utility form on the risk-form frontier); S4.6 record PASS. Status: EXTRACTED · VERIFIED (S4.6), unchanged.

## EQ-MVO-2 Budget-only frontier; two-fund separation

- **Source:** derivation (`VERIFIED-DERIVATION`). The constants A, B, C, D are Jorion's "efficient set statistics" (Table 1, p. 287).
- **Canonical:**
  - w(m) = [(C − Bm)Σ⁻¹1 + (Am − B)Σ⁻¹μ_raw] / D;
  - σ²(m) = (Am² − 2Bm + C)/D, a parabola in (m, σ²), i.e. a hyperbola in (σ, m);
  - any two distinct frontier portfolios span the frontier: w(m₃) = αw(m₁) + (1 − α)w(m₂), with α = (m₃ − m₂)/(m₁ − m₂).
- **Assumptions:** Σ positive definite; short sales allowed; no riskless asset.
- **Numerical tests:** 40 random problems × 5 targets agree with SLSQP to 1e-6; the variance identity is exact; two-fund spanning.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Jorion Table 1 "Efficient Set Statistics", p. 287 (page image), as printed. Otherwise a derivation.
  - Source notation → canonical: A, B, C, D local scalars (family header); w(m) = risky mix.
  - Dimensions · Units · Basis: inherit. Assumptions explicit · Constraints: budget only · Parameter authority: n/a (identity) · Limiting cases: n/a (frontier identity; GMV at m = m_g, EQ-MVO-4) · Numerical tests: explicit.
  - Evidence: l. 32, 36 (SLSQP agreement, variance identity, two-fund spanning). VERIFIED-DERIVATION. Status unchanged.

## EQ-MVO-2a Long-only frontier: critical lines

- **Source:** Markowitz 1952 p. 87: "The efficient set in the 4 security case is, as in the 3 security and also the N security case, a series of connected line segments", and "if we plotted V against E for efficient portfolios we would again get a series of connected parabola segments"; fn. 10 (p. 87) sketches tracing the set along critical lines.
- **Canonical:** w(m) is piecewise linear in m between corner portfolios, where the set of non-zero weights changes; σ²(m) is piecewise quadratic.
- **Numerical tests:** 121 QP solutions along the long-only frontier of a 6-asset problem. Within each active set the weights are exactly linear in m (second differences ≤ 1e-5); 3 corners here.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Markowitz p. 87 (both quotations; fn. 10), as printed.
  - Source notation → canonical: inherits.
  - Fields: Assumptions (long-only, PD Σ) and Constraints (long-only budget) implicit in the canonical form; Parameter authority: n/a (frontier geometry); Limiting cases: n/a (corner portfolios are the structure); Numerical tests: explicit.
  - Evidence: l. 73–75 (exact linearity within each active set; corners counted). Status unchanged.

## EQ-MVO-3 Riskless asset: tangency, capital market line, separation

- **Source equations and pages:**
  - Tobin 1958 §3.6: dominant sets solve [v_ij][x_i] = [λr_i] (eq. 3.22, p. 83). "All dominant sets lie on a ray from the origin" (p. 83). "The proportionate composition of the non-cash assets is independent of their aggregate share of the investment balance" (p. 84). The opportunity locus is a line, eqs. (3.23)–(3.25), p. 84.
  - The analysis is "applicable only so long as cash is assumed to be a riskless asset"; without one, the locus is "a hyperbola rather than a line" (pp. 84–85).
  - Tobin's cash yields zero, so his r_i are returns in excess of cash.
  - Sharpe 1964 Part III: the capital market line with borrowing and lending at the pure rate.
- **Canonical:**
  - w_tan = Σ⁻¹μ / 1′Σ⁻¹μ;
  - SR_max = √(μ′Σ⁻¹μ);
  - with risk aversion γ: risky holdings x = Σ⁻¹μ/γ, cash 1 − 1′x; x/1′x = w_tan for every γ (separation).
- **r_f (owner decision S46-D1, 2026-10-08):** the after-tax per-period rate on uninvested cash at the best liquid deposit available to the user, otherwise the broker's cash rate; same tax and currency basis as μ. Borrowing uses a separate rate (kinked frontier).
- **Conditions:** 1′Σ⁻¹μ > 0, equivalently r_f < m_g = B/A. Otherwise the formula returns a portfolio with negative expected excess return (the lower branch), and a maximum-Sharpe method must emit a failure record (`TANGENCY_UNDEFINED`, provisional), not a weight vector.
- **Source note:** Tobin assumes x_i ≥ 0 (p. 82) but solves the equality system (3.22), which can give negative holdings; Sharpe (1964, fn. 15) points this out. The long-only case is EQ-MVO-3a.
- **Numerical tests:**
  - 40 random problems: w_tan equals numerical maximum-Sharpe (3 starts) and attains √(μ′Σ⁻¹μ);
  - the tangency lies on the EQ-MVO-2 hyperbola;
  - separation holds for γ ∈ {2, 5, 20};
  - the r_f > m_g case yields negative expected excess return.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Tobin eq. (3.22) and "ray from the origin", p. 83; the composition sentence and eqs. (3.23)–(3.25), p. 84; "applicable only so long as cash …", p. 84, and "a hyperbola rather than a line", p. 85; x_i non-negative, p. 82; Sharpe fn. 15, p. 433 ("Tobin's covers the general case, thus his solution would generally include negative holdings") — as printed.
  - Source notation → canonical: Tobin x_i → p_i (final risky holdings, cash residual); r_i → μ_i; the entry's x = Σ⁻¹μ/γ → p; w_tan = risky mix.
  - Dimensions · Units · Basis: inherit; r_f per S46-D1 (explicit).
  - Fields explicit; conditions and the provisional `TANGENCY_UNDEFINED` preserved (S4.20 owns codes).
  - Evidence: l. 46–51. Status unchanged.

## EQ-MVO-3a Long-only maximum Sharpe ratio

- **Source:** derivation (`VERIFIED-DERIVATION`): homogeneity of the Sharpe ratio allows the substitution y = w/κ.
- **Canonical:** min_y y′Σy s.t. μ′y = 1, y ≥ 0 (plus homogenised linear constraints); w = y/1′y.
- **Conditions:** feasible only if some μ_i > 0; otherwise a failure record (`NO_POSITIVE_EXCESS_RETURN`, provisional).
- **Numerical tests:** 30 problems with mixed-sign μ; the convex solution's Sharpe ratio ≥ the best of 5 direct SLSQP maximisations, with weights agreeing to 2e-3.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: n/a (derivation; VERIFIED-DERIVATION).
  - Source notation → canonical: the homogenisation scalar κ → κ_h (not a condition number); y local; w = y/1′y = risky mix.
  - Fields: Assumptions (some μ_i > 0) and Constraints explicit; Parameter authority: n/a; Limiting cases: n/a (failure condition stated); Numerical tests explicit. `NO_POSITIVE_EXCESS_RETURN` is provisional (S4.20).
  - Evidence: l. 60. Status unchanged.

## EQ-MVO-4 Global minimum variance

- **Source:**
  - Jorion 1986 eq. (14) and fn. 5 (p. 285): Y₀ is "the average return for the minimum variance portfolio"; the weights "minimize the variance … subject to the condition that they sum to one".
  - DGNU 2009 eqs. (1)–(2), p. 801.
- **Canonical:** w_g = Σ⁻¹1 / 1′Σ⁻¹1; σ²_g = 1/A; m_g = B/A. Independent of μ.
- **Numerical tests:** closed form = SLSQP to 1e-6; σ²_g = 1/A exactly.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Jorion eq. (14) and fn. 5, p. 285 ("average return for the minimum variance portfolio"; "sum to one"); DGNU eqs. (1)–(2), p. 801 — as printed.
  - Source notation → canonical: w_g = risky mix; A, B local.
  - Fields: Assumptions (PD Σ); Constraints (budget); Parameter authority: n/a; Limiting cases: γ → ∞ of EQ-MVO-1; Numerical tests explicit.
  - Evidence: l. 26. Status unchanged.

## EQ-MVO-4a Long-only GMV as covariance shrinkage

- **Source:** DGNU 2009 p. 802, restating Jagannathan & Ma (2003): the short-sale-constrained GMV "coincides with the solution to the unconstrained problem … if the sample covariance matrix … is replaced by Σ_JM = Σ − λ1′ − 1λ′" (eq. 3), with λ ≥ 0 the short-sale multipliers. Proposition 1 (p. 802): the 1-norm-constrained GMV with δ = 1 equals the short-sale-constrained GMV. J&M 2003 itself is not in hand (`S4_0_SOURCE_INVENTORY.md`).
- **Canonical (multiplier scale for the objective w′Σw):** λ = Σw* − σ*²·1 ≥ 0, with λ_i w*_i = 0; then Σ_JM w* = σ*²·1, so w* ∝ Σ_JM⁻¹1 when Σ_JM is invertible.
- **Use:** explains why long-only constraints regularise (`S4_RISK_MODEL_CHOICE.md` M-1 finding 3). Relevant to S4.11's GMV record.
- **Numerical tests:** 40 problems: KKT dual feasibility and complementary slackness; Σ_JM w* = σ*²·1; GMV(Σ_JM) = w* to 1e-5; the 1-norm (δ = 1) solution = the long-only solution to 1e-4.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: DGNU p. 802: the Jagannathan–Ma sentence, eq. (3) and Proposition 1, as printed. J&M 2003 is not in hand; the entry says so.
  - Source notation → canonical: "σ*²" → σ²_g (the GMV variance under the constraints), **not** the engine risk target σ*; λ → λ (Lagrange multipliers); δ = 1 → δ₁ (1-norm bound; not BL's δ).
  - Fields: Assumptions (PD Σ) and Constraints (long-only budget) implicit; Parameter authority: n/a; Limiting cases: n/a (identity); Numerical tests explicit.
  - Evidence: l. 82–90. Status unchanged.

## EQ-MVO-E1 Error amplification by the condition number

- **Source:** linear algebra (`VERIFIED-DERIVATION`). It quantifies Michaud's (1989) "error maximisation" (p. 31) for the unconstrained solution x = Σ⁻¹μ.
- **Canonical:** ‖δx‖/‖x‖ ≤ κ(Σ)·‖δμ‖/‖μ‖, with κ = λ_max/λ_min. The bound is attained with μ along the top eigenvector and δμ along the bottom one.
- **Use:** a CRO diagnostic (S4.16): report κ of the Σ used by μ-dependent methods. This connects to EPO's "problem portfolios" (PBL 2021 p. 125; EQ-MVO-5 at S4.7).
- **Numerical tests:** κ ∈ {10, 10³, 10⁵}: the bound holds in 200 random perturbations each and is attained to 1e-6.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Michaud 1989 (JSTOR copy, md5 28cd76210bbf). The concept is on p. 31 ("its tendency to maximize the effects of errors in the input assumptions"); the section "Error Maximization" is on p. 33. The equation is a derivation.
  - Source notation → canonical: κ(Σ) = condition number (§0); x = Σ⁻¹μ.
  - Fields: Assumptions (PD Σ); Constraints: n/a (unconstrained bound); Parameter authority: n/a (diagnostic); Limiting cases: attainment explicit; Numerical tests explicit.
  - S419-D2, correlation space: for C₀ = (1 − θ_R)C + θ_R I, with C a PSD correlation matrix and θ_R ∈ (0, 1], κ₂(C₀) ≤ ((1 − θ_R)N + θ_R)/θ_R (VERIFIED-DERIVATION; `verification/s419_epo_semicov.py`, correlation-space κ bound).
  - S419-D2, covariance space: for Σ₀ = R_{θ_R}(Σ̂) = DC₀D with every σ_i > 0, κ₂(Σ₀) ≤ κ₂(D)²κ₂(C₀) ≤ (σ_max/σ_min)²·((1 − θ_R)N + θ_R)/θ_R. The covariance-space condition number depends on the dispersion of the individual volatilities. A well-conditioned correlation matrix does not by itself give a well-conditioned covariance matrix (`s419_epo_semicov.py`: κ > 10⁸ from scale spread alone). Diagonal-preserving shrinkage is not a universal conditioning guarantee (OR1 §9).
  - Evidence: l. 98–106. VERIFIED-DERIVATION. Status unchanged.

## EQ-MVO-E2 Bayes–Stein expected returns (Jorion 1986)

- **Source equations and pages:**
  - eq. (14), p. 285: E[r] = (1 − w)Ȳ + w·1Y₀, with w = λ/(T + λ) and Y₀ = 1′Σ⁻¹Ȳ / 1′Σ⁻¹1 (the GMV mean);
  - eq. (15): V[r] = Σ(1 + 1/(T + λ)) + λ/(T(T + 1 + λ))·11′/(1′Σ⁻¹1);
  - eq. (16), p. 285: diffuse prior, E[r] = Ȳ, V[r] = Σ(1 + 1/T);
  - eq. (17), p. 286: ŵ = (N + 2) / ((N + 2) + T(Ȳ − 1Y₀)′Σ⁻¹(Ȳ − 1Y₀));
  - eq. (18): Σ̂ = (T − 1)/(T − N − 2)·S.
- **Assumptions:** i.i.d. normal returns; Σ estimated (eq. 18); T > N + 2.
- **Conventions that reproduce Table 2 (INFERENCE from the reproduction):** eq. (18) is applied in both the diffuse and Bayes–Stein rules; λ̂ = Tŵ/(1 − ŵ); negative exponential utility with risk tolerance 52.2%/12 per month (A = 12/52.2 per %), weights summing to one.
- **Use:** documents how estimation error in μ costs utility and how shrinkage toward the GMV mean recovers it. It is a candidate **expected-return estimator** (type M.CMA), so it belongs to S4.15/S9, not to the PC library.
- **Numerical tests (`s46_estimation_error_jorion.py`):**
  - Table 1 statistics: c 0.11836 (0.11838), b 0.0953, Y₀ 0.805, a 0.15849, d 0.08176 (0.08171);
  - F_MAX 0.99728 vs 0.99734;
  - Table 2 at T = 25 / 50 / 100 / 200: all 15 testable risk cells within 1.7 of the paper's Monte Carlo standard errors (K = 1,000); the shrinkage mean within 2.5 SE (largest deviation at T = 200: 0.309 vs 0.316);
  - the orderings stated on p. 288 hold (Bayes–Stein < diffuse < certainty equivalence; minimum variance best at small T and worst at T = 200).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Jorion eqs. (14), (16) p. 285 and (17), (18) p. 286; Table 1 p. 287 (page image); orderings p. 288 — as printed.
  - Source notation → canonical: w, λ (eq. 14) → w_J, λ_J; Ȳ, Y₀ local; T = sample size (§0); A (Table 2 utility) local.
  - Basis: i.i.d. normal monthly returns (source); per period.
  - Fields explicit. Eq. (18)'s Σ̂ is a statement about the raw sample estimator; it is not claimed for Σ₀ (S419-D2).
  - Evidence: Table 1 statistics and F_MAX are deterministic (l. 20, 27). Table 2 agreement is a seeded Monte Carlo consistency check (l. 46–50). Status: EXTRACTED · VERIFIED (Tables 1–2 reproduced), unchanged.
  - Research disposition: an expected-return estimator (M.CMA) for S4.15/S9; not a PC method (unchanged).

---

## S4.7 entries — mean–variance family

**Family header (S4.19, 2026-12-22).** Applies to EQ-MVO-3b … EQ-REF-1 unless the entry states otherwise.
- **Notation:** canonical per §0. Source maps:
  - PBL: θ → θ_R; w → θ_E; Ω, Ω̃ → C, C̃; Σ̃ → Σ₀ (in the engine, the problem's Σ); Σ_w → Σ_{θE}; D, P (eigen-decomposition of C, EQ-MVO-5) local; Λ = λV, τ, s, a, V as in §0.
  - BL: δ → γ (source symbol kept); W → w_mkt; Π, P, Q, Ω (view uncertainty), τ as printed; λ (universal hedging) → λ_UH.
  - G&I: φ → x; γ_i → γ^GI_i (mean half-width, not risk aversion); ρ_i → ρ^GI_i; ω → ω_GI (coverage level, not residual volatility); p → T (periods); m → m_F (factors); κ (F = κG) → κ_GI; Lemma 1's r, w, σ, H are local auxiliaries.
  - EQ-MVO-3b: κ → κ_h; (G, h) → (G, h_G); b = benchmark.
  - M&M: λ-association local; T as printed (simulated periods).
- **γ roles (§0.4):** (i) scale or frontier parameter in EQ-MVO-3b, EQ-EPO-2 and the simple configuration (S47-D6); (ii) endogenous calibration in EQ-EPO-3 (eq. 21; AC-5). The unconstrained path in γ is affine for (ii), and its exposure treatment is S4.20's (C3-2; OR1 §6).
- **Units and period:** s in expected-excess-return units per period of Σ (R-2); Σ per period².
- **Return basis (D5):** as the S4.6 header. BL's source basis is excess over the short rate, currency-hedged (fn. 5, p. 43); FinSol inputs are excess over r_f in the numéraire, with hedging per the data contract.
- **Risk objects:** the problem's Σ (ADR-0027 D3.1, OD); EPO's Σ_{θE} is method-internal (D3.3; S47-D2). Under S419-D2 the initial θ_R = 0.05 is applied once, at the risk-object layer, for raw sample covariance; EPO adds no pre-shrink (S47-D2 as superseded, C-1).
- **Parameter authority:** S47-D1 … D7; S47-D2(ii) EPO grid and selection; S410-D1 … D5 (anchors).
- **Source versions:** PBL 2021 final FAJ version (md5 82ce461a4258); author version for the appendix where cited; BL 1992; G&I 2003; Michaud & Michaud 2008 (book; D-2).

## EQ-MVO-3b Maximum Sharpe under Policy Statement constraints

- **Source:** derivation (`VERIFIED-DERIVATION`); the same homogenisation is used by G&I 2003 eq. (39), p. 13, and recommended in `S4_GITHUB_IMPL_REVIEW.md` §7.
- **Canonical:** max μ′x/√(x′Σx) s.t. 1′x = 1, l ≤ x ≤ u, Gx ≤ h, √((x − b)′Σ(x − b)) ≤ TE ⟺ min y′Σy s.t. μ′y = 1, 1′y = κ, lκ ≤ y ≤ uκ, Gy ≤ hκ, √((y − κb)′Σ(y − κb)) ≤ κ·TE, κ ≥ 0; x = y/κ. Every constraint is linear or a second-order cone, so the problem is convex.
- **Failure:** infeasible when no feasible portfolio has positive excess return (`NO_POSITIVE_EXCESS_RETURN`).
- **Numerical tests (`s47_max_sharpe.py`):** 25 problems with caps, a group limit and a tracking-error budget (tracking error binding in 16, caps in 8, group in 3): the convex solution equals multi-start direct maximisation (Sharpe ratios equal to 8 decimals).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: G&I eq. (39), p. 13, as printed (homogenisation analogue).
  - Source notation → canonical: κ → κ_h; h → h_G (group right-hand side; not the horizon h); b = benchmark; TE as printed.
  - Fields explicit; failure `NO_POSITIVE_EXCESS_RETURN` provisional (S4.20).
  - Evidence: `s47_max_sharpe.py` l. 38–46. Status: EXTRACTED · VERIFIED (S4.7), unchanged.

## EQ-MVO-5 Problem portfolios

- **Source:** PBL 2021 eqs. (5)–(8), p. 129. Ω = PDP′ (correlation matrix); PC portfolios of unit-volatility assets; z_MVO = D⁻¹s^P/γ, so the risk in PC i is its Sharpe ratio times the leverage 1/√D_i.
- **Use:** explains error amplification in MVO (links EQ-MVO-E1): the least important PCs have underestimated risk and noisy Sharpe ratios, and get the largest leveraged bets. Diagnostic for S4.16.
- **Numerical tests:** the PC-space solution maps back to Σ⁻¹s/γ exactly (`s47_epo_pbl.py`).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL final version, eqs. (5)–(8), p. 129; "problem portfolios", p. 125 — as printed.
  - Source notation → canonical: Ω → C; P, D = the eigen-decomposition of C (local; not BL's P or the frontier D).
  - Fields: Assumptions (PD C); Constraints: n/a; Parameter authority: n/a (diagnostic); Limiting cases: n/a; Numerical tests explicit.
  - Evidence: `s47_epo_pbl.py` l. 22–23. Status unchanged.

## EQ-EPO-1 Shrunk risk matrices

- **Source:** PBL eqs. (9)–(10), p. 130: D̃ = (1 − θ)D + θI ⟺ Ω̃ = (1 − θ)Ω + θI, Σ̃ = σΩ̃σ. eq. (19), p. 132: Σ_w = (1 − w)Σ̃ + wV = σ[(1 − w)Ω̃ + wI]σ, V = diag of variances.
- **Canonical property (verified):** applying θ and then w multiplies every correlation by (1 − θ)(1 − w).
- **PBL's choices:** θ = 5% in most samples (Table 1, p. 135; Global 2: Ω̃ = 0.95Ω + 0.05I), or a random-matrix-theory estimate (Global 3).
- *[2026-12-22, S4.19 — S419-D2]* **Engine role of the initial shrink.**
  - PBL's θ is the initial regularisation θ_R. Under S419-D2 it is applied once, at the risk-object construction layer, for raw sample covariance and raw sample semicovariance (θ_R = 0.05).
  - EPO's w is θ_E and is method-internal. The verified property reads (1 − θ_R)(1 − θ_E) = 1 − θ_eff.
  - Already regularised or otherwise enhanced estimators receive no automatic second 0.05. The raw object stays identifiable as the unregularised control.
  - The same operator acts on S⁻ in EQ-EPO-6.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL eqs. (9)–(10), p. 130; eq. (19), p. 132; Table 1, p. 135 — as printed.
  - Source notation → canonical: θ → θ_R; w → θ_E; Ω̃ → C̃; Σ̃ → Σ₀; Σ_w → Σ_{θE}; the eigenvalue matrix D local. The verified property reads: off-diagonal correlations are multiplied by (1 − θ_R)(1 − θ_E) = 1 − θ_eff, with the diagonal preserved.
  - Engine role (S419-D2): see the S419-D2 annotation above. θ_R = 0.05 is applied once, at the risk-object layer, for raw sample covariance; EPO applies only θ_E.
  - Fields: Assumptions (PD Σ); Constraints: n/a; Parameter authority: S419-D2 (θ_R), S47-D2(ii) (θ_E); Limiting cases: θ_E = 1 → V, explicit in EQ-EPO-2; Numerical tests: `s47_epo_pbl.py` l. 26, 45 (evidence link added).
  - Status unchanged.

## EQ-EPO-2 General and simple EPO

- **Source:** eq. (17) EPO = (1/γ)(τΣ̃ + Λ)⁻¹(τs + γΛa); with Λ = λV and w = λ/(τ + λ): eq. (18) EPO(w) = Σ_w⁻¹[(1 − w)s/γ + wVa]; with a = V⁻¹s/γ: eq. (20) EPO^s(w) = Σ_w⁻¹s/γ (all p. 132).
- **Limits:** w = 0 → MVO on Σ̃; w = 1 → V⁻¹s/γ (diagonal MVO; with a TSMOM-type signal this is equal-volatility weighting, eq. 27).
- **Units:** s must be in expected-excess-return units for a meaningful γ; the simple EPO's Sharpe ratio does not depend on γ (p. 132).
- **Engine parameters (owner decision S47-D2, 2026-10-08):** Σ̃ = the authoritative risk model (θ = 0; θ = 0.05 sensitivity-only); w endogenous by the past-only rule on the grid {0, 0.01, 0.03, 0.10, 0.25, 0.50, 0.75, 0.90, 0.97, 0.99, 1}, pre-registered at S7 with a switching margin (design study `s47_epo_grid_design_study.py`).
- **w selection in PBL:** "for each time period, we estimated what choice of w (within a finite grid of possible values) would have produced the highest EPO portfolio Sharpe ratio in the time period up until that date. Then, we used this estimate in the next time period" (Figure 2 notes, p. 138); at least 15 years of data before the first choice (Table 1 notes). The grid is not stated (PBL-2).
- *[2026-12-22, S4.19 — S419-D2, owner confirmation C-1 at Owner Review 1]* **Supersession.**
  - The clause "θ = 0; θ = 0.05 sensitivity-only" (l. 398) is superseded. EPO applies no method-private initial shrinkage.
  - Where the problem's object is built from raw sample covariance, it already carries the 0.05 initial step (Σ₀), and EPO does not apply it again.
  - The unregularised configuration stays available as an identifiable research and reference control.
  - The w grid, its pre-registration and selection authority (S47-D2(ii)) are unchanged. The 2026-10-08 rationale and evidence stand as recorded in MVOF S47-D2.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL eqs. (17), (18), (20), p. 132; "do not depend on risk aversion γ", p. 132; Figure 2 notes, p. 138 — as printed.
  - Source notation → canonical: w → θ_E; Σ̃ → Σ (the problem's object); γ in role (i) (scale-only, S47-D6; Sharpe ratio independent of γ, p. 132).
  - Engine parameters: S47-D2(i)'s "θ = 0; θ = 0.05 sensitivity-only" is superseded by S419-D2 (C-1, confirmed at OR1 §1); see the S419-D2 annotation above. S47-D2(ii) is unchanged.
  - Fields explicit. Evidence: l. 45, 50–58, 92–97 (V1 KKT). Status unchanged.

## EQ-EPO-3 Anchored EPO

- **Source:** eqs. (21)–(22), p. 133: γ = √(s′Σ_w⁻¹Σ̃Σ_w⁻¹s)/√(a′Σ̃a), which equalises the Σ̃-variance of Σ_w⁻¹s/γ and of the anchor a; EPO^a(w) = Σ_w⁻¹[(1 − w)·(√(a′Σ̃a)/√(s′Σ_w⁻¹Σ̃Σ_w⁻¹s))·s + wVa].
- **Limits (verified):** w = 1 → the anchor a; w = 0 → the MVO portfolio scaled to the anchor's risk.
- **PBL's anchors:** 1/N (Equity 6) and 1/σ (Equity 7), Table 1.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL eqs. (21)–(22), p. 133; Table 1 anchors, p. 135 — as printed.
  - Source notation → canonical: w → θ_E; Σ̃ in eq. (21) → Σ, the problem's authoritative conventional object (AC-5; ANCH l. 153). γ in role (ii): endogenous calibration.
  - Exposure (OR1 §6): the unconstrained path in γ is affine, x(γ) = (1/γ)u + b, not a ray; γ is fixed by eq. (21); at θ_E = 1, with a valid positive-definite diagonal risk input, the unconstrained output is a for every γ > 0 (under constraints only where the anchor is feasible; otherwise the constrained anchor-deviation minimiser governs). How B7's calibrated output reaches σ* is a required S4.20 split-rule provision (C3-2). Not resolved here; no second variation of γ.
  - Fields: Assumptions (PD Σ_{θE}; v′Σv > 0 for θ_E < 1); Constraints: V1 under 𝓕; anchor feasibility per S410-D4; Parameter authority: S47-D2(ii), S410-D1 … D5; Limiting cases explicit; Numerical tests: `s47_epo_pbl.py` l. 61–66 and `s410_anchor_benchmark.py` (evidence links added).
  - Status unchanged.

## EQ-EPO-4 Limits and equivalences

- **Source:** Prop. 1, eq. (13)–(14), p. 131 (Bayesian posterior with prior μ ~ N(γΣa, τΣ), s|μ ~ N(μ, Λ)); Prop. 2, eqs. (15)–(16) (robust optimisation with an ellipsoidal set for μ); Prop. 3, p. 133 (MVO; reverse MVO; Black–Litterman with Π = γΣa, Q = s, P = I, Ω = Λ; robust; generalised ridge), proofs pp. 147–148 (Tikhonov, Lavrentiev).
- **PBL-1 (boundary qualification, verified):** Prop. 2 states that the solutions for c ∈ (0, ∞) equal those for τ ∈ (0, ∞). The robust objective has a kink at x = a; for c ≥ c* = √((s − γΣa)′Λ⁻¹(s − γΣa)) the robust solution is exactly the anchor, which corresponds to τ = 0 (Prop. 3 part 2), outside (0, ∞). For c < c* the correspondence holds.
- **Numerical tests (`s47_epo_pbl.py`):** all equivalences to 1e-8; Prop. 2 in 30 cases below c* and 18 at or above it.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Props. 1–3, pp. 131, 133; proofs pp. 147–148 (Tikhonov, Lavrentiev) — as printed.
  - Source notation → canonical: BL mapping Π = γΣa, Q = s, P = I, Ω = Λ (Ω here is BL's view uncertainty, kept); c, c* local (robust radius).
  - Fields explicit; PBL-1 preserved. Evidence: l. 32–40, 68–85. Status unchanged. Not transferred to the SEMI configurations (S419-D3; owner §30).

## EQ-EPO-5 Signal scaling

- **Source:** eq. (23) TSMOM s_i = 0.1σ_i·sign(r_{12}); eqs. (24)–(26) XSMOM and its volatility-scaled variants; eq. (27) the fully shrunk EPO weight s_i/(γσ_i²) (pp. 136–137); γ_t = n_t/40% for TSMOM so that w = 1 reproduces the TSMOM factor.
- **Use:** links to S4.8 (signals) and S4.9 (signal × PC compatibility).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL eqs. (23)–(27), pp. 136–137, as printed.
  - Source notation → canonical: n_t → N_t; "40%" in γ_t = N_t/40% → σ*_MOP (EQ-SIG-2's scale constant).
  - Fields: Assumptions (TSMOM and XSMOM signal forms); Constraints: n/a; Parameter authority: links to S4.8 and S4.9; Limiting cases: eq. (27) θ_E = 1; Numerical tests: `s47_epo_pbl.py` l. 87–90 (eqs. 23, 27) and `s48_momentum_constructions.py` l. 50–52 (γ_t = N_t/40%, PBL-3) (evidence links added).
  - Status unchanged.

## EQ-EPO-6 Semicovariance risk basis (S419-D3)

*[2026-12-22, S4.19 supplement; owner decisions S419-D2 and S419-D3, Owner Review 1 qualifications §6–§8]*

- **What it registers:** the risk-basis configuration SEMI of PC-B6 and PC-B7 (configurations, not roster items; MVOF "Semicovariance risk basis"). The optimisation matrix is the downside second-moment matrix S⁻ in place of Σ̃. The risk target, the calibration and the anchors stay on the problem's conventional Σ. The default risk basis is COV; the four configurations (B6, B6 · SEMI, B7, B7 · SEMI) stay distinct in identity, dependencies, verification, admission and diagnostics.
- **(a) Estimator.**
  - Formula: r⁻_t = min(r^e_t, 0) elementwise, with r^e the return in excess of the numéraire cash rate; S⁻ = (1/T)R⁻′R⁻ = (1/T)Σ_t r⁻_t r⁻_t′.
  - Source: Estrada (2008) eq. (5), p. 58, with B = the cash rate. Thesis App. A eqs. (5)–(6), PDF pp. 64–65, as the concept. The thesis's "and Hogan and Warren (1974)" refers to a different, asymmetric definition (Estrada eq. 4); the matrix used is eq. (5).
  - Off-diagonal elements are **uncentred lower co-moments** (1/T)Σ_t min(r^e_it, 0)·min(r^e_jt, 0), not covariances conditioned on joint shortfalls (the thesis's wording, corrected by the owner). S⁻ = Cov₀(R⁻) + m⁻m⁻′ ≠ Cov(R⁻), with m⁻ the column means of R⁻ and divisor T.
- **(b) Properties** (VERIFIED-DERIVATION):
  - S⁻ is symmetric, PSD (a Gram matrix) and entrywise ≥ 0.
  - Downside deviations d_i = √S⁻_ii; D⁻ = Dg(d); V⁻ = Dg(S⁻). Where every d_i > 0, the dependence matrix C⁻ = D⁻⁻¹S⁻D⁻⁻¹ has unit diagonal and entries in [0, 1].
  - Rank: rank(S⁻) = rank(R⁻) ≤ min(T, N), and S⁻ ≻ 0 if and only if R⁻ has full column rank. With T < N the raw matrix is singular. At T = N it is PD when R⁻ has full column rank: R⁻ = diag(−0.10, −0.20) gives S⁻ = diag(0.005, 0.020). The T ≤ N singularity rule belongs to the centred sample covariance (rank ≤ T − 1), not to this uncentred estimator.
  - R_t(S⁻) with t > 0 is PD if every d_i > 0: a PSD base plus a positive multiple of a diagonal target whose entries are all strictly positive.
  - An asset with no excess return below zero in the window gives a zero row and column. R_t cannot repair it, and the matrix is singular for every t. No floor, ridge or pseudoinverse is added: the case is a typed failure (CRO I-2, l. 45; codes are S4.20's).
- **(c) Regularisation** (PBL eqs. 9–10 and 19 by substitution; thesis App. B shrinkage note, PDF p. 68):
  - S⁻₀ = R_{θ_R}(S⁻), with θ_R = 0.05 applied once, at the risk-object layer, for raw sample semicovariance (S419-D2).
  - S⁻_{θE} = R_{θE}(S⁻₀) = R_{θ_eff}(S⁻), θ_eff = θ_R + (1 − θ_R)θ_E.
  - The diagonal is preserved, so V⁻ = Dg(S⁻₀) = Dg(S⁻). Where every d_i > 0 this equals shrinking C⁻ toward I and rescaling by D⁻.
  - EPO applies only θ_E. A second application of 0.05 is a different matrix. The raw S⁻ (θ_R = 0) stays identifiable as the unregularised control.
- **(d) Simple configuration (PC-B6 · SEMI):**
  - Problem: maximise x′μₑ − (γ/2)x′S⁻_{θE}x over 𝓕 (V1: Policy Statement constraints, long-only).
  - Unconstrained reference: x = (1/γ)(S⁻_{θE})⁻¹μₑ, a ray in γ. θ_E = 1 gives μₑ,i/(γ d_i²).
  - Sources: PBL eq. (20) by substitution; thesis eq. A(8) at γ = 1. The constrained form is a FinSol adaptation (V1).
  - γ in role (i): scale or frontier parameter (S47-D6).
- **(e) Anchored configuration (PC-B7 · SEMI):**
  - Problem: maximise (1 − θ_E)x′μₑ − (γ/2)[(1 − θ_E)x′S⁻₀x + θ_E(x − a)′V⁻(x − a)] over 𝓕.
  - Since (1 − θ_E)S⁻₀ + θ_E V⁻ = S⁻_{θE}, the unconstrained optimum is x = (S⁻_{θE})⁻¹[((1 − θ_E)/γ)μₑ + θ_E V⁻a].
  - θ_E, not θ_eff, multiplies the signal and anchor terms. Substituting θ_eff changes the weights.
  - Limits: θ_E = 0 gives simple MVO on S⁻₀; θ_E = 1 gives a.
  - Anchors per S410-D1 … D5. An infeasible anchor is handled first by S410-D4.
  - Sources: PBL eq. (18) by substitution; thesis eq. (12). The objective form is a FinSol adaptation (S419-D3).
- **(f) Calibration** (PBL eqs. 21–22 by substitution; FinSol adaptation, not the thesis code):
  - 1/γ = √(a′Σa / v′Σv), v = (S⁻_{θE})⁻¹μₑ, with Σ the problem's authoritative conventional object (AC-5; ADR-0027 D3.1, OD, PROPOSED; the 0.05-regularised object when built from raw sample covariance).
  - The conventional risk of (1/γ)v equals that of the anchor. The calibrated signal term is invariant to positive rescaling of μₑ. γ is in role (ii) (endogenous calibration).
  - **Calibration required (θ_E < 1).** If v′Σv = 0 (in particular μₑ = 0) the ratio is undefined. This is a genuine failure of a required input. It is handled by existing typed failure (CRO I-2), with no floor. If a′Σa = 0 the anchor has no conventional risk; it is flagged, not repaired.
  - **Calibration irrelevant (θ_E = 1).** The objective is −(γ/2)(x − a)′V⁻(x − a); its optimiser does not depend on γ > 0.
    - Unconstrained with an admissible anchor: x = a (PC-B7 invariant, MVOF l. 256).
    - Under 𝓕: the V⁻-weighted anchor-deviation problem (V1 form).
    - A zero μₑ or an undefined ratio does not by itself invalidate this endpoint.
  - **Open for S4.20:** whether the engine short-circuits the calibration at θ_E = 1, and the order of the checks (typed-failure ordering; S4.20 owns codes, MVOF l. 421). No fallback is added here.
- **(g) Units and horizon:**
  - S⁻ is in per-period² units of its estimation frequency; μₑ is per period of Σ (R-2).
  - Lower partial second co-moments generally do not scale linearly with horizon, even under i.i.d. returns. Exceptions need stated aggregation assumptions, on additive aggregation:
    - **Diagonal:** if the one-period return r is symmetric about zero, E[min(r, 0)²] = ½Var(r); if the h-period additive sum S = r₁ + … + r_h is also symmetric about zero, E[min(S, 0)²] = ½Var(S). With both, the diagonal scales by h when Var(S) = h·Var(r), i.e. equal period variances and zero cross-period covariance. Symmetry of each period does not by itself make the sum symmetric; independence, or joint symmetry of (r₁, …, r_h) under a change of sign, is sufficient.
    - **Whole matrix:** if the one-period excess-return vector is zero-mean jointly normal with covariance Σ₁ and the h-period additive sum is zero-mean jointly normal with covariance hΣ₁, every entry scales by h, since the lower co-moment of a zero-mean bivariate normal is σ_iσ_j·g(ρ), with g(ρ) = (√(1 − ρ²) + ρ(π − arccos ρ))/(2π), and ρ is unchanged.
    - Neither holds for exact compounding in general.
  - S⁻ is estimated at the optimisation period, or a separately declared and authorised conversion is cited (S4.20/S10). No conversion method is added.
- **(h) Distinction from semivariance:** in general x′S⁻x ≠ SV_p(x) = (1/T)Σ_t min(r^e_t′x, 0)².
  - For a fixed x ≥ 0, write A_t = Σᵢ xᵢ min(r^e_{t,i}, 0) ≤ 0 and B_t = Σᵢ xᵢ max(r^e_{t,i}, 0) ≥ 0. The period-t term of x′S⁻x is Q_{−,t}(x) = A_t², and that of SV_p is SV_{p,t}(x) = min(A_t + B_t, 0)² ≤ A_t². So SV_p(x) ≤ x′S⁻x for the unshrunk matrix.
  - Equality holds in period t whenever A_t = 0 or B_t = 0. The condition concerns the assets held (xᵢ > 0), not the whole universe: a single-asset long-only portfolio gives equality whatever the other assets' signs. Concordant signs among the held assets in every period are sufficient for equality; concordance across the whole universe is not necessary.
  - The bound does not transfer to S⁻₀ or S⁻_{θE}: in the concordant fixture equality holds unshrunk and x′S⁻₀x < SV_p. It also fails for long–short x.
  - As a semivariance approximation, the matrix is not exact in general (S4.12a: relative error up to 74%; `s412_downside_b5.py`). S412-D5 (not adopted for PC-B5) is unchanged.
- **(i) Long–short:** the estimator truncates each asset's return, not the position's. For a short position, a positive underlying return is a loss, but the asset-level downside estimator truncates it to zero; a negative underlying return is a gain, but it can still enter the quadratic downside penalty. V1 long-only is inherited. No long–short authority is granted.
- **(j) Interpretation:** a downside-risk extension of EPO regularisation. EQ-EPO-4's Bayesian, Black–Litterman, robust and ridge equivalences are **not** claimed for S⁻; only the algebraic limits in (d)–(e) are.
- **(k) Risk-object roles:** Σ̂, Σ₀, Σ (authoritative, risk target and calibration, AC-5), S⁻, S⁻₀, S⁻_{θE}; σ(p) = √(p′Σp) is the risk measured against σ*. Entrywise S⁻ ≥ 0, so diagonal-preserving shrinkage weakly lowers x′S⁻x for x ≥ 0.
- **(l) Not adopted** (owner §33–§34; thesis code, provenance only): thesis γ = 1; the 10% volatility target; the ε-ridge; calibration on Σ_DD; the inverse semi-deviation anchor; FF49; the 60-month window; monthly frequency; the 8-point grid; costs; the pairwise-NA path; Sortino or UPI selection (X-20).
- **Exposure** (OR1 §6–§7; the S4.19 EQ-SPLIT-1 annotation):
  - B6 · SEMI follows the return-based frontier principle: the S⁻_{θE}-efficient portfolio at which conventional σ(p) = σ*, where an admissible crossing exists. There may be zero, one or several crossings; selection and the no-crossing case are S4.20's (C3-1).
  - B7 · SEMI: the path in γ is affine and γ is fixed by (f). How the calibrated output reaches σ* is a required S4.20 split-rule provision (C3-2).
  - No exposure solver, nearest-target rule, tie-break, repair or fallback is added.
- **Ten fields:**
  - Notation: canonical (§0.4) · Dimensions: R⁻ T × N; S⁻ N × N.
  - Units: (g) · Basis: excess over numéraire cash; threshold at the cash rate; arithmetic, per period (D5).
  - Assumptions: (b), (g) · Constraints: 𝓕 per V1; long-only.
  - Parameter authority: θ_R = 0.05 (S419-D2); θ_E grid and selection (S47-D2(ii), pre-registered for the SEMI arms at S7); γ per (d) and (f); anchors per S410-D1 … D5.
  - Limiting cases: θ_E ∈ {0, 1}; μₑ = 0; zero row; T < N (raw singular); T = N (raw PD under full column rank).
  - Numerical tests: `verification/s419_epo_semicov.py` · Source version: Estrada published (md5 5e1e193381c9); PBL final (md5 82ce461a4258); thesis final PDF (sha256 4f9a2fc6… and f67e2194…, text-identical).
- **Numerical tests (`s419_epo_semicov.py`, 39 mathematical and 6 policy checks):**
  - the estimator on two independent paths;
  - Estrada eq. (5) with B = r_f;
  - uncentred form, divisor T;
  - symmetry, PSD and entrywise sign;
  - rank: singular for T < N, PD at T = N with full column rank; conditional PD of R_t; the zero-row failure;
  - composition, θ_eff and the normalised form;
  - the simple ray and the anchored affine path;
  - calibration on Σ and its rescaling invariance;
  - the θ_E = 1 endpoint, independent of γ (unconstrained and box-budget KKT);
  - undefined versus irrelevant calibration;
  - the SV bound and its failure after shrinkage;
  - long–short; permutation;
  - the aggregation cases of (g).
- **Status:** EXTRACTED · VERIFIED (S4.19 supplement; reference verification `verification/s419_epo_semicov.py`). This entry grants no method-level status. The SEMI configurations' statuses are recorded in `S4_MVO_FAMILY.md` ("Semicovariance risk basis") and in this register's "S4.19 reconciliation record" (A.4).

## EQ-BL-1 Equilibrium returns

- **Source:** BL 1992 Appendix item 6, p. 42: Π = δΣW, with W = market-capitalisation weights (items 2–3; currencies via the universal-hedging constant λ).
- **Canonical:** Π = δΣw_mkt; reverse optimisation (δΣ)⁻¹Π = w_mkt (EQ-H-2a).
- **Inputs:** w_mkt from PC-A2 data (S45-D3); δ system-estimated (S4.15/S9).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: BL Appendix item 6, p. 42 (Π = δΣW); fn. 5, p. 43 (basis) — as printed.
  - Source notation → canonical: δ → γ (equilibrium scale; source symbol kept); W → w_mkt; λ (universal hedging) → λ_UH.
  - Basis: source = excess over the short rate, currency-hedged (fn. 5); FinSol = excess over r_f, hedging per the data contract (D5).
  - Fields: Assumptions (equilibrium; PD Σ); Constraints: n/a; Parameter authority explicit (δ → S4.15/S9; w_mkt per S45-D3); Limiting cases: n/a; Numerical tests: `s47_black_litterman.py` l. 17 (evidence link added).
  - Status: EXTRACTED · VERIFIED (S4.4, S4.7), unchanged.

## EQ-BL-2 Posterior

- **Source:** item 7: prior centred on Π with covariance τΣ; views PE[R] = Q + ε, ε ~ N(0, Ω), **Ω diagonal**. Item 8: E[R]‾ = [(τΣ)⁻¹ + P′Ω⁻¹P]⁻¹[(τΣ)⁻¹Π + P′Ω⁻¹Q]. Text p. 35: with 100% confidence, Π + τΣP′(PτΣP′)⁻¹(Q − PΠ).
- **BL-2 (misprint):** item 8 is printed "[(τΣ⁻¹Π + P′Ω⁻¹Q]" with an unbalanced parenthesis. Read literally (τ·Σ⁻¹·Π) it gives τ²Π with no views instead of Π; the intended term is (τΣ)⁻¹Π.
- **Properties (verified, `s47_black_litterman.py`):** no-view and consistent-view limits; the full-confidence limit satisfies the views exactly; **when Ω is proportional to τ** (He & Litterman's τ·diag(PΣP′); Idzorek's (1 − C)/C·τ·pΣp′), τ cancels from the posterior mean.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Appendix items 7–8, p. 42; text p. 35 (100% confidence) — as printed. BL-2 misprint preserved.
  - Source notation → canonical: Π, P, Q, Ω (view uncertainty), τ, ε as printed.
  - Basis: as EQ-BL-1. Fields explicit.
  - Evidence: l. 19–34. Status unchanged.

## EQ-BL-3 Optimisation on the posterior

- **Source:** BL 1992 treats covariances as known (fn. 4, p. 43) and optimises with Σ; portfolios are scaled to the equilibrium portfolio's risk, 10.7% (fn. 6, p. 43). He & Litterman use Σ + M̄⁻¹ (BL-1, S4.4); Idzorek uses Σ.
- **Use:** decision S47-D1.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: fn. 4 ("we treat the true covariances of excess returns as known") and fn. 6 ("We choose to normalize on 10.7% risk"), p. 43 — as printed.
  - Normalisation: BL's 10.7% is a source convention. In the engine, B2 is return-based and reaches σ* per S47-D6 (EQ-SPLIT-1).
  - Fields: Assumptions explicit; Constraints: per PC-B2; Parameter authority: S47-D1; Limiting cases: n/a; Numerical tests: `s44_black_litterman_he_litterman.py` l. 19 (Σ + M̄⁻¹) and `s44_black_litterman_idzorek.py` (Σ) (evidence links added).
  - Status: EXTRACTED · VERIFIED (S4.4), unchanged.

## EQ-ROB-1 Uncertainty sets

- **Source:** G&I 2003 model (1), p. 3: r = μ + V′f + ε. (2) S_d: d_i ∈ [d̲_i, d̄_i]; (3) S_v: V = V₀ + W, ‖W_i‖_G ≤ ρ_i; (4) S_m: |μ_i − μ₀,i| ≤ γ_i (p. 4).
- **Calibration (§5, pp. 17–18):** from a factor regression over p periods with design A = [1 B′]: γ_i = √((AᵀA)⁻¹₁₁·c₁(ω)·s_i²), ρ_i = √(m·c_m(ω)·s_i²), G = (Q(AᵀA)⁻¹Qᵀ)⁻¹, with c_J(ω) the ω-quantile of F(J, p − m − 1); d̄_i from a bootstrap or any worst-case residual-variance estimate. "The typical choices of ω lie in the range 0.95–0.99" (p. 18).
- **Numerical tests:** simulated coverage 0.950 / 0.949 for ω = 0.95.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: G&I model (1), p. 3; (2)–(4), p. 4; §5 pp. 17–18, including "typical choices of ω … 0.95–0.99", p. 18 — as printed (printed page = PDF page − 1).
  - Source notation → canonical: γ_i → γ^GI_i (not risk aversion); ρ_i → ρ^GI_i; ω → ω_GI (not residual volatility); p → T; m → m_F; A, G, Q local.
  - Fields explicit. Evidence: `s47_robust_mv.py` l. 107 (coverage: a seeded simulation, a consistency check). Status unchanged.

## EQ-ROB-2 Robust counterparts

- **Worst cases:** mean μ₀′φ − γ′|φ| (eq. 15); residual variance φ′D̄φ; factor variance max over ‖y‖_G ≤ ρ′|φ| of ‖V₀φ + y‖²_F = min over 0 < σ < 1/λ_max(H) of r²/σ + Σw_i²/(1 − σλ_i) (Lemma 1, eq. 26, pp. 8–9); if F = κG, the worst-case factor st. dev. is ‖F^½V₀φ‖ + √κ·ρ′|φ| (eqs. 64–67, pp. 19–20).
- **Problems:** robust minimum variance (6), (31)–(32), p. 11; robust maximum return (7), (33)–(34); robust maximum Sharpe (8), (35)–(37), p. 12, with general linear constraints (38)–(39), p. 13 (homogenised as in EQ-MVO-3b). The paper assumes long-only after p. 11.
- **Numerical tests (`s47_robust_mv.py`):** vertex enumeration for (15); Lemma 1 = brute force over the ellipsoid; F = κG closed form; robust minimum variance = Markowitz at zero uncertainty; its worst case is a valid bound and beats the classical portfolio's worst case (8 cases, 0.4–4.2%); robust maximum Sharpe homogenisation = direct maximisation (6 cases).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: eq. (15), p. 7; Lemma 1 (begins p. 8) and eq. (26), p. 9; (31)–(32), p. 11; (35)–(37), p. 12; (38)–(39), p. 13; (64)–(67), pp. 19–20 — as printed.
  - Source notation → canonical: φ → x; κ (F = κG) → κ_GI; Lemma 1 auxiliaries local.
  - Fields explicit. Evidence: l. 38–92. Status unchanged.

## EQ-REF-1 Resampled efficient frontier

- **Source:** Michaud & Michaud 2008.
  - Procedure (pp. 37–38): simulate T periods from the inputs; re-estimate means and covariances; compute 51 efficient portfolios equally spaced in return from minimum variance to maximum return under the same constraints; repeat (500 replications in the text).
  - RE portfolio (pp. 42–44, fn. 4): average of rank-associated portfolios; App. A (p. 56): λ-association by quadratic utility, "slightly less statistically stable than rank-association".
  - fn. 7 (p. 44): RE maximum-return weights = probability that each asset is the maximum-return asset.
  - The number of simulated observations is "a free parameter" modelling forecast confidence (pp. 51–52; the Forecast Confidence level is patent pending, fn. 30). RE optimisation is patented with an exclusive licensee (p. 42, fn. 1) → D-2.
- **Numerical tests (`s47_resampled_frontier.py`, specification check under D-2):**
  - classical Table 5.1 maximum Sharpe within 0.6 pp, and minimum variance;
  - unbounded maximum Sharpe 0.2538 vs 0.253, which input rounding alone moves between 0.245 and 0.264;
  - Table 6.1 RE minimum-variance / middle / maximum-return portfolios within 0.7 / 1.6 / 3.0 pp (500 replications, T = 216);
  - the fn. 7 identity; all 51 RE portfolios below the classical frontier; long simulated samples approach MV.
- **MCH-1 (under-specification):** Table 6.1's "middle" portfolio is not defined. The printed MV middle is efficient on our frontier at rank 24 of 51, not at the return midpoint (rank 26). The printed inputs also tie France and Japan at 0.88, so the classical maximum-return portfolio is not unique in the rounded data (the book shows 100% France).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Michaud & Michaud 2008, pp. 37–38 (procedure; 51 portfolios; 500 replications), 42–44 (rank association; patent fn. 1), 44 (fn. 7), 51 (free parameter), 56 (App. A) — as printed. The copy in hand is md5 d1ae84ec9ade, as recorded in SRCINV l. 239; the step record (`S4_MVO_FAMILY.md`) lists "owner upload" without an md5.
  - Source notation → canonical: λ-association local; T = simulated periods.
  - Fields explicit; D-2 and MCH-1 preserved.
  - Evidence: `s47_resampled_frontier.py` l. 33–73. A specification check under D-2; the resampling assertions are seeded Monte Carlo. Status: EXTRACTED · VERIFIED (S4.7; specification check under D-2), unchanged.

## EQ-SPLIT-1 Engine-level exposure rule (owner decision S47-D6, 2026-10-08)

- **Source:** Tobin 1958 §3.6 (separation, pp. 83–85); Sharpe 1964 p. 433 (limited or no borrowing); S4.6 three-segment frontier with lending rate r_f and borrowing rate r_b; S46-D1.
- **Canonical:** one target σ* and leverage cap L (Policy Statement, account permissions).
  - *[2026-10-29, correction C-09; binds at G4 with B-46]* The Policy Statement holds no risk target. σ* is a derived model parameter (`DER.model_risk_parameters`, class D), set by calibration from the raw risk inputs (S2 O7; ADR-0010; RQ-02d, owned by S11); until then it enters S4 contracts as a typed input. L and the borrowing rate come from `POL.leverage`, account permissions and facts, as stated.
  - Methods without expected returns, risky mix p: exposure k = min(σ*/σ(p), L); weights k·p; cash 1 − k·1′p (negative = borrowing at r_b, only if permitted).
  - Return-based methods: the efficient portfolio at σ* under the same constraints (lending tangency + cash if σ* ≤ σ_tan; a riskier efficient mix with no cash if borrowing is not permitted; the borrowing tangency levered at r_b if it is).
  - Exceptions: PC-A5 (own rule); methods with absolute risk limits (σ* inside their optimisation).
  - Final ensemble rescaled to σ*.
  - *[2026-10-18, owner decision S49-D3; binds at G4 with B-46]* **Direction rules (O3) act after the scaling:** base method → EQ-SPLIT-1 → direction rule. A direction rule may lower exposure below σ*, never raise it (`S4_SIGNAL_PC_COMPATIBILITY.md` R-4).
  - *[2026-10-18, owner decision S410-D6; binds at G4 with B-46]* **Benchmark-relative candidates carry the total-risk constraint inside their optimisation** (Jorion 2003; EQ-TEV-2); a tracking-error limit is a constraint, never the objective; information ratios are reported with total risk and beta (Roll 1992).
- **Units:** σ* and σ(p) on the same horizon and basis (ADR-0027 D5).
- **Numerical tests:** separation and the three-segment frontier (`s46_mvo_closed_forms.py`; S4.6 discussion); the scaling rule is arithmetic; the frontier point at σ* uses EQ-MVO-2/2a.
- *[2026-12-22, S4.19 clarifying annotation (Q-6; Owner Review 1 §6–§7). Settles nothing new: S47-D6, S46-D1, C-09, S49-D3 and S410-D6 unchanged; the combination basis stays open (CP-2)]*
  - **Notation (canonical):** "risky mix p" above is the risky mix **w** (1′w = 1). "weights k·p" is the final portfolio **p = k·w**. "cash 1 − k·1′p" is **p₀ = 1 − k·1′w** (negative = borrowing at r_b, only if permitted).
  - **Return-based clause, three segments.** Under the assumptions of the verified S4.6 result (`S4_MVO_FOUNDATION.md` l. 114):
    - one PD Σ; efficiency in the same Σ; the budget on the risky mix;
    - lending at r_f; borrowing at r_b > r_f only if permitted.
    Write σ_tan,f for the volatility of the lending tangency and σ_tan,b for that of the borrowing tangency; σ_tan,f < σ_tan,b. The efficient portfolio at σ* is:
    - σ* ≤ σ_tan,f: the lending tangency plus cash at r_f;
    - σ_tan,f < σ* < σ_tan,b, or σ* > σ_tan,f when borrowing is not permitted: the fully invested efficient mix at σ*, with no cash (the middle segment);
    - σ* ≥ σ_tan,b with borrowing permitted: the borrowing tangency levered at r_b, k = σ*/σ_tan,b ≥ 1, subject to k ≤ L.
    The borrowing tangency at k < 1 is dominated and is not prescribed. This restores the S4.6 result. It is not generalised beyond those assumptions: σ* may be unattainable on an admissible frontier (for example under 𝓕 without leverage), and where L binds the final risk is below σ*.
  - **Other geometries (Owner Review 1 §6–§7).** For return-based methods that optimise in another geometry (B3, B4, B6 and its SEMI configuration, EQ-EPO-6), "their efficient frontier" is their own frontier, and σ(p) is measured in the problem's Σ. The equation σ(p) = σ* may then have zero, one or several admissible solutions:
    - the selection among several, and the treatment of none, are an S4.20 split-rule convention (C3-1);
    - no nearest-target rule, tie-break, repair or fallback applies here.
    Anchored EPO (B7 and its SEMI configuration) has γ fixed by its calibration (EQ-EPO-3 eq. 21; EQ-EPO-6 (f)). Its path in γ is affine, not a ray. How its calibrated output reaches σ*, and under which clause, is a required S4.20 provision (C3-2).
  - **"Final ensemble rescaled to σ*"** reads as follows. The CIO combination is brought to σ* by the same exposure step, k = min(σ*/σ(·), L), on the combination basis S12/S13 settle (CP-2, open). Where L binds, the final risk is below σ*.
    - The scaled combination's feasibility is not implied by its constituents': its exposure can exceed every constituent's (S4.18; CIO §6.3 and Annex C.3, X8).
    - Every final candidate goes through the R3 predicates (05 l. 11; CRO l. 176).
    - No projection, repair or other exposure rule is adopted (CIO §6.4).
  - **Evidence.**
    - Separation and the tangency: `s46_mvo_closed_forms.py` l. 46–51.
    - The three segments: the S4.6 discussion (`S4_MVO_FOUNDATION.md` l. 114). No script assertion exists; a fixture is for S4.24.
    - Sharpe p. 433 supports the no-borrowing and limited-borrowing cases.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Tobin §3.6 pp. 83–85; Sharpe p. 433 — as cited.
  - Notation: per the annotation (w, p, p₀, k, σ*, L, σ_tan,f, σ_tan,b).
  - Dimensions: k scalar; w, p N-vectors.
  - Units: σ* and σ(p) on one horizon and basis (ADR-0027 D5, PROPOSED; R-B5 for horizon conversion).
  - Basis: excess over r_f in the numéraire (S46-D1); r_b per POL.leverage.
  - Assumptions: as the annotation (S4.6). Constraints: L, 𝓕, account permissions.
  - Parameter authority: σ* (C-09: derived parameter, S11); L and r_b (POL.leverage, account facts).
  - Limiting cases: σ* ≤ σ_tan,f (lend); middle (no cash); σ* ≥ σ_tan,b (borrow); L binding (below σ*).
  - Numerical tests: as the annotation.
  - Status: owner decision S47-D6 (binds at G4 with B-46), unchanged.

## S4.8 entries — momentum signals (`S4_MOMENTUM.md`)

Notation: R_{i,a:b} = compounded return from the end of month a to the end of month b; r̃ = log return; formation date t (start of month t); all inputs dated ≤ t−1. Units: monthly returns unless stated; volatilities annualised where the source annualises (stated per entry; ADR-0027 D5).

**Family header (S4.19, 2026-12-22).** Applies to EQ-SIG-1 … EQ-SIG-5 unless the entry states otherwise.
- **Notation:** canonical per §0. Signal outputs are deterministic descriptors, and reach μ only through an accepted
  mapping (ADR-0012). The S4.9 mappings are registered for S9d, not accepted (S49-D4).
  Source-notation maps:
  - indices and windows: instrument s (MOP, HOP) → i; lookback in months (JT J, MOP k, G&K j, E&L's 12) → ℓ;
    REG's skip s (S48-D1) → ℓ_skip; JT holding months K → K_JT;
  - normalisers: XSMOM normaliser → c_t; G&K's cap ±2 → clip bound c_z = 2;
  - scale constants (positive scalars, distinct from the engine target σ*): MOP's 40% → σ*_MOP;
    HOP's 10% portfolio target → σ*_HOP; B&SC's σ_target (12% a year) kept as a local symbol;
  - local symbols:
    - DM's λ → λ_DM;
    - DM's γ̂₀, γ̂_int (eq. 9, regression coefficients) → g₀, g_int (not the mean–variance γ);
    - Kalman gain κ → κ_K and signal-to-noise ratio q (κ(M) stays the condition number);
    - EWMA decay λ = −ln(1 − κ_K) → λ_EW; HP and L1 penalties → λ_HP, λ_L1;
    - MOP's Ω (eqs. 6–7) → Ω_MOP (Ω stays BL's view covariance).
- **Units and period:** formation windows in months; daily inputs for the sizing volatilities. Annualisation is as
  the source states it: MOP ×261; B&SC 21 × (1/126) Σ for a monthly variance; G&K σ^ann. The units of σ and of
  any target must match, not their sampling frequencies (S48-D2).
- **Return basis (D5):**
  - currency:
    - TSMOM: source-declared, "excess returns in the instrument's currency" (futures; MOP, HOP). FinSol inputs
      follow the problem's declared basis; the numéraire is unresolved → S5, RQ-07;
    - XSMOM and factor momentum: inputs on one common basis within a ranking universe;
  - hedging: per the data contract (S5/S6);
  - horizon: formation windows in months; sizing σ at the short horizon (S48-D2);
  - arithmetic or geometric: formation returns are compounded (R_{i,a:b}); trend filters use log returns r̃;
    EQ-SIG-5 uses arithmetic returns;
  - nominal;
  - total or excess:
    - XSMOM: total returns (recorded);
    - TSMOM and the trend filters: excess returns (source-declared);
    - factor momentum: self-financing factor returns.
- **Risk objects:** sizing volatilities σ_{i,t} for TSMOM, constant volatility and the dynamic rule come from the
  authoritative short-horizon risk model (S48-D2; OD: ADR-0027 D3.1, owner-decided (CRO l. 30); estimator at
  S10). No SIG entry consumes an off-diagonal of Σ. R_{θ_R} preserves the diagonal, so S419-D2 does not change
  σ_{i,t} (VERIFIED-DERIVATION).
- **Shared assumptions and constraints:** all inputs dated ≤ t−1; causal members only for live use (S48-D5);
  two-sided smoothers for research only.
- **Parameter authority:** S48-D1, D2, D4, D5 (in principle; grid values at S7), D6; S49-D2 (placement of
  strategy-level scaling). No agent-selectable parameters.
- **Status words:** entry status per §0.7 and the S4.19 reconciliation record, A.5 (index rows). The S4.8 signal-ladder statuses (`S4_MOMENTUM.md`
  §8) are unchanged. No entry is a PC method.
- **Source versions:**
  - published: JT 1993, MOP 2012, AMP 2013, DM 2016, B&SC 2015, G&K 2019;
  - Paleologo 2025 (EPUB; pages from the EPUB page list);
  - Bruder et al. 2011: working paper, no later version known (SRCINV l. 283);
  - working versions accepted under D-3 (SRCINV l. 189), with the published version governing and
    differences unchecked: BHM accepted manuscript (EQ-SIG-1R; SRCINV l. 285); HOP SSRN copy (EQ-SIG-2, HOP
    part; l. 100); E&L NBER 2019 (EQ-SIG-1F; l. 288; EL-1 provisional).

## EQ-SIG-1 Cross-sectional momentum (XSMOM)

- **Source:** Jegadeesh & Titman 1993 §I, p. 68 (J/K strategies; deciles; overlapping cohorts; skip 0 or 1 week); Asness, Moskowitz & Pedersen 2013 p. 936 (MOM2–12), eq. (1) p. 938, eqs. (2)–(3) p. 939; Pedersen, Babu & Levine 2021 eqs. (24)–(25), p. 136.
- **Canonical:**
  - formation return M_i = R_{i,t−J−s : t−s} (J = 12; s by asset type per S48-D1: single stocks s = 1 month; index ETFs, futures and asset classes s = 0, with s = 1 as sensitivity);
  - rank form w_i = c_t(rank(M_i) − (N+1)/2), with c_t such that Σ_{w>0} w = 1 = −Σ_{w<0} w;
  - linear form s_i = c_t(R_i − R̄), with positives summing to 1 (PBL);
  - decile form: equal- (JT) or value-weighted (DM) top minus bottom decile;
  - JT holding: w_t = (1/K) Σ_{k=0..K−1} w^{(t−k)}.
- **Assumptions:** total returns; universe fixed at t; ties at average ranks.
- **Authority:** J, s, K, form: fixed per source (V0); alternatives sensitivity-only (S48-D1, S48-D4).
- **Limits and invariants:** zero investment; invariant to strictly increasing transforms of M (rank form); the median asset gets zero weight (N odd).
- **Numerical tests (`s48_momentum_constructions.py`):** cohort average = aggregated weights; 1/K replaced each month; AMP invariants; PBL scaling.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check, as printed (published versions; md5 as SRCINV):
    - JT §I, p. 68: J/K strategies, overlapping cohorts;
    - AMP: MOM2–12, p. 936; eq. (1), p. 938; eqs. (2)–(3), p. 939;
    - PBL eqs. (24)–(25), p. 136 (re-checked at S4.19 for the EQ-EPO entries).
    Published-version differences: n/a.
  - Source notation → canonical: J → ℓ = 12; skip s → ℓ_skip (S48-D1); K → K_JT; c_t as §0. The rank and linear
    forms' w is a zero-investment descriptor, not a portfolio weight vector until a mapping or construction
    acts (S48-D4).
  - Dimensions: N × 1 · Units: dimensionless (positives sum to 1, negatives to −1) · Basis: total returns,
    compounded over the formation window, on one common basis within the ranking universe (inherits: family
    header).
  - Assumptions · Constraints · Parameter authority · Limiting cases · Numerical tests: explicit.
  - Evidence: assertions in `s48_momentum_constructions.py`:
    - l. 24–26: cohort average equals the aggregated weights, with 1/K_JT replaced monthly;
    - l. 34–35: AMP invariants, including invariance to a strictly increasing transform;
    - l. 47–49: PBL eqs. (24)–(27) scaling.
    The value-weighted decile variant (DM) has no construction-level coverage: script present; construction-level
    coverage not established. Source re-checked; S4.8 §6 PASS. Status: EXTRACTED · VERIFIED (specification
    decided: S48-D1, S48-D4); the value-weighted decile variant is EXTRACTED.
  - Research disposition: ANG-23 (constructions specified at S4.8; admitted uses open), unchanged. REN-D2 keeps
    SIG-1 12–1 as the standalone cross-sectional signal (`S4_SCORING_SORENSEN.md` l. 17), unchanged.

## EQ-SIG-1R Residual momentum (variant)

- **Source:** Blitz, Huij & Martens 2011 (accepted manuscript pp. 10–12), eq. (1).
- **Canonical:** (α̂_i, β̂_i) from r_{i,τ} = α_i + β_i′f_τ + ε_{i,τ}, τ = t−36 … t−1 (complete history); u_{i,τ} = r_{i,τ} − β̂_i′f_τ (V0, BHM-1) or − α̂_i additionally (V1); score = Σ_{τ=t−12}^{t−2} u_{i,τ} / sd(u_{i,t−12:t−2}).
- **Authority:** window 36, factor model FF3, formation 12–1: fixed V0.
- **Properties (verified):** nearly free of factor exposure (corr(score, β) −0.02 vs 0.65 for total momentum); rank invariant to scaling returns; subtracting α̂ lowers the score of stocks with high t−36 … t−13 returns (BHM's example).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: reconciled against the BHM accepted manuscript (doi 10.1016/j.jempfin.2011.01.003; md5
    592eb60dd285), accepted under D-3 (SRCINV l. 189). *JEF* 18(3) 2011 governs. Published-version differences:
    unchecked. As printed: eq. (1), ms p. 10; the 36-month window, ms p. 11; the alpha passage behind BHM-1,
    ms pp. 11–12.
  - Source notation → canonical: f → the factor-return vector (FF3); formation 12–1 → months t−12 … t−2 (as
    recorded).
  - Dimensions: N × 1 score · Units: dimensionless (a sum divided by a standard deviation) · Basis: inherits
    EQ-SIG-1, with factor returns on the same basis as r.
  - Assumptions: complete 36-month history (explicit) · Constraints: n/a (descriptor) · Parameter authority:
    explicit (fixed V0; V1 = alpha removed as sensitivity, S48-D6) · Limiting cases: n/a (estimation-window
    descriptor; requires 36 complete months) · Numerical tests: link added below.
  - Evidence: assertions in `s48_momentum_constructions.py`:
    - l. 107: near factor neutrality of the residual score against total momentum;
    - l. 108: rank invariance to scaling;
    - l. 112: subtracting α̂ lowers the score (BHM-1).
    Source re-checked (working version); S4.8 §6 PASS. Status: EXTRACTED · VERIFIED (working version, D-3).
  - Research disposition: BHM-1 (V0 = r − β̂′f), unchanged.

## EQ-SIG-1F / EQ-SIG-2F Factor momentum (variants)

- **Source:** Gupta & Kelly 2019 eq. (1) and the aggregation below it (pp. 5–6); Ehsani & Linnainmaa NBER 2019 §3.2 (p. 7; *JF* 2022 governs, EL-1).
- **Canonical:**
  - time-series (E&L): w ∝ 1{R_{i,t−12:t} > 0}/n₊ − 1{R ≤ 0}/n₋;
  - time-series (G&K): s_{i,j,t} = clip(Σ_{τ=1}^{j} f_{i,t−τ+1}/σ^{ann}_{i,j,t}, −2, 2), legs normalised to $1 long and $1 short;
  - cross-sectional (E&L): above- vs below-median prior-year return.
- **Authority:** j = 12 (E&L) or 1 … 60 (G&K); cap ±2; σ windows 3 or 10 years: fixed V0 (S48-D6).
- **Limits (verified):** GK-1 (cap binds 0.0% / 4.5% / 37% at j = 1 / 12 / 60); EL-2 (empty leg undefined).
- **Long-only use (S48-D6):** time-varying weights on the composite's factor blend, or cross-sectional rotation among factor ETFs; time-series signals on long–short or active factor returns.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check:
    - G&K (published; md5 5a964230d581): eq. (1), p. 5, with the cap; legs rescaled to $1 long and $1 short,
      p. 6.
    - E&L: reconciled against Ehsani & Linnainmaa, NBER WP 25551, February 2019 (md5 b3d8c5ec4392), accepted
      under D-3 (SRCINV l. 189). *JF* 77(3) 2022 governs. Published-version differences: unchecked. As printed:
      §3.2, p. 7.
  - Source notation → canonical: G&K's j → ℓ; ±2 → c_z = 2; s_{i,j,t} is the signal s (canonical). E&L's n₊,
    n₋ are kept.
  - Dimensions: number of factors × 1 · Units: weights in dollars per leg ($1 long, $1 short) · Basis:
    self-financing factor returns (inherits: family header).
  - Assumptions · Constraints · Parameter authority · Limiting cases (GK-1, EL-2) · Numerical tests: explicit;
    link added below.
  - Evidence: assertions in `s48_momentum_constructions.py`:
    - l. 119: GK-1 cap frequencies at j = 1, 12, 60;
    - l. 122: unit leverage of the legs;
    - l. 126: E&L leg returns (EL-2: undefined for an empty leg).
    Source re-checked (E&L on the working version); S4.8 §6 PASS. Status: EXTRACTED · VERIFIED (E&L part on the
    working version, D-3; provisional, EL-1).
  - Research disposition: EL-1 preserved (construction provisional until checked against the *JF* version;
    requested). S48-D6 long-only use, unchanged.

## EQ-SIG-2 Time-series momentum (TSMOM)

- **Source:** Moskowitz, Ooi & Pedersen 2012 eq. (1) p. 233, §3.2 pp. 233–234, eq. (5) p. 236; Hurst, Ooi & Pedersen 2017 pp. 4–5, fn. 7; PBL eq. (23) p. 136.
- **Canonical:**
  - r^{TSMOM}_{s,t+1} = sign(R^{ex}_{s,t−k:t})·(σ*/σ_{s,t})·r^{ex}_{s,t+1} (MOP: k = 12, σ* = 40%); single stocks use the window t−12 … t−1 skipped by one month (S48-D1); magnitude variant replaces sign(·) by a capped z or μ̂ (S48-D1);
  - portfolio = mean over available s;
  - σ²_{s,t} = 261·Σ_{i≥0}(1−δ)δ^i (r_{s,d−1−i} − r̄_{s,d})², δ = 60/61 (centre of mass 60 days, half-life 41.9 days);
  - HOP: (1/3)Σ_{k∈{1,3,12}} sign(R_{t−k:t})/σ, scaled to a 10% portfolio target with a 3-year equal-weighted covariance.
- **Assumptions:** excess returns in the instrument's currency; σ known at t.
- **Authority:** k, h fixed V0; σ* scale constant (superseded by EQ-SPLIT-1); σ estimator system-estimated (ADR-0027 D3; S48-D2: daily returns where synchronous and liquid, otherwise 2–5-day returns).
- **Limits and invariants (verified):** no look-ahead in σ; centre-of-mass identity; HOP combined position in {−1, −⅓, ⅓, 1}/σ; PBL-3 (eq. 23 with γ = n/40% is proportional to MOP's weights, factor 0.1).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check, as printed:
    - MOP (published; md5 fab78eb489bb): eq. (1), p. 233, with the 261 annualisation and the 60-day centre of
      mass; eq. (5) and the 40% sizing sentence, p. 236.
    - HOP: reconciled against the SSRN copy (abstract 2993026; md5 87b778184b2f), accepted under D-3 (SRCINV
      l. 189). The *JPM* version governs. Published-version differences: unchecked. As printed: 1-, 3- and
      12-month signals, pp. 4–5; 10% portfolio target and fn. 7 (rolling 3-year equal-weighted covariance),
      p. 5.
    - PBL eq. (23), p. 136 (re-checked at S4.19 for the EQ-EPO entries).
  - Source notation → canonical: instrument s → i; k → ℓ (= 12); σ* (40%) → σ*_MOP; HOP's 10% → σ*_HOP;
    σ_{s,t} → σ_{i,t} from the short-horizon risk model (S48-D2). The engine target σ* is EQ-SPLIT-1's
    alone.
  - Dimensions: scalar per instrument; the portfolio is the mean over available i · Units: σ_{i,t}
    annualised, matching the annual σ*_MOP · Basis: excess returns in the instrument's currency
    (source-declared); FinSol conversion requirement as in the family header.
  - Scale constant (Q-2). This is a reading of "σ* scale constant (superseded by EQ-SPLIT-1)"; the text is
    unchanged. σ*_MOP > 0 multiplies every position by the same constant: q = σ*_MOP·q₀, with
    q₀ = (1/N_t)·sign(R^{ex}_{i,t−ℓ:t})/σ_{i,t}. It cancels exactly on the two recorded routes, under these
    conditions (VERIFIED-DERIVATION):
    - μ-input route (signal → S4.9/S9d mapping → return-based method; EQ-EPO-5 with γ_t = N_t/σ*_MOP):
      - condition: the mapping either carries c through as a positive common rescaling of μ (degree-1
        homogeneous in c > 0) or is itself invariant to c (degree 0, e.g. a sign or a standardisation).
        The result is not extended to non-linear or non-homogeneous mappings (a clip at c_z, an added
        constant). The mapping-acceptance and return-input contracts (S49-D4, S9d; R-1, R-2) stay binding;
      - for c > 0, argmax c·s′x − (γ/2)x′Ax equals argmax s′x − ((γ/c)/2)x′Ax;
      - for Simple EPO and MVO, γ is scale-only (S47-D6; MVOF l. 238), so the σ*-point is invariant to c;
        constraints and L do not involve c;
      - for Anchored EPO, the calibration 1/γ = √(a′Σa / v′Σv) (eq. 21; AC-5) scales by 1/c, so the calibrated
        output is invariant to c; how that output reaches σ* is the S4.20 provision C3-2 (OR1 §6).
    - μ-free route (standalone sleeve under S49-D2; zero-investment only where shorting is permitted):
      - the mix is normalised before k = min(σ*/σ(w), L) — 1′w = 1 (CRO Acc), or gross normalisation for
        long/short mixes (S47-D6) — so c cancels before the cap;
      - a cap on an unnormalised vector would not cancel it (k·c·q₀ = L·c·q₀ when the cap binds), and the
        recorded sequence applies no cap to an unnormalised vector.
    - Not covered: TSMOM positions combined with other components before normalisation (a long-only tilt
      inside the host class, S49-D2, or a sum of sleeves). There σ*_MOP sets relative scale and does not
      cancel unless the TSMOM direction is normalised before its size is set. That normalisation, the zero-net
      (gross = 1) formula and the base on which L acts are not written as formulas. They are S4.20's (split
      rule, MVOF l. 421), with R-7 (`S4_SIGNAL_PC_COMPATIBILITY.md` §3a). No rule is added here.
    - σ*_HOP is a portfolio-level target, and the engine target replaces it. When momentum is a return
      signal, every portfolio is scaled once by the engine-level target (S48-D3, `S4_MOMENTUM.md` l. 241). A
      sleeve has no sleeve-level scaling in the base case (S49-D2).
  - Assumptions · Constraints · Parameter authority · Limiting cases: explicit · Numerical tests: link added
    below.
  - Evidence: assertions in `s48_momentum_constructions.py`:
    - l. 57–58: MOP eq. (1) centre of mass 60 days, half-life 41.9 days;
    - l. 64: no look-ahead in σ;
    - l. 50–52: PBL-3 (eq. 23 with γ = N/σ*_MOP proportional to MOP's weights, factor 0.1);
    - l. 155: HOP combined position in {−1, −⅓, ⅓, 1}/σ;
    and `s48_trend_filters.py` l. 19 (uniform moving average of returns gives the TSMOM sign). Source
    re-checked (HOP on the working version); S4.8 §6 PASS. Status: EXTRACTED · VERIFIED (specification decided:
    S48-D1, S48-D2; HOP part working version, D-3).
  - Research disposition: PBL-3 and HOP-1 preserved (per-market σ per S48-D2; MOP's EWMA is the reproduction
    oracle).

## EQ-SIG-2T Trend-filter family (variant; S4_PLAN amendment 19)

- **Source:** Bruder, Dao, Richard & Roncalli 2011 §2.2 (eqs. 1–4, pp. 4–7; Kalman pp. 11–12), §2.3.2 (p. 16), §3 (pp. 22–28); Paleologo 2025 §2.3 and App. 2.4 (PAL-1 … PAL-8).
- **Canonical:** μ̂_t = Σ_{i≥0} a_i r̃_{t−i}:
  - uniform a_i = 1/n (i < n), whose sign equals TSMOM's;
  - EWMA a_i = (1 − e^{−λ})e^{−λi} = steady-state Kalman local level with κ = 2σ_η/(σ_η + √(σ_η² + 4σ_ζ²)) = (−q + √(q² + 4q))/2, λ = −ln(1 − κ);
  - crossover 2/(n₁ − n₂)·(ȳ_{n₂} − ȳ_{n₁}) with a_i = (n₁−1−i)/n₁·1{i ≤ n₁−2} − (n₂−1−i)/n₂·1{i ≤ n₂−2}.
- **Two-sided (research only):** HP x̂ = (I + 2λD′D)⁻¹y; L1 min ½‖y − x‖² + λ‖Dx‖₁; Kalman smoother. The live value is the end point of an expanding-window fit.
- **Detection:** Mann S with Var = n(n−1)(2n+5)/18 and |S| ≤ n(n−1)/2 (BRU-2).
- **Authority:** kernel, horizon and half-life from a pre-registered grid; half-life convention 2^{−s/h} (PAL-7; S48-D5).
- **Numerical tests (`s48_trend_filters.py`):** all of the above; drift precision independent of sampling frequency (Paleologo pp. 38–39).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check, as printed:
    - Bruder et al. 2011 (working paper, no later version known, SRCINV l. 283; md5 8f7106e1a709):
      - §2.2 from p. 4, with eqs. (1)–(4) to p. 7;
      - Kalman filter, pp. 11–12;
      - §2.3.2 begins on p. 15, with the L1 objective on p. 16 (REG cites p. 16; citation precision only);
      - §3, pp. 22–28 (Mann statistic, §3.2.2, p. 28).
    - Paleologo 2025 (EPUB, md5 da184634cc3f; EPUB page list): drift precision, pp. 38–39; §2.3 from p. 40;
      App. 2.4 from p. 46.
    Published-version differences: n/a.
  - Source notation → canonical: κ → κ_K; q kept; EWMA λ → λ_EW; HP and L1 λ → λ_HP, λ_L1; n₁ > n₂ as
    recorded (BRU-1 reading: the short horizon is n₂).
  - Dimensions: scalar per instrument · Units: per period of r̃ (log returns) · Basis: excess log returns
    (inherits: family header).
  - Assumptions · Constraints · Parameter authority · Limiting cases · Numerical tests: explicit.
  - Evidence:
    - `s48_trend_filters.py` l. 19 (uniform equals TSMOM sign), l. 30–33 (crossover weights and expectation,
      BRU-1), l. 45 and 50–51 (Kalman = Muth = EWMA; 14-day half-life at 5%), l. 70–75 (two-sided
      smoothers; end point point-in-time; L1 piecewise linear), l. 84–86 (Mann variance and bound, BRU-2),
      l. 94–95 (drift precision independent of sampling frequency);
    - `s48_kalman_ewma_paleologo.py` (PAL-1 … PAL-8).
    Source re-checked; S4.8 §6 PASS. Status: EXTRACTED · VERIFIED (S48-D5 in principle).
  - Research disposition: FAB-1 (Faber, research lead from side material) is consistent with the crossover
    form (n₁ = 10, n₂ = 1); not adopted at S4.19.

## EQ-SIG-3 Score transformations

- **Source:** AMP eq. (1) (ranks); Sørensen (percentiles, `S4_SCORING_SORENSEN.md`); G&K (capped z).
- **Canonical:** rank, percentile, z-score (optionally winsorised or capped). The choice is RQ-29 (S9c).
- **Invariants:** rank and percentile forms are invariant to monotone transforms; the z-score is not (GK-1 for horizon dependence).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: AMP eq. (1), p. 938 (ranks); G&K eq. (1), p. 5 (capped score). Percentile: the FinSol
    record `S4_SCORING_SORENSEN.md` (0–100 percentile rank; REN-D2 keeps it as the display transform of the
    Renshaw scores, l. 17). Published-version differences: n/a.
  - Source notation → canonical: cap → c_z.
  - Dimensions: N × 1 · Units: dimensionless (rank, percentile in [0, 100], z in standard deviations) · Basis:
    n/a (transformation of a score; inputs on one common basis).
  - Assumptions: n/a (definition) · Constraints: n/a · Parameter authority: open, the choice is RQ-29 (S9c) ·
    Limiting cases: explicit (invariants) · Numerical tests: link added below.
  - Evidence: rank invariance to strictly increasing transforms is asserted at `s48_momentum_constructions.py`
    l. 35 (AMP, via EQ-SIG-1). The percentile and z-score forms: no script; construction-level coverage not
    established. Status: EXTRACTED (choice open: RQ-29, S9c).
  - Research disposition: none.

## EQ-SIG-4 Strategy-level risk management of momentum

- **Source:** Barroso & Santa-Clara 2015 eqs. (5)–(6), p. 115; Daniel & Moskowitz 2016 eq. (6) p. 233, eqs. (7)–(9) pp. 233–234, App. C (p. 245, eqs. 16–23), App. D.
- **Canonical:**
  - cvol: σ̂²_t = 21·Σ_{j=0}^{125} r²_{d_{t−1}−j}/126; r^{cvol}_t = (σ_target/σ̂_t)·r_t, σ_target = 12%/yr;
  - dyn: w_t = (1/2λ)·μ_t/σ²_t, μ_t = γ̂₀ + γ̂_int·I_{B,t−1}·σ̂²_{m,t−1} (expanding window), σ²_t = 126-day WML variance (point-in-time form).
- **Authority:** σ_target and λ are scale constants under EQ-SPLIT-1 (leverage cap L); the windows (126 days, 24-month bear indicator) are fixed V0. Placement decided at S4.9 as S49-D2 (2026-10-18): constant volatility is a sleeve variant (long–short as published; long-only applied to the tilt size x inside the host class, derived V1); the dynamic rule is a timing model (S13c), point-in-time only. The base case has no sleeve-level scaling (EQ-SPLIT-1 only).
- **Limits (verified):** no look-ahead; dyn = cvol when μ/σ is constant; DM-1 (exact maximiser μ/(σ² + μ²); gap 0.13% at monthly scale).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check, as printed (published versions):
    - B&SC (md5 dcc5343503cf): eqs. (5)–(6), p. 115, with the 126 sessions, the factor 21 and the 12% target;
    - DM (md5 1bf00383678a):
      - eq. (6), p. 233;
      - eqs. (7)–(8), the in-sample GJR-GARCH, p. 233;
      - eq. (9), the out-of-sample forecast mean, p. 234;
      - the 126-day WML variance of the point-in-time version, in the text after eq. (9), p. 236;
      - App. C eqs. (16)–(23) and App. D, p. 245.
    The point-in-time σ² is printed on p. 236, outside the cited pp. 233–234; citation precision only.
  - Source notation → canonical: λ → λ_DM; γ̂₀, γ̂_int → g₀, g_int (regression coefficients); σ_target kept
    (local).
  - Dimensions: scalar per period (a weight on the WML portfolio) · Units: σ̂ annualised or monthly as the
    source states (B&SC monthly via 21 × daily) · Basis: self-financing WML returns.
  - Assumptions · Constraints · Parameter authority · Limiting cases: explicit · Numerical tests: link added
    below.
  - Q-2 scope: σ_target is a positive constant. It cancels only within one normalised vector (as stated for
    EQ-SIG-2). The time variation σ_target/σ̂_t is the strategy and does not cancel.
  - Evidence: assertions in `s48_momentum_constructions.py`:
    - l. 133: B&SC eqs. (5)–(6), no look-ahead;
    - l. 146–149: DM eq. (6) against the exact maximiser (DM-1);
    - l. 150: dyn = cvol when μ/σ is constant.
    The forecast mean (DM eq. 9, expanding-window regression): script present; construction-level coverage not
    established. Source re-checked; S4.8 §6 PASS. Status: EXTRACTED · VERIFIED (constant volatility; DM
    eq. (6), DM-1); the DM eq. (9) forecast mean is EXTRACTED.
  - Research disposition: DM-1 and DM-2 preserved. S49-D2 placement unchanged (constant volatility a sleeve
    variant; the dynamic rule a timing model, S13c, point-in-time only).

## EQ-SIG-5 Decompositions (diagnostic)

- **Source:** MOP eqs. (6)–(7), p. 241; JT eq. (3), p. 72.
- **Canonical:**
  - linear XSMOM w = (r_lag − r̄_lag)/N: E[π] = (N−1)/N²·tr(Ω) − (1′Ω1 − tr(Ω))/N² + 12σ²_μ;
  - linear TSMOM w = r_lag/N: E[π] = tr(Ω)/N + 12μ′μ/N;
  - JT one-factor: E[(r_i − r̄)(r_{i,lag} − r̄_lag)] = σ²_μ + σ²_b Cov(f_t, f_{t−1}) + mean_i Cov(e_{i,t}, e_{i,t−1}) (large N).
- **Use:** explains residual momentum (removes the σ²_b term) and factor momentum (that term's source); diagnostics for S7/S9.
- **Numerical tests:** MOP identities exact with sample moments (1e-12); JT ratio 0.9998 by simulation.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: MOP eqs. (6)–(7), p. 241; JT eq. (3), p. 72, as printed (published). Published-version
    differences: n/a.
  - Source notation → canonical: Ω → Ω_MOP (lagged autocovariance matrix); σ²_μ, σ²_b kept.
  - Dimensions: scalar (expected profit per period) · Units: per period² of the return unit · Basis:
    arithmetic returns, one common basis.
  - Assumptions · Constraints: n/a (identities) · Parameter authority: n/a (diagnostic) · Limiting cases:
    n/a (identities with sample moments) · Numerical tests: explicit; script link added below.
  - Evidence: assertions in `s48_momentum_constructions.py`:
    - l. 75 and 77: MOP eqs. (7) and (6), exact to 1e-12;
    - l. 90: JT eq. (3), ratio within 3%.
    Source re-checked; S4.8 §6 PASS. Status: EXTRACTED · VERIFIED (diagnostic).
  - Research disposition: uses for S7 and S9, unchanged.

## S4.9 entries — signal → expected-return mappings (`S4_SIGNAL_PC_COMPATIBILITY.md` §6; registered for S9d, not accepted; owner decision S49-D4, 2026-10-18)

Admissibility conditions for every mapping (R-1, R-2): output in return units per period of Σ; no unscaled score reaches a μ-consuming method, EPO included (PBL take the signal as already scaled to the conditional expected excess return, p. 127; PBL eq. (21) removes the scale of a proportional signal, never its location); active α benchmark-neutral (w_b′α = 0).

**Governing source for the alpha form (newest version):** Grinold & Kahn, *Advances in Active Portfolio Management*, ch. 3 ("Seven Insights", Insight 4), eqs. (19)–(20): α = IC·ω·z as the best linear unbiased estimate of the residual return. Primary predecessor: Grinold 1994, eq. (1) and Examples 1–5. Michaud & Michaud 2008 ch. 12 is a secondary statement.

**Family header (S4.19, 2026-12-22).** Applies to EQ-MAP-1 … EQ-MAP-5 and EQ-TC-1 unless the entry states otherwise.
- **Status labels (preserved):**
  - EQ-MAP-1 … 4: registered for S9d, not accepted (S49-D4; `S4_SIGNAL_PC_COMPATIBILITY.md` §6);
  - EQ-MAP-5: registered as the reference V0 for budget-neutral, tracking-error-constrained exposure
    maximisation (REN-D3), with acceptance at S9d (ADR-0012 §3);
  - EQ-TC-1: diagnostic, never an admission criterion (ADR-0025).
- **Notation:** canonical per §0.
  Source-notation maps:
  - MAP-1/2 k → ν (volatility exponent);
  - MAP-1 clip c → c_z;
  - MAP-3 k = mean(ω)/sd(ω) → k_ω;
  - "EPO with w = 1" → θ_E = 1.
  Local symbols:
  - MAP-5 λ → λ_z;
  - G&K eq. (35) λ → λ_GK;
  - G&K eqs. (23)–(24) γ (information turnover) → γ_info, not the mean–variance γ;
  - BR (breadth) kept.
- **Definitions (Grinold 1994; Grinold & Kahn, *Advances* ch. 3):**
  - IC: the correlation between the forecast and the subsequent residual return over the forecast horizon
    (Grinold 1994 p. 10; *Advances* eqs. (19)–(20)).
  - ω: the volatility of the return being forecast, over the same horizon.
  - z: standardised across assets and over time.
  - Breadth BR: the number of independent bets per year at average skill IC, a rate, not the number of
    assets (*Advances*, Understanding Breadth; eq. (24) BR = γ_info·N under an information-turnover model).
  - IR: annualised (*Advances*). Annualising an IR and counting independent bets across assets and time rest on
    different assumptions (EQ-MAP-3 block).
- **Units and period (R-2):** every μ-consuming output is in return units per period of Σ. SR₀, σ, IC and ω are
  stated on the forecast period. A change of period needs a declared and authorised conversion; none is set here.
- **Return basis (D5):**
  - currency, hedging: per the data contract (S5/S6); numéraire unresolved → S5, RQ-07;
  - horizon: the period of Σ (R-2);
  - arithmetic;
  - nominal;
  - total or excess: excess over r_f for absolute forecasts (total σ); residual, benchmark-relative for active
    α (residual ω; w_b′α = 0).
- **Risk objects:** Σ of the problem, consumed by ID (OD: ADR-0027 D3.1, owner-decided (CRO l. 30)); residual
  risk ω from the same risk model where α is active.
- **Parameter authority:** S49-D4; REN-D3; R-1, R-2, R-4, R-7. IC is assumed, or estimated out of sample under S7;
  never fitted in-sample. No agent-selectable parameters.
- **Source versions:** all published. *Advances* is a PDF print without a copyright page (publication year to
  confirm, SRCINV l. 302); Grinold 1994 is a ProQuest scan; the iSTOXX guide §118 is a website PDF (not in hand).

## EQ-MAP-1 TSMOM signal

- **Source:** PBL 2021 eq. (23), p. 136.
- **Canonical:** s_i = SR₀·σ_i·sign(R_i) (constant Sharpe SR₀ per asset; PBL SR₀ = 0.1 monthly); magnitude variant s_i = SR₀·σ_i·clip(z_i, −c, c) (S48-D1).
- **Property (verified):** EPO with w = 1 gives weights ∝ sign/σ (MOP's TSMOM; PBL-3); with w = 0, MVO on s.
- **Cross-check (2026-10-18):** the same form as Grinold's direction-only forecast (1994 fn. 11: α = ±IC × volatility), with SR₀ in the role of IC and total σ because TSMOM forecasts the total excess return. Family: sign × σ^(k−2) weights = EPO(w = 1) with s ∝ σ^k·sign; k = 2 → 1/N, k = 1 → 1/σ (PBL), k = 0 → 1/σ² (`s49_double_counting_dcells.py`).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL eq. (23), p. 136, as printed. SR₀ = 0.1 is stated as the monthly Sharpe ratio, and s is
    the expected excess return for month t. Grinold 1994 fn. 11, p. 16: the direction-only variant gives
    ±IC × residual volatility. Published-version differences: n/a.
  - Source notation → canonical: clip bound c → c_z; "EPO with w = 1" → θ_E = 1; "w = 0" → θ_E = 0; family
    exponent k → ν.
  - Dimensions: N × 1 · Units (owner Q-3): s_i is in return units per period only if SR₀ and σ_i share that
    period. PBL's SR₀ is monthly, so σ_i must be monthly. Under R-2 SR₀, σ_i and the forecast are on the period
    of Σ; any other period needs a declared, authorised conversion (none set here) · Basis: excess over r_f,
    total σ (absolute forecast), as the entry states.
  - Assumptions: constant Sharpe ratio SR₀ per asset (PBL) · Constraints: n/a (mapping) · Parameter authority:
    explicit (SR₀; S48-D1 magnitude variant) · Limiting cases: explicit (θ_E = 1 and θ_E = 0) · Numerical tests:
    link added below.
  - PBL-3 and the period. The factor 0.1 holds with the same σ in s and in MOP's sizing. With a monthly σ in s and
    MOP's annualised σ, the weights stay proportional with factor 0.1·σ_ann/σ_month. Proportionality is what PBL-3
    records.
  - Evidence:
    - `s48_momentum_constructions.py` l. 50–52 (PBL-3);
    - `s49_double_counting_dcells.py` l. 123 (sign × σ^(ν−2) = EPO(θ_E = 1) with s ∝ σ^ν·sign);
    - `s49_signal_pc_compatibility.py` l. 55 (θ_E = 0 gives MVO on s).
    Source re-checked; S4.9 §8 PASS. Status: registered for S9d, not accepted (S49-D4), unchanged.
  - Research disposition: Naidu's IC-variance floor concerns cross-sectional ICs, not time-series signals (side
    material; research lead). Faber's GTAA = cell A1 × O3 (R-4; research lead). No change.

## EQ-MAP-2 XSMOM signal

- **Source:** PBL 2021 eqs. (24)–(27), pp. 136–137.
- **Canonical:** s_i = c_t(R_i − R̄)·σ_i^k, k ∈ {0, 1, 2}, with c_t such that the positive signals sum to 1.
- **Property (verified at S4.8):** k = 1 gives fully shrunk EPO weights XSMOM/(γσ) with constant total risk weight 2/γ; k = 2 gives weights XSMOM/γ.
- **Cross-check against Grinold (2026-10-18):** past outperformance R_i − R̄ has dispersion proportional to σ_i, so s_i/σ_i is independent of σ_i only for **k = 0**, the member consistent with a constant IC. k = 1 and k = 2 imply forecasting skill rising with volatility (correlation of |s/σ| with σ 0.40 and 0.57 in simulation). Grinold allows IC to differ by group (1994 fn. 7), so k = 1, 2 are hypotheses for S7 (IC by volatility bucket), not errors (`s49_alpha_sources.py`).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL eqs. (24)–(27), pp. 136–137, as printed (re-checked at S4.19 for the EQ-EPO entries); Grinold 1994 fn. 7,
    p. 15 (IC may differ by group). Published-version differences: n/a.
  - Source notation → canonical: k → ν ∈ {0, 1, 2}; c_t kept (XSMOM normaliser).
  - Dimensions: N × 1 · Units (owner Q-3, Q-15):
    - c_t normalises the base score c_t(R_i − R̄): its positive entries sum to 1 and its absolute negative entries
      sum to 1 (PBL eqs. 24–25, p. 136; p. 137, total risk weight constant "because of the definition of c_t").
      c_t does not depend on ν. The base score is a dimensionless normalised descriptor.
    - ν = 0: the signal is that descriptor. ν = 1, 2: the signal carries the units of σ^ν on the risk model's
      period, and its positive entries need not sum to 1. The entry's "positive signals sum to 1" is exact for
      ν = 0 and is read as the base score for ν = 1, 2.
    - No member is a return-calibrated forecast (R-2). In PBL's EPO the scale is absorbed by γ (eq. 21), but
      absorbable scale does not make a signal an authorised expected-return forecast (R-1). A μ-consuming
      method may receive it only through a mapping accepted at S9d (EQ-MAP-3 and EQ-MAP-5 are registered, not
      accepted). No new mapping or normalisation convention.
    · Basis: past 12-month returns on one common basis in the universe (a common rate cancels in R_i − R̄).
  - Assumptions · Constraints: n/a (signal) · Parameter authority: explicit (ν; S7 hypothesis for ν = 1, 2) ·
    Limiting cases: explicit · Numerical tests: link added below.
  - Evidence:
    - `s48_momentum_constructions.py` l. 46–47 (c_t on the base score), l. 48–49 (PBL eqs. 26–27: risk weights
      2/γ; weights XSMOM/γ);
    - `s49_alpha_sources.py` l. 54 (ν = 0 is the constant-IC member).
    Source re-checked; S4.9 §8 PASS. Status: registered for S9d, not accepted (S49-D4), unchanged.
  - Research disposition: Naidu's floor affects the cross-sectional IC estimation used in the S7 test of ν = 1, 2
    (research lead; S7, RQ-37). No change to the formula.

## EQ-MAP-3 Score to alpha (revised 2026-10-18)

- **Source:** Grinold & Kahn, *Advances*, ch. 3 eqs. (19)–(20) (governing); Grinold 1994 eq. (1), Example 3 (raw forecasts proportional to volatility), eqs. (2)–(4) (several signals), Example 5 (alpha eating); Michaud & Michaud 2008 ch. 12, pp. 109–111 (secondary); Clarke, de Silva & Thorley 2002 eq. (9) (same form).
- **Canonical:**
  - α_i = IC·ω_i·z_i, where ω_i is the volatility **of the return being forecast**: residual volatility for a benchmark-relative alpha (PC-D4, active α), total volatility for an absolute forecast.
  - z is standardised (mean 0, standard deviation 1, across assets and over time).
  - **Volatility step (Grinold 1994 Example 3):** when the raw forecast's dispersion is proportional to volatility, standardise g_i/ω_i, not g_i. Diagnostic: the correlation of |g_i| with ω_i against Grinold's fn. 9 benchmark m/√(1 + k²(1 − m²)), m = √(2/π), k = mean(ω)/sd(ω). Past returns (momentum) are this case (simulation: 0.40 against 0.40). Ranks and bounded categorical scores are not.
  - **Several signals:** α_i = ω_i·Σ_j IC*_j·z_{ij} (alphas add; they are not averaged). For correlated signals IC* are the regression weights (Grinold 1994 eqs. (3)–(4) for two signals). A fixed-weight composite score must be re-standardised and given its own IC: averaging four scores with pairwise correlation 0.2 leaves a dispersion of 0.63. The after-cost combination method is Grinold & Kahn ch. 9 ("Signal Weighting"), read at S9d.
  - Neutralised α_i − w_b′α (benchmark-relative use).
- **Authority:** IC assumed or estimated out of sample under S7, never fitted in-sample. Typical magnitudes: 0.05 good, 0.10 great (G&K ch. 3 Exhibit 5); IC ≈ IR/√N as a rough guide (Grinold 1994 fn. 6).
- **Properties (verified, `s49_signal_pc_compatibility.py`, `s49_alpha_sources.py`):** invariant to affine relabelling of a raw score, to monotone transforms of ranks and to the scale of a volatility-proportional forecast; w_b′α = 0 after neutralisation; Grinold 1994 Exhibits 3–5 reproduced; eqs. (3)–(4) equal the bivariate regression weights. Without the volatility step, momentum alphas imply a per-asset skill dispersion about 2.3 times as high in the most volatile third as in the least volatile third (1.0 with the step).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check, as printed:
    - *Advances* ch. 3 (md5 096bdb504af3; PDF pages):
      - eq. (15), the best linear unbiased estimate, p. 24;
      - eqs. (19)–(20) and Exhibit 5, p. 25;
      - eq. (22) IR = IC·√BR·TC, p. 28;
      - breadth, eqs. (23)–(24), p. 29.
    - Grinold 1994 (md5 65257025e2d7; printed = PDF + 8):
      - IC definition, p. 10;
      - eq. (1) and the standardisation of scores, p. 11;
      - Example 3, pp. 12–13;
      - eqs. (2)–(4) and Example 5, pp. 13–14;
      - fns. 6–9, p. 15.
    - CdST 2002 (md5 259e5b289c0e): eq. (9), p. 51.
    - Michaud & Michaud 2008 ch. 12 (secondary): not re-inspected (proportionate, Q-7).
    Published-version differences: n/a.
  - Source notation → canonical: k (fn. 9) → k_ω; Grinold's g, h kept; ω as defined in the family header.
  - Definitions (owner Q-1):
    - IC: the correlation of the forecast with the subsequent residual return over the forecast horizon.
    - Breadth BR (*Advances*): independent bets per year at average skill IC; a rate, not the number of assets.
    - IR: annual.
    - The rough guide IC ≈ IR/√N (Grinold 1994 fn. 6) prints N as the number of stocks, with an annual IR. It
      uses the stock count as a proxy for breadth, which assumes one independent bet per stock per year and
      independent residual forecasts. The source calls it a rough guideline. It is an approximation under these
      assumptions, not an identity. CdST state the generalised law with ≈ and equate breadth with the number of
      securities only under uncorrelated residuals (pp. 50–51).
    - Annualisation (owner Q-18), two separate sets of assumptions:
      - a per-period IR scales by √(periods per year) only under serially uncorrelated active portfolio returns
        with a stable mean and variance;
      - BR counts (periods per year) × (independent bets per period) only if the underlying bets are independent
        across assets and over time at average skill IC;
      - the first does not establish the second: serially uncorrelated active portfolio returns do not by
        themselves make the underlying bets independent.
    - Applicability: residual (benchmark-relative) forecasts with standardised scores (Grinold, G&K); absolute
      forecasts use total σ (as recorded); several signals use IC* regression weights (eqs. 3–4).
  - Model-implied breadth (kept distinct). Under a stipulated model in which the per-period IC has a
    non-diversifiable variance floor σ_F², a conditional derivation gives N_eff = N/(1 + Nσ_F²) in place of the
    stock count. This is not Grinold's breadth and does not redefine it. C-5 and R-11 are not adopted at S4.19;
    Naidu's findings stay a research proposition for S7 and S9d. No IC-calibration mechanism is introduced.
  - Dimensions: N × 1 · Units: α in return units per period of ω (R-2) · Basis: residual for active α, total for
    absolute forecasts (inherits: family header).
  - Assumptions · Constraints (benchmark neutrality) · Parameter authority · Limiting cases (IC = 0 gives α = 0) ·
    Numerical tests: explicit.
  - Evidence:
    - `s49_alpha_sources.py` l. 20–31 (Exhibits 3–5 and 7; eqs. (3)–(4) examples, GRI-1), l. 34–36 (fn. 9,
      GRI-2), l. 40–41 (eqs. (3)–(4) as regression weights), l. 44 (composite dispersion), l. 51 (volatility step
      for momentum);
    - `s49_signal_pc_compatibility.py` l. 34–36 (invariances), l. 41 (w_b′α = 0), l. 46 (units).
    Source re-checked; S4.9 §8 PASS. Status: registered for S9d, not accepted (S49-D4), unchanged.
  - Research disposition: C-5 / R-11 not adopted; Naidu → S7/S9d (research proposition); IC priors and haircuts
    → S7, RQ-26, RQ-37. Tier A SOL-2 (√((1 + 3·0.2)/4) = 0.632) is consistent; no action.

## EQ-MAP-4 Signals as Black–Litterman views

- **Source:** BL 1992; PBL 2021 Prop. 3 (EPO ≡ BL with Π = γΣa, Q = s, P = I, Ω = Λ).
- **Canonical:** Q from EQ-MAP-1/2/3; P = I (absolute views) or relative (long–short) view portfolios; Ω from confidence (He–Litterman τ·diag(PΣP′); Idzorek, IDZ-1).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL Prop. 3, p. 133, proof pp. 147–148 (re-checked at S4.19, EQ-EPO-4); BL 1992 and the
    He–Litterman and Idzorek Ω as recorded at EQ-BL-2 and EQ-BL-3. Published-version differences: n/a (BL); the
    He–Litterman GSAM working paper as recorded (SRCINV l. 251).
  - Source notation → canonical: Π = γΣa (anchor a); Q = s; P = I; Ω = Λ (PBL); BL's Ω is canonical.
  - Dimensions: Q in return units per period of Σ (R-2: from EQ-MAP-1/2/3, scaled) · Units · Basis: inherit
    EQ-BL-2.
  - Assumptions · Constraints · Parameter authority (τ, Ω per EQ-BL-2/3) · Limiting cases (Prop. 3: Λ → 0 gives
    MVO; τ → 0 gives the anchor) · Numerical tests: link added below.
  - Evidence: `s47_epo_pbl.py` l. 37 (BL posterior = EPO posterior) and l. 39–40 (Prop. 3 limits); the S4.4 and
    S4.7 BL reproductions (EQ-BL-2, BL-3). MAP-4 has no test of its own. Status: registered for S9d, not
    accepted (S49-D4), unchanged.
  - Research disposition: none.

## EQ-MAP-5 Characteristic-premium mapping for budget-neutral exposure maximisation (added 2026-10-25; owner decision REN-D3)

- **Source:** Renshaw, Gu, Candar & Ang (2026) and the iSTOXX methodology guide §118.1.3 (maximise exposure to the score under a tracking-error budget); `S4_SCORING_RENSHAW_ANG.md`.
- **Canonical:** α_i = λ·z_i with λ > 0 arbitrary. Within max (w − b)′z subject to (w − b)′Σ(w − b) ≤ TE², 1′w = 1 and linear constraints, the solution without binding bounds is w − b ∝ Σ⁻¹(z − z̄1), z̄ = 1′Σ⁻¹z / 1′Σ⁻¹1: the characteristic portfolio of z, i.e. active mean–variance with α ∝ z.
- **Admissibility (R-1 as refined):** only in budget-neutral, TE-constrained exposure maximisation, where the centring and scale of z do not affect the solution. Not admissible where the level or scale of μ matters (EQ-MAP-1 … 4 there).
- **Properties (verified, `s4ren_multifactor_reference.py`):** equals the closed form (P-R4); invariant to positive scaling and shifts of z, not to monotone non-linear transforms (P-R4); with diagonal residual risk positions scale as z/ω², against z/ω under EQ-MAP-3 (P-R5).
- **Use:** V0 for the reference multifactor composite; EQ-MAP-3 is the tested V1 (S7).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Renshaw, Gu, Candar & Ang (July 2026; md5 8828567fbd66): exposure maximisation under a 1%
    tracking-error budget, PDF p. 6. The iSTOXX guide §118.1.3 (website PDF, md5 5132886537fc per SRCINV) has no
    local copy and was not re-inspected (D-4). The closed form is a FinSol derivation (P-R4).
  - Source notation → canonical: λ → λ_z (positive and arbitrary); z̄ as printed; b = benchmark weights.
  - Dimensions: N × 1 · Units: λ_z·z is not return-calibrated; admissible only where centring and scale do not
    affect the solution (REN-D3) · Basis: the benchmark's.
  - Assumptions: no binding bounds for the closed form (explicit) · Constraints: TE, budget, linear (explicit) ·
    Parameter authority: REN-D3 · Limiting cases: n/a (closed form without binding bounds) · Numerical tests:
    explicit.
  - Evidence: `s4ren_multifactor_reference.py` l. 63–65 (P-R4: closed form; invariance to positive scaling and
    shift; not to monotone non-linear transforms), l. 68 (P-R5: z/ω² against z/ω). Recorded as verified in
    `S4_SCORING_RENSHAW_ANG.md` §6. Status: registered as the reference V0 under REN-D3, with acceptance at S9d,
    unchanged.
  - Research disposition: EQ-MAP-3 stays the tested V1 (S7), unchanged.

## EQ-TC-1 Transfer coefficient and the generalised fundamental law (diagnostic; added 2026-10-18)

- **Source:** Grinold & Kahn, *Advances*, ch. 3 eqs. (35)–(37) (governing): IR_P = IR_Q·ρ_PQ for any portfolio P, where Q is the unconstrained optimal "paper" portfolio and ρ_PQ the correlation of their residual returns. Clarke, de Silva & Thorley 2002 eqs. (6), (8), (11)–(12): TC = cross-sectional correlation of ω_i·Δw_i with α_i/ω_i; IR ≈ TC·IC·√N; ex post ρ_Δw,r ≈ TC·ρ_α,r + √(1 − TC²)·ρ_c,r.
- **Canonical:** TC = ρ_PQ. Under diagonal residual covariance and the zero-mean approximation it equals the CdST cross-sectional form (verified: difference < 0.02).
- **Use:** a construction diagnostic, reported ex ante for μ-consuming candidates and compositions (handed to S4.16), and an ex post decomposition separating signal success from constraint noise (S17). Never an admission criterion (ADR-0025).
- **Reference values (verified, `s49_alpha_sources.py`):** sign-only positions TC = √(2/π) ≈ 0.80; long-only at 5% tracking error ≈ 0.53–0.58 (CdST Table 1: 0.58); G&K Exhibit 11 (dropping the smallest positions) reproduced analytically; the four G&K investment examples (e.g. tactical asset allocation: IC 0.1, 12 bets a year, TC 0.5 → IR 0.17).
- **Requires a reference portfolio:** a benchmark (security domain) or, for SAA problems, the anchor (S4.10).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check, as printed:
    - *Advances* ch. 3 eqs. (35)–(37), the sign-only TC √(2/π) ≈ 0.8 and Exhibit 11, PDF p. 34; the four
      investment examples, PDF p. 36;
    - CdST 2002: breadth and the market-model assumption, p. 50; eqs. (6)–(8), with ≈ "motivated by an
      approximation in the proof", p. 51; eq. (11), p. 58; eq. (12), p. 59.
    Published-version differences: n/a.
  - Source notation → canonical: λ (eq. 35) → λ_GK; h_Q, h_P kept; TC = ρ_PQ.
  - Dimensions: scalar · Units: dimensionless (a correlation) · Basis: residual returns against the reference
    portfolio (a benchmark, or the anchor for SAA problems, S4.10).
  - Assumptions: the CdST form uses the zero-mean approximation (≈) · Constraints · Parameter authority:
    n/a (diagnostic) · Limiting cases: explicit (unconstrained TC ≈ 1; sign-only √(2/π)) · Numerical tests:
    explicit.
  - Fundamental law (owner Q-1): IR = IC·√BR·TC is printed with "=" in *Advances* (eq. 22), with BR as defined in
    the family header. CdST's generalised law is approximate (≈). Both are used here as diagnostics, not as
    identities on asset counts.
  - Evidence: `s49_alpha_sources.py` l. 61 (eqs. 35–37), l. 63 (sign-only TC), l. 66 (Exhibit 11), l. 69 (four
    examples), l. 75 (CdST Table 1), l. 90 and 93 (TC long-only; G&K ρ_PQ = CdST TC within 0.02). Source
    re-checked; S4.9 §8 PASS. Status: EXTRACTED · VERIFIED (diagnostic).
  - Research disposition: S4.16 (ex ante report), S17 (ex post decomposition); never an admission criterion
    (ADR-0025).

## S4.10 entries — anchors and benchmarks (`S4_ANCHOR_BENCHMARK.md`)

**Family header (S4.19, 2026-12-22).** Applies to EQ-ANC-1, EQ-FEAS-1, EQ-TEV-1, EQ-TEV-2 and EQ-GRS-1 unless the
entry states otherwise.
- **Decisions:** S410-D1 … D6 (2026-10-18; `S4_ANCHOR_BENCHMARK.md` §10).
- **Notation:** canonical per §0.
  Source-notation maps:
  - PBL w → θ_E; Σ̃ → Σ; Σ_w → Σ_{θE};
  - Roll V → Σ; Roll/Jorion a, b, c, d → a_R, b_R, c_R, d_R; T (TEV) → T_TE; Roll γ₁, γ₀, γ_B → g₁, g₀, g_B;
  - Roll R, Jorion E (expected returns) → μ;
  - GRS N → N_GRS (test assets excluding the benchmark).
  Local symbols: D, G, q₀, q₁, Δ₁, Δ₂, y, z, Δt.
  Canonical a is the anchor and b the benchmark.
- **Return basis (D5):**
  - currency, hedging: the problem's (AC-2); numéraire unresolved → S5, RQ-07;
  - horizon: the period of Σ (AC-2);
  - arithmetic; nominal;
  - total or excess:
    - EQ-ANC-1: excess (EPO);
    - EQ-TEV-1/2: total as printed, with the deviation results basis-free (x′1 = 0) and intermediate constants on
      one stated basis;
    - EQ-GRS-1: excess over r_f, annual SR and IR, Δt stated.
- **Risk objects:** Σ is the problem's authoritative conventional object (ADR-0027 D3.1, OD), consumed by ID. σ(a)
  comes from Σ (AC-5).
- **Parameter authority:**
  - anchor sources and defaults: S410-D2, S410-D3;
  - infeasible anchors: S410-D4;
  - roles of a benchmark: S410-D5;
  - total-risk constraint inside benchmark-relative candidates, TE only as a constraint: S410-D6;
  - θ_E grid: S47-D2(ii).
  No agent-selectable parameters.
- **Source versions:** published, except:
  - EQ-FEAS-1: derivation; bibliographic source not in hand;
  - EQ-GRS-1: GRS 1989 not in hand, cited through *Advances* ch. 20.

## EQ-ANC-1 Anchor slot and anchor contract

- **Source:** PBL 2021 eqs. (18)–(22), Prop. 3 (pp. 131–133); anchors 1/N and 1/σ in Table 1 (p. 135) and p. 136; BL 1992 (EQ-BL-1); taxonomy F-2, F-3.
- **Canonical:** μ̃ = (1 − w)s + wγVa with Σ_w = (1 − w)Σ̃ + wV; EPO^a(w) = Σ_w⁻¹μ̃/γ; γ from eq. (21) (EQ-EPO-3). The anchor a is a weight artefact from a declared source satisfying AC-1 … AC-7 (`S4_ANCHOR_BENCHMARK.md` §4).
- **Properties (verified, `s410_anchor_benchmark.py`):** w = 1 → a; for s = γΣa (anchor-implied returns) EPO^a(w) = a for every w (θ = 0); eq. (21) equalises σ(Σ_w⁻¹s/γ) and σ(a); at w = 0 the direction is anchor-free and the scale is σ(a); with a centred signal and the 1/N anchor, a′μ̃ = wγa′Va (the level comes from the anchor).
- **Projection of an infeasible anchor (S410-D4 options):** (i) renormalise eligible weights; (ii) ineligible weight to cash; (iii) risk-matched eligible mix + cash.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: PBL eqs. (18)–(22) and Prop. 3, pp. 131–133; Table 1, p. 135; Equity 6 (anchor 1/N) and
    Equity 7 (anchor 1/σ), p. 136 (published; md5 as recorded in `S4_MVO_FAMILY.md`). BL 1992 as EQ-BL-1. Published-version differences:
    n/a.
  - Source notation → canonical: w → θ_E; Σ̃ → Σ (authoritative; D3.1, OD); Σ_w → Σ_{θE}; EPO^a(w) → EPO^a(θ_E).
    "(θ = 0)" in the property line is the raw risk model of the S4.10 check (θ ↔ θ_R).
  - Dimensions: N × 1 · Units: μ̃ in expected excess return per period of Σ (R-2) · Basis: excess (family header).
  - Assumptions: AC-1 … AC-7 · Constraints: 𝓕 per V1; infeasible anchors per S410-D4 (projections (i)–(iii) are
    options; (ii) is decided) · Parameter authority: S410-D2, D3; S47-D2(ii) · Limiting cases: θ_E = 1 gives a;
    anchor-implied signals give a for every θ_E · Numerical tests: explicit.
  - S419-D2 (by risk dependency): with s = γΣa, μ̃ = γΣ_{θE}a, so x = a for every θ_E and every θ_R, provided the
    implied returns and the optimisation use the same object. R_{θ_R} preserves the diagonal, so the 1/σ anchor and
    V are unchanged. σ(a) from Σ (AC-5).
  - Evidence: `s410_anchor_benchmark.py` l. 38 (θ_E = 1), l. 40 (anchor-consistent signals), l. 42 (eq. 21),
    l. 44 (θ_E = 0), l. 49 (level from the anchor), l. 52 (anchors differ), l. 57–62 (infeasibility in the ASK; the
    three projections). `S4_ANCHOR_BENCHMARK.md` §11 PASS. Status unchanged.
  - Research disposition: none.

## EQ-FEAS-1 Household feasibility of an anchor or benchmark

- **Source:** VERIFIED-DERIVATION (transportation feasibility; supply–demand theorem, bibliographic source not in hand); account eligibility from the S3 registry.
- **Canonical:** classes j with target weights a_j (cash included, eligible everywhere), accounts k with wealth shares W_k and eligibility E_kj. Feasible ⇔ ∃ y_kj ≥ 0 with Σ_j y_kj = W_k, Σ_k y_kj = a_j, y_kj = 0 where E_kj = 0 ⇔ for every set J of classes, Σ_{j∈J} a_j ≤ Σ_{k: E_kj = 1 for some j ∈ J} W_k.
- **Numerical tests:** LP feasibility equals the cut condition in 300 random cases; ASK + ordinary account with a 60/40 anchor: infeasible at 70% of wealth in the ASK, feasible at 60% and 50%.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: VERIFIED-DERIVATION (transportation feasibility; the supply–demand theorem's bibliographic source
    is not in hand, as recorded). Account eligibility from the S3 registry.
  - Source notation → canonical: a_j are anchor or benchmark class weights (canonical a or b, cash included);
    W_k, E_kj, y_kj local.
  - Dimensions: classes × accounts · Units: fractions of household wealth · Basis: n/a (weights).
  - Assumptions: cash eligible everywhere · Constraints: eligibility, budget · Parameter authority: S410-D4 ·
    Limiting cases: explicit (ASK share 70% infeasible; 60%, 50% feasible) · Numerical tests: link added below.
  - Evidence: `s410_anchor_benchmark.py` l. 78 (ASK cases), l. 81 (LP = cut condition, 300 random cases).
    S4.10 §11 PASS. Status unchanged.
  - Research disposition: none (S13a asset location consistent with EQ-FEAS-1).

## EQ-TEV-1 Minimum tracking-error-variance portfolios (Roll 1992)

- **Source:** Roll 1992, eqs. (1)–(5), Appendix A.1–A.6, pp. 15–22.
- **Canonical:** a = R′V⁻¹R, b = R′V⁻¹1, c = 1′V⁻¹1; q₀ = V⁻¹1/c (R₀ = b/c, σ₀² = 1/c); q₁ = V⁻¹R/b (R₁ = a/b, σ₁² = a/b²). Deviation x = D(q₁ − q₀), D = G/(R₁ − R₀); T = D²(σ₁² − σ₀²); σ²_P = σ²_B + T + 2Dσ₀²(R_B/R₀ − 1); β_P|B = 1 + D(σ₀²/σ²_B)(R_B/R₀ − 1). With a beta constraint, x = γ₁q₁ + γ₀q₀ + γ_Bq_B, γ₁ + γ₀ + γ_B = 0 (ROLL-1: the "−γ_B" in (A-10) is a sign slip).
- **Properties (verified):** x independent of the benchmark; β > 1 when R_B > R₀ and G > 0; dominating portfolios have β < 1; constant variance distance to the efficient frontier; fn. 10 condition.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Roll 1992 (scan; md5 72aacfe8d9c7, zip 6035a5943b58), eqs. (1)–(5), App. A.1–A.6,
    pp. 15–22. (A-10) is printed on p. 21 as "x = γ₁q₁ + γ₀q₀ − γ_Bq_B" (ROLL-1). Published-version differences:
    n/a.
  - Source notation → canonical: V → Σ; a, b, c → a_R, b_R, c_R; T → T_TE; γ₁, γ₀, γ_B → g₁, g₀, g_B (not the
    mean–variance γ); R → μ; q_B → b.
  - Dimensions: N × 1 (x, q₀, q₁) · Units: per period of Σ · Basis: total expected returns as printed. The
    deviation x and β are basis-free (x′1 = 0); R₀, R₁, q₁, D and R_B/R₀ are computed on one stated basis.
  - Assumptions: fully invested, no riskless asset, Σ PD · Constraints: x′1 = 0; x′μ = G; optional beta ·
    Parameter authority: S410-D6 (TE only as a constraint) · Limiting cases: explicit · Numerical tests: link added
    below.
  - Evidence: `s410_anchor_benchmark.py` l. 87 (q₀, q₁), l. 94–98 (eqs. 1–4), l. 99 (β > 1), l. 100 (A.4),
    l. 107–108 (eq. 5 and ROLL-1), l. 111 (A.5), l. 113 (fn. 10). S4.10 §11 PASS. Status unchanged.
  - Research disposition: none.

## EQ-TEV-2 Constant-TEV frontier and the total-risk constraint (Jorion 2003)

- **Source:** Jorion 2003, eqs. (B3)–(B6), (C6), (C17), Theorems 2a–2d, Tables 1–3, pp. 71–80.
- **Canonical:** d = a − b²/c; TEV frontier x = √(T/d)V⁻¹(E − μ_MV1), μ_ε = √(dT), σ²_P = σ²_B + 2√(T/d)Δ₁ + T, with Δ₁ = μ_B − μ_MV, Δ₂ = σ²_B − σ²_MV. Constant-TEV ellipse: dy² + 4Δ₂z² − 4Δ₁yz − 4T(dΔ₂ − Δ₁²) = 0, y = σ²_P − σ²_B − T, z = μ_P − μ_B. With σ_P = σ_B: z = −TΔ₁/(2Δ₂) + √(T(d − Δ₁²/Δ₂)(1 − T/(4Δ₂))).
- **Properties (verified):** (B3)–(B6) exact; (C6) and (C17) against numerical optimisation; Tables 1–3 and Theorems 2a–2d reproduced with σ_B = 13.76% (Table 1 prints 13.8%).
- **Use:** S410-D6 (total-risk constraint inside benchmark-relative candidates).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Jorion 2003 (md5 95459d8a7589, zip 321bd35eb785; printed = PDF + 69): Table 1, p. 73;
    Table 3, p. 77; (B3)–(B6), p. 78; (C6), p. 79; Theorems 2a–2d, p. 80; (C17), p. 81. The entry's "pp. 71–80" is
    read as pp. 71–81. Published-version differences: n/a.
  - Source notation → canonical: d → d_R; T → T_TE; E → μ; Δ₁, Δ₂, y, z local; V⁻¹ → Σ⁻¹.
  - Dimensions: scalars and N × 1 · Units: per period of Σ · Basis: as EQ-TEV-1 (the frontier, d_R, the ellipse and
    the total-risk constraint are basis-free).
  - Assumptions, constraints: explicit · Parameter authority: S410-D6 (total-risk constraint inside every
    benchmark-relative candidate; clarification of EQ-SPLIT-1 at G4, not resolved here) · Limiting cases:
    explicit · Numerical tests: link added below.
  - Evidence: `s410_anchor_benchmark.py` l. 121–122 ((B4), (B6)), l. 132 (ellipse (C6)), l. 138 ((C17) against
    numerical optimisation), l. 143–167 (Tables 1–3, Theorems 2a–2d; σ_B = 13.76%). S4.10 §11 PASS. Status
    unchanged.
  - Research disposition: none.

## EQ-GRS-1 Benchmark efficiency (diagnostic candidate)

- **Source:** Grinold & Kahn, *Advances*, ch. 20 (Grinold 1992, revised 2018), eq. (4) and fn. 8; Gibbons, Ross & Shanken 1989 (not in hand).
- **Canonical:** SR²_H = SR²_B + IR²_H; F = ((T − N − 1)/N)·IR²_H·Δt/(1 + SR²_B·Δt) ~ F(N, T − N − 1) under benchmark efficiency, **N = number of test assets excluding the benchmark** (GKA-1).
- **Properties (verified):** identity ex ante and in Exhibit 5; Exhibit 6 F statistics consistent with N = 4; null simulation: N = 4 has size ≈ 5%, N = 5 under-rejects.
- **Use:** candidate for S7 evaluation design and S16 monitoring; not adopted.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: *Advances* ch. 20 (md5 096bdb504af3; PDF pp. 473–488): eq. (3) and eq. (4),
    F = k·IR²_H·Δt/(1 + SR²_B·Δt), k = (T − N − 1)/N, PDF p. 479 (rendered); Δt = 1/12 and annual SR_B and IR_H,
    PDF p. 480; fn. 3 (the original article used N = 4, not counting the benchmark), fn. 8 (SR²_H = SR²_B + IR²_H,
    GRS eq. 23), fn. 12 (t ≈ IR·√years, "approximation"), PDF pp. 487–488. GRS 1989 not in hand.
  - Source notation → canonical: N → N_GRS (test assets excluding the benchmark; GKA-1); T observations; IR and SR
    annual, with the period stated (Q-1).
  - Dimensions: scalars · Units: SR and IR annual; Δt in years · Basis: excess over r_f.
  - Assumptions: the GRS null (normal i.i.d. returns; PDF p. 474); fn. 12's t-approximation rests on the
    IR-annualisation assumptions (Q-18) · Constraints: N_GRS < T − 1 · Parameter authority: n/a (diagnostic) ·
    Limiting cases: n/a · Numerical tests: link added below.
  - Evidence: `s410_anchor_benchmark.py` l. 175 (fn. 8 identity, ex ante), l. 181 (Exhibit 5 data), l. 183
    (Exhibit 6 with N = 4; GKA-1), l. 190 (null size at N = 4 ≈ 5%; N = 5 under-rejects; a simulation, consistency
    only), l. 191 (fn. 12). S4.10 §11 PASS. Status: diagnostic candidate, not adopted; never an admission criterion.
  - Research disposition: S7 evaluation design and S16 monitoring (candidate).

## S4.11 entries — risk-structured methods (`S4_RISK_STRUCTURED.md`)

GMV itself is EQ-MVO-4 (unconstrained) and EQ-MVO-4a (long-only, Jagannathan–Ma); the constraint set follows S411-D1.

**Family header (S4.19, 2026-12-22).** Applies to EQ-RS-1 … EQ-RS-5 unless the entry states otherwise.
- **Decisions:** S411-D1 … D5 (2026-10-18; `S4_RISK_STRUCTURED.md` §4):
  - GMV constraint set;
  - HRP V1 in production with V0 as the reproduction oracle;
  - MinCorr in production with MinCorr2 as a sensitivity variant;
  - post-processing of Policy Statement bounds (S4.20);
  - typed failure records (S4.20).
- **Notation:** canonical per §0.
  Maps:
  - RS-1 c → c_ERC, β_i → β_i^P;
  - RS-2 α → α_HRP;
  - RS-4 m, s → m_ρ, s_ρ; a_i → ā_i; r → r_rank; p → p_rank; t_i → t_i^MC;
  - n → N.
- **Return basis (D5):** n/a for the weights (risk-only methods; no μ). Σ is on the problem's numéraire and period
  (ADR-0027 D3).
- **Risk objects:** Σ only. HRP and MinCorr use correlations and variances separately (S4.11 §6). Where Σ is built
  from raw sample covariance, Σ = Σ₀ under D3.1 (OD).
- **Parameter authority:** S411-D1 … D5; the MinCorr rank power is 1 (S411-D3). No agent-selectable parameters.
- **Source versions:**
  - EQ-RS-1 MRT: May 2009 working version; *JPM* 36(4) 2010 governs;
  - EQ-RS-2 López de Prado: 23 May 2016 working version; *JPM* 42(4) governs.
  Both: reconciled against the working version (accepted under D-3, SRCINV l. 189); the published version governs;
  published-version differences unchecked.
  EQ-RS-4: authors' release, no later version known. Others: published.
- **Ladder (unchanged):** PC-C1 … PC-C5 SOURCE REVIEWED · MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source
  level); specification decided (S411-D1 … D5).

## EQ-RS-1 Risk contributions and equal risk contribution (PC-C2)

- **Source:** Maillard, Roncalli & Teïletche (working version May 2009; *JPM* 36(4) 2010 governs), eqs. (1)–(8), §3.5, App. A.1, A.3; Spinu 2013 eqs. (3)–(4), Thm 3.4.
- **Canonical:** σ(x) = √(x′Σx); marginal risk ∂σ/∂x_i = (Σx)_i/σ(x); risk contribution σ_i(x) = x_i(Σx)_i/σ(x), Σσ_i = σ (Euler). ERC: x ∈ [0, 1]ⁿ, 1′x = 1, x_i(Σx)_i equal for all i ⇔ x_i = 1/(nβ_i), β_i = (Σx)_i/σ²(x) ⇔ argmin σ(x) s.t. Σ ln x_i ≥ c, 1′x = 1 (c set by the ERC portfolio). Constant correlation: x_i ∝ 1/σ_i. Equal volatilities: x_i ∝ 1/Σ_k x_kρ_ik.
- **Properties (verified, `s411_risk_structured.py`):** MRT §4.1 tables; unique long-only solution; σ_GMV ≤ σ_ERC ≤ σ_1/N; ERC = GMV at ρ = −1/(n−1); ERC = MSR under constant correlation and equal Sharpe ratios.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: MRT working version May 2009 (md5 885b0373e72c): eqs. (1)–(8), §3.5, App. A.1, A.3, §4.1
    tables. Spinu 2013 (md5 7152aad7f6f6): eqs. (3)–(4), Thm 3.4. Reconciled against the working version (accepted
    under D-3, SRCINV l. 189). *JPM* 36(4) 2010 governs. Published-version differences: unchecked.
  - Source notation → canonical: n → N; c → c_ERC; β_i → β_i^P (beta of asset i to the portfolio).
  - Dimensions: N × 1 · Units: weights; risk contributions in σ units · Basis: n/a (risk-only).
  - Assumptions: Σ PD · Constraints: long-only, budget (MRT); Policy Statement bounds by post-processing (S411-D4,
    S4.20) · Parameter authority: none · Limiting cases: explicit · Numerical tests: explicit.
  - Evidence: `s411_risk_structured.py` l. 70–77 (eq. 3; §4.1 tables; eq. 5), l. 81–83 (log-barrier form, eq. 8),
    l. 86 (σ_GMV ≤ σ_ERC ≤ σ_1/N), l. 90–101 (uniqueness; limits; §3.5); `s44_risk_parity_spinu.py` l. 19, 27.
    S4.11 §5 PASS. Status unchanged.
  - Research disposition: constrained risk budgeting (S4.14 lead), unchanged.

## EQ-RS-2 Hierarchical risk parity (PC-C3)

- **Source:** López de Prado 2016, pp. 5–8, Appendix A.3–A.4, p. 11 (tree split).
- **Canonical:** d_ij = √(½(1 − ρ_ij)) (ρ clipped to [−1, 1], HRP-2); d̃ = Euclidean distance between columns of d; single linkage. V0: quasi-diagonal order, bisection of the ordered list. V1: bisection along the dendrogram's children. At each split: V_k = w̃′Σ_k w̃ with inverse-variance w̃ in cluster k; α = 1 − V₁/(V₁ + V₂).
- **Properties (verified):** Exhibit 7 (V0, exact; S4.4); V1 permutation-invariant; V0 order-dependent (HRP-1); uncorrelated assets → 1/σ²; two assets → inverse variance.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: López de Prado, version of 23 May 2016 (md5 575345cad8d5): stages pp. 5–8; App. A.3–A.4; tree
    split p. 11; Exhibit 7. Reconciled against the working version (accepted under D-3, SRCINV l. 189). *JPM* 42(4)
    governs. Published-version differences: unchecked.
  - Source notation → canonical: α → α_HRP (split factor); d, d̃, V_k, w̃ local.
  - Dimensions: N × 1 · Units: weights · Basis: n/a (risk-only; uses correlations and variances).
  - Assumptions: ρ clipped to [−1, 1] (HRP-2) · Constraints: post-processing (S411-D4) · Parameter authority:
    S411-D2 (V1 in production; V0 the oracle) · Limiting cases: explicit · Numerical tests: explicit.
  - Evidence: `s44_hrp_lopez_de_prado.py` l. 41–47 (Exhibit 7, exact), l. 61 (V0 order-dependent);
    `s411_risk_structured.py` l. 132–137 (V1 invariant; V0 order dependence; canonical determinism), l. 139–141
    (uncorrelated → 1/σ²; two assets → inverse variance), l. 142 (clipping). S4.4 and S4.11 §5 PASS. Status
    unchanged.
  - Research disposition: none.

## EQ-RS-3 Diversification ratio and most-diversified portfolio (PC-C4)

- **Source:** Choueifaty & Coignard 2008, eqs. (1)–(9), (11)–(12), pp. 41–43, 47–48.
- **Canonical:** DR(w) = w′σ/√(w′Σw); MDP = argmax DR under the constraint set; unconstrained MDP ∝ σ⁻¹C⁻¹1; long-only: min y′Cy s.t. 1′y = 1, y ≥ 0, w ∝ y/σ. ρ(P, M) = DR(P)/DR(M); ρ(i, M) = 1/DR(M) for held assets.
- **Properties (verified):** Examples 1–2; MDP = GMV with equal volatilities; MDP = 1/σ with constant correlation; implied returns: MDP ⇔ μ ∝ σ, GMV ⇔ μ constant, cap weights ⇔ μ_i ∝ ρ_iBσ_i.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Choueifaty & Coignard 2008 (md5 6c2a655f2c23; printed = PDF + 39): eq. (1) and Examples 1–2,
    p. 41; eqs. (6), (8), p. 42; eq. (9), p. 43; eqs. (11)–(12), pp. 47–48. Published-version differences: n/a.
  - Source notation → canonical: w (weights) as printed; C the correlation matrix (canonical); y local.
  - Dimensions: N × 1 · Units: DR dimensionless · Basis: n/a (risk-only).
  - Assumptions, constraints: explicit (long-only form; their 4% contribution cap and UCITS limits are
    implementation constraints, not the method) · Parameter authority: none · Limiting cases: explicit ·
    Numerical tests: link added below.
  - Evidence: `s411_risk_structured.py` l. 145–146 (Examples 1–2), l. 152–154 (eqs. (4), (6)–(8)), l. 156 (KKT),
    l. 157 (equal volatilities: MDP = GMV), l. 159 (constant correlation: MDP = 1/σ = ERC), l. 160–162 (implied
    returns; eqs. (11)–(12)), l. 163. S4.11 §5 PASS. Status unchanged.
  - Research disposition: none. The S4_PLAN annotation ("MD = GMV when volatilities are equal") is S4.11's hand-off,
    unchanged.

## EQ-RS-4 Minimum correlation (PC-C5)

- **Source:** Varadi, Kapler, Bee & Rittenhouse 2012, pp. 13–16; Kapler's `min.corr`, `min.corr2` (issues MCA-1 … MCA-4).
- **Canonical:** MinCorr: m, s = mean and sample SD of the off-diagonal ρ_ij; A_ij = 1 − Φ((ρ_ij − m)/s) (A_ii = 0); a_i = Σ_j A_ij/(n − 1); rank weights r = rank_desc(a)^p/Σ (p = 1); w = r′A, normalised; x_i ∝ w_i/σ_i. MinCorr2: ρ̄_i = row means with the diagonal set to 0; t_i = 1 − Φ((ρ̄_i − m₀)/s₀); r = rank_desc(t)^p/Σ; w = r′(1 − C) with C's diagonal 0, normalised; x_i ∝ w_i/σ_i.
- **Domain (MCA-4):** s > 0 required: N ≥ 3 and non-constant correlations (MinCorr); for MinCorr2 also unequal row means.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Varadi, Kapler, Bee & Rittenhouse 2012 (authors' release; md5 c56c05f40ef4): algorithm steps
    pp. 13–14; numerical examples pp. 15–16, with the labels swapped (MCA-1, confirmed on p. 16). Kapler's
    `min.corr`, `min.corr2` read, never executed. No later version known; no governing published version.
  - Source notation → canonical: m, s → m_ρ, s_ρ; a_i → ā_i; r → r_rank; p → p_rank (= 1); t_i → t_i^MC; A local.
  - Dimensions: N × 1 · Units: weights · Basis: n/a (risk-only; uses correlations and volatilities).
  - Assumptions: the domain s_ρ > 0 (MCA-4) · Constraints: post-processing (S411-D4) · Parameter authority:
    S411-D3 (MinCorr in production; MinCorr2 sensitivity; rank power 1) · Limiting cases: undefined outside the
    domain, with a typed failure (S411-D5) · Numerical tests: link added below.
  - S419-D2 (by risk dependency): for 0 ≤ θ_R < 1 and s_ρ > 0, MinCorr is invariant to R_{θ_R}, because m_ρ and s_ρ
    scale by (1 − θ_R). At θ_R = 1 every off-diagonal correlation is zero and the standardisation is undefined (the
    0.05 baseline is unaffected). MinCorr2 is not invariant (w = r′(1 − C)).
  - Evidence: `s411_risk_structured.py` l. 178–179 (paper intermediates; MCA-1), l. 183–185 (budget, positivity,
    permutation, common volatility scale), l. 186–189 (domain; MCA-4), l. 195–196. S4.11 §5 PASS. Status unchanged.
  - Research disposition: C5 × O2 research lane (S4.14), unchanged.

## EQ-RS-5 Long-only minimum variance under a single-index model (supporting PC-C1)

- **Source:** Clarke, de Silva & Thorley 2011, eqs. (1)–(2), (A-2)–(A-7), pp. 34, 43–44.
- **Canonical:** Σ = σ²_M ββ′ + diag(σ²_ε); β_LS = (1 + σ²_M Σβ_i²/σ²_εi)/(σ²_M Σβ_i/σ²_εi); unconstrained w_i = (σ²_MV/σ²_εi)(1 − β_i/β_LS); long-only w_i = (σ²_LMV/σ²_εi)(1 − β_i/β_L) for β_i < β_L, else 0, with β_L from (A-6) over held securities (running sums from the lowest beta); β_MV = σ²_MV/(σ²_M β_LS).
- **Properties (verified):** equals the numerical long-only QP (150 synthetic stocks; 33 held; β_L 0.79, β_LS 1.16).
- **Use:** verification oracle and agent-readable intuition for PC-C1.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Clarke, de Silva & Thorley 2011 (md5 925a66809d51; pp. 31–45): eqs. (1)–(2), p. 34;
    (A-2) … (A-7), pp. 43–44. Published. Supporting only: PC-C1's governing source is CdST 2006 (SRCINV l. 267).
  - Source notation → canonical: as printed (σ_M, β, σ_ε, β_LS, β_L local); w = long-only weights.
  - Dimensions: N × 1 · Units: weights · Basis: n/a (risk-only).
  - Assumptions: single-index Σ · Constraints: long-only, budget · Parameter authority: none · Limiting cases:
    explicit · Numerical tests: link added below.
  - Evidence: `s411_risk_structured.py` l. 55–56 (eq. (1); (A-7)), l. 62 (eq. (2) = the numerical long-only QP).
    S4.11 §5 PASS. Status unchanged (verification oracle and agent-readable intuition for PC-C1).
  - Research disposition: CdST's covariance choices → S10 estimator candidates (S4.11 §6), unchanged.


## S4.12a entries — scenario and downside methods (`S4_NON_TRADITIONAL.md`)

Specification choices decided by the owner 2026-10-18, option (a) in each: S412-D1 (V0 min-CVaR on demeaned scenarios, β = 0.95), S412-D2 (relative compounded MaxDD, convex form), S412-D3 (ERC-CVaR, convex form), S412-D5 (max Sortino, MAR = cash rate), S412-D6 (EQ-SCN-1 location rule).

**Family header (S4.19, 2026-12-22).** Applies to EQ-NT-1, EQ-NT-2, EQ-NT-3, EQ-DS-1, EQ-DS-2 and EQ-SCN-1 unless the
entry states otherwise.
- **Decisions:** S412-D1, D2, D3, D5, D6 (2026-10-18, option (a)); F-1 (2026-10-28, clarifying S412-D6).
- **Notation:** canonical per §0.
  Maps:
  - R&U α → α_RU, β → β_c, q → q_S, R (target) → r_tgt;
  - CUZ w_k → R^u_k, α → α_CDD, γ → γ_DD, L_k → LW_k, D_k → DD_k;
  - BCP C_i → CC_i;
  - K&S d → δ_KS, N(·) → Φ(·);
  - DS-2 λ → λ_DS;
  - SCN-1 n → i, s → m, φ → φ_rec.
- **Return basis (D5):** S412-D6 and F-1:
  - μ-free uses: demeaned excess returns (cash rate not added back);
  - μ-consuming uses: centred on S9's μ, basis declared in the S4.20 contract; defaults D2 total, B5 total with
    MAR = the cash rate;
  - raw historical location never used;
  - numéraire → S5, RQ-07;
  - horizon: the scenario period, stated; arithmetic except the compounded drawdown (S412-D2).
- **Risk objects:**
  - scenario sets and paths (S4.13): standardised history z, σ from S10, recency weights;
  - co-moments M3/M4 for modified CVaR (reproduction oracle only).
  S419-D2's 5% layer applies to raw sample covariance and semicovariance, not to scenario sets.
- **Parameter authority:**
  - β_c = 0.95 (S412-D1);
  - γ_DD = the Policy Statement limit, α_CDD = 1 (S412-D2);
  - MAR = the cash rate per period (S412-D5);
  - location rule (S412-D6).
  No agent-selectable parameters.
- **Source versions:**
  - R&U, CUZ, BCP: reconciled against the working version (accepted under D-3, SRCINV l. 189); the published
    version governs; published-version differences unchecked;
  - Sortino & Price 1994: not in hand;
  - others: published.
- **Ladder (unchanged):** PC-D1, D2, D3 and PC-B5 SOURCE REVIEWED · MATHEMATICS EXTRACTED · COMPUTATION VERIFIED
  (source level); specification decided.

## EQ-NT-1 CVaR and its scenario linear programme (PC-D1)

- **Source:** Rockafellar & Uryasev (preprint 5 Sep 1999; *J. Risk* 2(3) 2000 governs), Theorems 1–2 (eqs. 4–10), eq. (17), Proposition with eqs. (18)–(19), pp. 3–10.
- **Canonical:**
  - Loss f(x, y) = −y′x.
  - F_β(x, α) = α + (1/(q(1−β)))Σ_k[−y_k′x − α]⁺; CVaR_β(x) = min_α F_β(x, α); VaR_β(x) = the left end of the argmin set.
  - LP: min α + (1/(q(1−β)))Σu_k s.t. u_k ≥ −y_k′x − α, u ≥ 0, x ∈ X. V1 adds μ′x ≥ R.
  - Normal losses: VaR = −μ′x + c₁σ, CVaR = −μ′x + c₂σ, with c₁ = √2 erf⁻¹(2β−1) and c₂ = [√(2π) exp([erf⁻¹(2β−1)]²)(1−β)]⁻¹ = φ(Φ⁻¹β)/(1−β) (RU-1).
- **Discrete scenarios (RU-2):** the LP value equals (1/(1−β))∫_β^1 VaR_u du with VaR_u the empirical quantile, including ties and non-integer βq. The naive mean beyond VaR does not.
- **Properties (verified, `s412_cvar_ru.py`):** Tables 3–4 (exact / 10⁻⁶); Tables 5–6 within sampling error; NT-1 (location dependence; demeaned normal → GMV).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: R&U preprint of 5 Sep 1999 (md5 ee8f86ef5b31): Theorems 1–2, pp. 5–7; eq. (17), p. 8;
    eqs. (18)–(19), pp. 10–11. Reconciled against the working version (accepted under D-3, SRCINV l. 189). *J. Risk*
    2(3) 2000 governs. Published-version differences: unchecked.
  - Source notation → canonical: α → α_RU; β → β_c; q → q_S; R → r_tgt; f(x, y) = −y′x as printed.
  - Dimensions: q_S × N scenarios · Units: loss per scenario period · Basis: S412-D6 (V0 demeaned; V1 centred on μ).
  - Assumptions: R&U's continuity (RU-2); the discrete LP is the contract definition, never the naive tail mean ·
    Constraints: X per V1 · Parameter authority: β_c = 0.95 (S412-D1) · Limiting cases: demeaned normal → GMV ·
    Numerical tests: explicit.
  - Evidence: `s412_cvar_ru.py` l. 20 (Table 3), l. 29–31 (eqs. (18)–(19), Table 4, RU-1), l. 48–52 (Tables 5–6,
    within sampling error), l. 61 (RU-3), l. 76–78 (RU-2), l. 90–97 (NT-1: location dependence; demeaned → GMV).
    S4.12 §5 PASS. Status unchanged.
  - Research disposition: none.

## EQ-NT-2 Drawdown measures and drawdown-constrained portfolios (PC-D2)

- **Source:** Chekhlov, Uryasev & Zabarankin (UF report 2003-15; *IJTAF* 8(1) 2005 governs), eqs. 6–7, 14, 16–17, 25, 30–31, 47, 49, 55–56. The relative form is a derivation (CDD-3).
- **Canonical:**
  - CUZ: w_k = Σ_{t≤k} r_t′x; ξ_k = max_{j≤k} w_j − w_k; CDD_α = CVaR_α(ξ); path LP via y_k ≥ y_{k−1} − r_k′x, y ≥ 0; problem max mean s.t. CDD_α ≤ γ.
  - Relative: L_k = Σ_{t≤k} ln(1 + r_t′x); D_k = max_{j≤k} L_j − L_k; relative drawdown 1 − e^{−D_k}.
  - MaxDD_rel ≤ γ ⇔ −Σ_{t∈(j,k]} ln(1 + r_t′x) ≤ −ln(1 − γ) for all j < k (convex).
  - γ_min = min_{x∈X} MaxDD(x): one LP (CUZ) or one convex programme (relative).
- **Properties (verified, `s44_drawdown_cdd.py`, `s412_drawdown_tail.py`):** CUZ equivalences; relative = 1 − e^{−log DD}; log DD ≥ CUZ DD; no bound between CUZ and relative in either direction (CDD-1); feasibility iff γ ≥ γ_min (CDD-2); midpoint convexity of log MaxDD and log CDD; exact binding.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: CUZ, UF report 2003-15 (md5 597c81fcff3f): eqs. 6–7, p. 6; 14–17, pp. 9–11; 25, 30–31,
    pp. 14–16; 47–56, pp. 20–21. Reconciled against the working version (accepted under D-3, SRCINV l. 189). *IJTAF*
    8(1) 2005 governs. Published-version differences: unchecked. The relative form is a derivation (CDD-3).
  - Source notation → canonical: w_k → R^u_k; α → α_CDD; γ → γ_DD; L_k → LW_k; D_k → DD_k; y_k local.
  - Dimensions: T × N paths · Units: fractions of wealth · Basis: total by default (F-1, a drawdown concerns
    wealth); centred on S9's μ (S412-D6).
  - Assumptions, constraints: explicit · Parameter authority: S412-D2 (relative compounded MaxDD; γ_DD = the Policy
    Statement limit; α_CDD = 1; CUZ LP the V0 oracle) · Limiting cases: infeasible exactly below γ_min (CDD-2) ·
    Numerical tests: explicit.
  - Evidence: `s44_drawdown_cdd.py` l. 31–32 (definition = LP = knapsack = path LP; eq. 17), l. 42–43 (binding;
    CDD-2); `s412_drawdown_tail.py` l. 17–20 (relative = 1 − e^(−log DD); CDD-1 both directions), l. 39–40
    (γ_min; CDD-2), l. 48–54 (convexity, CDD-3), l. 60–61 (exact binding; CUZ differs), l. 63 (drift moves γ_min).
    S4.12 §5 PASS. Status unchanged.
  - Research disposition: none (the CDD-3 form is available to S13/G4 for exact Policy Statement checks).

## EQ-NT-3 CVaR contributions, tail-risk parity and modified CVaR (PC-D3)

- **Source:** Boudt, Carl & Peterson (version 24 May 2012; *J. Risk* 15(3) 2013 governs), eqs. 2–7, 10, 11, 14, 15; Appendix eqs. 21–22.
- **Canonical:**
  - Contributions: C_i = w_i ∂CVaR/∂w_i; Σ_i C_i = CVaR; scenario form C_i = w_i E[−r_i | loss ≥ VaR].
  - ERC-CVaR: C_i = CVaR/N. MCC: argmin max_i C_i = argmin CVaR · max_i(C_i/CVaR).
  - Convex ERC form on scenario CVaR (derivation): y* = argmin CVaR(y) − (1/N)Σ ln y_i, w = y*/1′y*.
  - Modified CVaR: Cornish–Fisher quantile (21) and Edgeworth expectation (22) from skewness and excess kurtosis of w′r (co-moments M3, M4).
- **Existence (BCP-4):** (Σw)_i/σ_p ≤ σ_i ⇒ C_i ≤ w_i(−μ_i + c₂σ_i). If μ_i ≥ c₂σ_i, then C_i < 0 for all w_i > 0 and no long-only ERC-CVaR exists. On demeaned, non-degenerate scenarios a unique solution exists.
- **Properties (verified):** Euler; Gaussian limit; Prop. (15) (S4.4); demeaned Gaussian ERC-CVaR = ERC; BCP-1 coincidence and divergence; BCP-5 accuracy; determinism (BCP-3).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: BCP, version of 24 May 2012 (md5 a6b28ba66935): eqs. 2–7, pp. 5–7; 10–11, p. 9; 14–15,
    p. 10; Appendix eqs. 21–22, pp. 32–33. Reconciled against the working version (accepted under D-3, SRCINV l. 189).
    *J. Risk* 15(3) 2013 governs. Published-version differences: unchecked.
  - Source notation → canonical: C_i → CC_i; w (weights) as printed; y local; M3, M4 co-moments.
  - Dimensions: N × 1 · Units: CVaR units per scenario period · Basis: demeaned (μ-free; S412-D3, D6).
  - Assumptions: BCP-4 existence (μ_i ≥ c₂σ_i excludes a long-only solution; demeaned scenarios exist) ·
    Constraints: bounds by post-processing (S411-D4) · Parameter authority: S412-D3 · Limiting cases: demeaned
    Gaussian ERC-CVaR = ERC · Numerical tests: link added below.
  - Evidence: `s44_cvar_budgets_bcp.py` l. 17 (I_q), l. 29 (Gaussian limit), l. 32 (Euler, eq. 3), l. 35
    (Prop. 15); `s412_drawdown_tail.py` l. 93–94 (μ = 0: ERC-CVaR = ERC; with the mean: different), l. 98–100
    (BCP-4), l. 102–113 (MCC; BCP-1 coincidence and divergence; BCP-3 determinism), l. 137–139 (BCP-5 accuracy),
    l. 152–153 (convex log-barrier: same solution from every start; equal contributions). S4.12 §5 PASS. Status
    unchanged.
  - Research disposition: modified CVaR stays the reproduction oracle (BCP-5).

## EQ-DS-1 Target semivariance, downside deviation and the Sortino ratio (PC-B5)

- **Source:** Sortino & van der Meer 1991, fn. 3, p. 31; MTXY 1993 eqs. (3.1a)–(3.1b), p. 311; Kahn & Stefek (*Advances* ch. 27) eqs. A5–A10; Cesarone et al. 2026 eqs. (1)–(2). Ratio: Sortino & Price 1994 (not in hand).
- **Canonical:**
  - TSV_c(x) = (1/T)Σ_t[(c − r_t′x)⁺]² (divisor T, all periods).
  - Below-mean semivariance S_E: target = the portfolio mean (MTXY 3.1a).
  - DD_c = √TSV_c; SoR_c = (μ′x − c)/DD_c.
  - Normal: TSV = (σ² + d²)N(−d/σ) − σd φ(d/σ), d = μ − c (K&S A10); TSV at c = μ equals σ²/2.
- **Not adopted:** Estrada's exogenous Σ_B,ij = (1/T)Σ min(R_it − B, 0)·min(R_jt − B, 0), exact only under concordant shortfalls.
- *[2026-12-22, S4.19 — S419-D3]* Not adopted **for PC-B5** (S412-D5, unchanged): as a semivariance approximation it is inexact.
  - The same matrix with B = the cash rate is registered at EQ-EPO-6 for a different role: the optimisation risk matrix of the SEMI risk-basis configurations of PC-B6/B7, explicitly not a semivariance approximation (EQ-EPO-6 (h)).
- **Properties (verified, `s412_downside_b5.py`):** fn. 3 = A7; A9 = A10; convex in x; SVDM-1; KS-1.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: S&vdM 1991 (scan; md5 b1756aecbd53), fn. 3, p. 31 (rendered): DR = ∫_{−∞}^{M} (M − r)² f(r) dr.
    MTXY 1993 (md5 edc9c17c056a; printed = PDF + 306): (3.1a), p. 311. K&S, *Advances* ch. 27 appendix (PDF
    pp. 582–588: (A4), (A5), (A9) located; (A6)–(A8), (A10) are images, not re-rendered). Cesarone et al. 2026
    (md5 1807243dfd4b): eqs. (1)–(2). Estrada 2008 (md5 5e1e193381c9). Sortino & Price 1994 not in hand.
    Published-version differences: n/a.
  - Source notation → canonical: c → c (MAR; the cash rate per period under S412-D5); d = μ − c → δ_KS; N(·) → Φ(·).
  - Dimensions: scalars · Units: TSV per period²; DD per period. SoR is dimensionless when the numerator and DD are
    defined consistently, in the same return units over the same period. Its numerical value depends on the declared
    observation horizon, which is stated · Basis: B5 total with MAR = the cash rate, equivalent to excess with
    MAR = 0 (F-1).
  - Assumptions: divisor T, all periods · Constraints: n/a (measure) · Parameter authority: S412-D5 · Limiting
    cases: normal closed form; c = μ gives σ²/2 · Numerical tests: explicit.
  - Estrada line (owner Q-13). "Exact only under concordant shortfalls" states a sufficient condition as if it were
    necessary. For a fixed long-only x, the period-t contribution of the matrix form, A_t², equals that of the exact target
    semivariance, min(A_t + B_t, 0)², whenever A_t = 0 or B_t = 0 for the held assets (EQ-EPO-6 (h)); the sample
    averages are equal when this holds in every included period. Concordance among the held assets suffices, and
    universal concordance is not necessary. Where held assets have mixed signs in some period, it remains inexact (S4.12a: up to
    74%). Not adopted for PC-B5 (S412-D5), unchanged. The S419-D3 annotation above is unchanged.
  - Evidence: `s412_downside_b5.py` l. 17–18 (A9 = A10; c = μ), l. 20 (KS-1), l. 25–31 (SVDM-1), l. 58 (convexity),
    l. 63, 66, 69 (Estrada inexact in general; equality under universal concordance; heuristic optimum not exact).
    S4.12 §5 PASS. Status unchanged.
  - Research disposition: Kahn & Stefek's persistence result → S7 hypothesis, unchanged.

## EQ-DS-2 Mean–downside objectives (PC-B5)

- **Source:** MTXY 1993 eqs. (3.2)–(3.8), pp. 311–313 (exact QP); Cesarone et al. 2026 eqs. (14)–(16), Prop. 5; S&vdM 1991 (risk-aversion test form). Homogenisation of the ratio is a derivation (as EQ-MVO-3b).
- **Canonical:**
  - (a) max SoR_c: min (1/T)Σ[((c − r_t)′y)⁺]² s.t. (μ − c1)′y = 1, y ≥ 0; x = y/1′y.
  - (b) min TSV_c s.t. μ′x ≥ η, x ∈ X; QP form min ΣZ_t² s.t. Bx + Z ≥ 0, Z ≥ 0, with B = (R − c)/√T.
  - (c′) min λTSV_c − μ′x.
- **Properties (verified):**
  - (b) QP = direct convex at three targets.
  - (a) = the global maximum and lies on the (b) frontier.
  - Normal: (a) with c = the cash rate = tangency; (b) = MV frontier.
  - With c = the cash rate, SoR is invariant to scaling with cash (EQ-SPLIT-1).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: MTXY (3.2)–(3.8), pp. 311–313; Cesarone et al. 2026 eqs. (14)–(16), Prop. 5; S&vdM 1991 (as
    EQ-DS-1). Published-version differences: n/a. Homogenisation of the ratio is a derivation (as EQ-MVO-3b).
  - Source notation → canonical: λ → λ_DS; y homogenised; r_tgt the target mean; B, Z local.
  - Dimensions: T × N (B) · Units: per period · Basis: as EQ-DS-1.
  - Assumptions, constraints: explicit · Parameter authority: S412-D5 ((a) max Sortino; (b) and (c′) registered
    variants) · Limiting cases: normal (a) with c = the cash rate gives tangency; (b) the MV frontier · Numerical
    tests: link added below.
  - Evidence: `s412_downside_b5.py` l. 56 (QP (3.7)–(3.8) = direct convex), l. 82–83 (homogenised = global maximum;
    on the frontier), l. 88 (invariance to scaling with cash at MAR = the cash rate; EQ-SPLIT-1), l. 93–105 (normal
    reductions). S4.12 §5 PASS. Status unchanged.
  - Research disposition: Cesarone et al.'s DJIA comparison is evaluation evidence for S7 only, unchanged.

## EQ-SCN-1 Scenario location and scale harmonisation (all scenario methods; rule S412-D6, owner decision 2026-10-18)

- **Source:** Grinold, *Advances* ch. 32, eq. (10) and §IV, PDF p. 671.
- **Canonical:**
  - r_{n,s} = r_F + μ_nΔt + σ_n z_{n,s}√Δt, with Σ_s π_s z_{n,s} = 0 and Σ_s π_s z²_{n,s} = 1.
  - z is the standardised history (dependence and higher moments); σ from S10; μ = 0 for μ-free uses (demeaned), S9's μ for μ-consuming uses. Raw historical location is never used (S412-D6).
  - Recency weights π_{S−j} = φ^j π_S, 0 < φ < 1.
- **Properties (verified, `s412_cvar_ru.py`):** the recentred set has exactly the target means and SDs and the historical correlations.
- *[2026-10-28, owner decision F-1, clarifying S412-D6]* **For μ-free uses the scenario is r_{n,s} = σ_n z_{n,s}√Δt:** "Demeaned" means each asset's excess return minus its own mean (deviations from the mean), so the scenarios are centred on zero; the cash rate is not added back. Methods that consume μ use μ_nΔt + σ_n z_{n,s}√Δt, plus r_F only when they declare a total basis (default for D2; B5 either basis). The total-return form above is Grinold's because his objective is expected utility of total return (PDF pp. 669–671); it is kept for objectives that concern wealth. The verification scripts (`s412_cvar_ru.py`, `s412_drawdown_tail.py`) already use this convention.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: Grinold, *Advances* ch. 32 (md5 096bdb504af3): eq. (10), PDF p. 671; §IV, PDF p. 670. The
    total-return form is Grinold's (expected utility of total return, PDF pp. 669–671).
  - Source notation → canonical: n → i; s → m (scenario index); z → z^SCN (standardised history, distinct from the
    score z); φ → φ_rec; r_F → r_f.
  - Dimensions: q_S × N · Units: per scenario period Δt · Basis: F-1 (μ-free r = σz√Δt; μ-consuming add μΔt; r_f
    only for a declared total basis).
  - Assumptions: Σ_m π_m z = 0, Σ_m π_m z² = 1 · Constraints: n/a · Parameter authority: S412-D6, F-1 (rule; σ from
    S10; μ from S9; φ_rec → S10) · Limiting cases: n/a · Numerical tests: link added below.
  - S419-D2: not applicable to scenario sets (σ unchanged by R_{θ_R}; the dependence comes from z).
  - Evidence: `s412_cvar_ru.py` l. 102–103 (exact target means and SDs; historical correlations kept). S4.12 §5
    PASS. Status: equation EXTRACTED · VERIFIED; rule SPECIFIED (S412-D6, F-1), unchanged.
  - Research disposition: scenario generation → S10, unchanged.

## S4.12b entry — Total Portfolio Approach (`S4_NON_TRADITIONAL.md` §9; decision S412-D4 open)

*[2026-12-22, S4.19]* The heading's "decision S412-D4 open" predates the decision. S412-D4 was decided on 2026-10-19,
option (a): TPA-R (V1) as the family-D candidate, plus the funding report on every candidate card
(`S4_NON_TRADITIONAL.md` §9.6; CHANGELOG 2026-10-19). Formal admission is at G4 under ADR-0025, as for every roster
method.
**Family header (S4.19, 2026-12-22).**
- **Notation:** a → a_act; w_ref → b (`POL.benchmark`, under AC-1 … AC-7); T&B λ → λ_TB, b_i → b_i^TB; funding
  betas β_i local; α_i = μ_i − β_i′μ_R (active expected return against the funding portfolio).
- **Return basis (D5):** excess over r_f (ABD; T&B); numéraire → S5, RQ-07.
- **Risk objects:** Σ authoritative (D3.1, OD), for betas, TE and total risk; residual covariance Σ_ε.
- **Parameter authority:** S412-D4 (a): reference = `POL.benchmark`; TE budget from the Policy Statement; σ* per
  C-09.
- **Source versions:** published (ABD 2014; T&B 1973; AQR 2026).
- **Ladder (unchanged):** PC-D4 SOURCE REVIEWED · MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level and V1);
  specification decided (S412-D4 (a)).

## EQ-NT-4 Funding decomposition, appraisal-ratio sizing and the reference-relative TPA (PC-D4)

- **Source:**
  - Ang, Brandt & Denison 2014, eq. (4), p. 74; App. C eq. (A.3), pp. 121–122 (sum-to-one funding regression); §III.C.1 (Reference Portfolio, active-risk appetite).
  - Treynor & Black 1973, eqs. (10)–(20), (25)–(32), pp. 71–80.
  - AQR 2026, fns. 11–12, p. 6.
  - The combination (TPA-R) is our V1 specification.
- **Canonical:**
  - Funding betas: β_i = argmin Var(r_i − β′r_R) s.t. 1′β = 1. With two reference assets, β_iE = Cov(r_i − r_F, r_E − r_F)/Var(r_E − r_F).
  - α_i = μ_i − β_i′μ_R.
  - w = w_ref + Ma, with M = I − (funding columns on the reference rows).
  - TPA-R: max α′a s.t. (Ma)′Σ(Ma) ≤ TE², w′Σw ≤ σ*², w ≥ 0, a ≥ 0 on non-reference assets, bounds.
  - Unconstrained: a = TE·Σ_ε⁻¹α/√(α′Σ_ε⁻¹α), Σ_ε = (M′ΣM) on the non-reference block.
  - T&B: h_i = λμ_i/σ_i², h_M = λμ_M/σ_M² − Σh_ib_i; (SR)² = μ_M²/σ_M² + Σμ_i²/σ_i² (squared ratios, TB-1). Forecast: μ = ρ(s_z/s_e)(e + g), residual variance (1 − ρ²)s_z², E[μ²/σ²] = ρ²/(1 − ρ²).
  - AQR: SR²_max = SR²_current + AR²; allocation α/σ_ε²; existing weights − β·allocation.
- **Properties (verified, `s412b_tpa.py`):**
  - T&B = Markowitz; eqs. (19), (20), (25), (28)–(32); p. 78 halving.
  - AQR fns. 11–12; ABD (4), (A.3).
  - TPA-1 (non-additive total risk); TPA-2 (funding set changes alpha).
  - TPA-3 (= Roll + exposure neutrality); TPA-4 (= tangency only unconstrained, cash-funded, factor-efficient reference).
  - Distinct from B1, B1 + TE, Roll and Anchored EPO at TE 3% (max |Δw| 0.21–0.44).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check:
    - ABD 2014 (md5 da26aa3090d0; printed = PDF − 2): eq. (4), p. 74; App. C (A.3), pp. 121–122;
    - T&B 1973 (md5 4a0b5496a175; JSTOR cover page; printed = PDF + 64): eq. (10), p. 71; eqs. (20) and (25),
      pp. 76–77; eqs. (31)–(32), p. 81. The entry's "pp. 71–80" is read as pp. 71–81;
    - AQR 2026 (md5 16bf8f961f21): fns. 11–12, p. 6.
    Published. TPA-R is FinSol's V1 specification (S412-D4 (a)).
  - Source notation → canonical: a → a_act; w_ref → b; λ → λ_TB; b_i → b_i^TB; β_i (funding betas), M, Σ_ε local.
  - Dimensions: N × 1 · Units: per period of Σ · Basis: excess over r_f.
  - Assumptions: as printed (ABD sum-to-one funding; T&B single-index residuals) · Constraints: TE, total risk
    (TPA-1), long-only, bounds · Parameter authority: S412-D4 (a) · Limiting cases: TPA-4 (= tangency only
    unconstrained, cash-funded, factor-efficient reference) · Numerical tests: explicit.
  - S419-D2 (by risk dependency): betas, TE and total risk from Σ; Σ = Σ₀ under D3.1 (OD) where Σ is built from raw
    sample covariance.
  - Evidence: `s412b_tpa.py` l. 20–37 (T&B = Markowitz; eqs. (19), (20), (25), (28)–(32); p. 78 halving), l. 46–47
    (AQR fns. 11–12), l. 50–72 (ABD (4), (A.3); TPA-2), l. 87–92 (TPA-R; TPA-1), l. 104–105 (TPA-3), l. 115
    (distinctness), l. 120 (TPA-4), l. 131–133. S4.12 §9.3 PASS. Status unchanged.
  - Research disposition: concentration and alpha sensitivity → S7; the EQ-SPLIT-1 exception class → S4.20.


## S4.14 entries — agentic PC (`S4_AGENTIC_PC.md`; owner decisions S414-D1 … D16, 2026-11-22)

**Family header (S4.19, 2026-12-22).** Applies to EQ-AG-1, EQ-AG-2 and EQ-AG-3. EQ-AG-4 keeps its recorded status and text;
this header does not apply to it.
- **Decisions:** S414-D1 … D16 and S414-OD-1 … OD-17 (2026-11-16 … 2026-12-06), as recorded in `S4_AGENTIC_PC.md` §2.
- **Notation:** canonical per §0. Maps: k → k_SR; s → s_SR; c → w̄; W → 𝒲; L (Σ = LL′) → L_Σ; r_g → x_g; τ (grouping) → τ_grp.
  Kept: F_s, G, μₑ, SR_U, ŜR_hi, τ_P, τ_SR.
- **Return basis (D5):** excess (μₑ, with r_f per S46-D1; S414-D2) · Numéraire → S5, RQ-07 · Horizon: that of μₑ and Σ.
- **Risk object:** Σ is the problem's authoritative risk object, the same μₑ and Σ by ID as every other consumer in the run
  (S414-D2). S419-D2 by risk dependency.
- **Parameter authority:**
  - k_SR is `fixed`, set by the owner or an ADR; value `OPEN` (S414-D3, OD-6); ANG's 0.75 not adopted;
  - τ_P `fixed`, value later (OD-3);
  - grouping rule, metric and τ_grp (OD-7; S416-D2).
- **Source:** ANG v2, 21 Sep 2026 (md5 617df77ace2f), p. 10. The published *FAJ* version (online 30 Nov 2026) is recorded at
  SRCINV §30 (S419-D5). The EQ-AG-1 … 3 passages are unchanged in wording; the V-1 comparison is outstanding (SRCINV l. 35).
- **Status (unchanged):** SPECIFIED (S4.14). Tests of record: none run (S4.23).

## EQ-AG-1 Centroid of the eligible proposals (PC-E2)

- **Source:** ANG v2 p. 10 (the centroid of the other PC weights; ANG-16); FinSol specification D5–D6.
- **Canonical:** c = (1/G) Σ_g r_g, the equal-weight mean of the representatives of the G groups of eligible round-0 proposals (D5). Each proposal enters as its risky mix with 1′w = 1, PC-A5 with its base mix b (D6). Research candidates and PC-E2 itself are excluded; failures are excluded with I-2 records, never imputed.
- **Status:** SPECIFIED (S4.14). Grouping rule and metric: S414-OD-7, after S4.16. *[2026-12-07, S416-D2]* The reporting metrics are declared at S4.16. The grouping rule, metric and τ are S414-OD-7's: specified before S4.23, calibrated at S7.
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: ANG v2 (md5 617df77ace2f), printed p. 10: "the mean of all other PC weights". FinSol's specification
    (S414-D5: equal weight over group representatives; D6: risky mixes with 1′w = 1, PC-A5 with its base mix b) differs
    from ANG by design (ANG-16).
  - Source notation → canonical: c → w̄; r_g → x_g; G as recorded.
  - Dimensions: N × 1 · Units: weights (risky mix) · Basis: n/a.
  - Constraints: exclusions as recorded (research candidates, PC-E2 itself, failures with I-2 records) · Parameter
    authority: grouping rule, metric and τ_grp per S414-OD-7 (S416-D2) · Limiting cases: G = 1 gives w̄ = x₁ · Numerical
    tests: none for the rule (the S4.14 script uses declared test values of w̄).
  - Status: SPECIFIED, unchanged.

## EQ-AG-2 Tracking variance to the centroid (PC-E2 objective)

- **Source:** ANG v2 p. 10.
- **Canonical:** f(w) = (w − c)′Σ(w − c), ∇f(w) = 2Σ(w − c), with Σ the problem's authoritative risk object (D2). Maximised over F_s by sequential convex programming from seeded starts (D8); no global-optimality claim.
- **Status:** SPECIFIED (S4.14).
- **S4.19 reconciliation (2026-12-22):**
  - Source re-check: ANG v2 p. 10 ("maximizes tracking variance relative to the ensemble centroid").
  - Source notation → canonical: c → w̄; Σ the authoritative risk object (S414-D2).
  - Dimensions: scalar · Units: variance per period of Σ · Basis: excess (S414-D2).
  - Assumptions: Σ ⪰ 0 · Constraints: w ∈ F_s (EQ-AG-3) · Parameter authority: S414-D8 (SCP from seeded starts; no
    global-optimality claim) · Limiting cases: f(w̄) = 0 · Numerical tests: link below.
  - S419-D2 (by risk dependency): Σ = Σ₀ under D3.1 (OD) where Σ is built from raw sample covariance.
  - Evidence: `s414_adversarial_diversifier.py` l. 204 (f), l. 1353 (∇f = 2Σ(w − w̄)), verdict V-1 (ascent; l. 1779–1786).
    Scratch level (Step C reproduction of Step B); no test of record has run (S4.14 §5).
  - Status: SPECIFIED, unchanged.

## EQ-AG-3 Sharpe floor (PC-E2 constraint)

- **Canonical:** SR(w) = μₑ′w/√(w′Σw) (D2); F_s = {w ∈ W : μₑ′w ≥ s‖L′w‖₂} with Σ = LL′, a convex second-order cone for any positive semidefinite Σ when s ≥ 0. The floor value s follows D4's rule (S414-OD-13): k·SR_U at level 3, k·ŜR_hi at level 2.
- **Parameter authority:** k is `fixed`, set by the owner or an ADR (S414-D3, OD-6); its value is `OPEN`. ANG's 0.75 is not adopted (ADR-0023 §8; X-21).
- **Status:** SPECIFIED (S4.14).
- **S4.19 reconciliation (2026-12-22):**
  - Source: ANG v2 p. 10 ("a Sharpe ratio floor of 75% of the maximum Sharpe portfolio"). The multiple is not adopted
    (ADR-0023 §8; X-21; S414-OD-6). The entry's form and the floor rule are FinSol's (S414-D2, D4, OD-13).
  - Source notation → canonical: k → k_SR; s → s_SR; L → L_Σ.
  - Dimensions: scalar constraint · Units: Sharpe ratio per period of μₑ and Σ · Basis: excess.
  - Assumptions: Σ ⪰ 0 and s_SR ≥ 0 (convex second-order cone) · Parameter authority: k_SR `fixed`, value OPEN (S414-D3,
    OD-6); production runs at level 2 (OD-13) · Limiting cases: k_SR = 0 gives μₑ′w ≥ 0 · Numerical tests: link below.
  - S419-D2 (by risk dependency): as EQ-AG-2; the cone form holds for Σ₀.
  - Evidence: `s414_adversarial_diversifier.py` l. 192–195 (exact acceptance: μₑ′w ≥ 0 and (μₑ′w)² ≥ s_SR² w′Σw), l. 1293
    and 1320 (floor checks within runs), verdict V-3 (l. 1812–1823). Scratch level; no test of record has run.
  - Status: SPECIFIED, unchanged.

## EQ-AG-4 Cross-entropy to a prior under a mean–variance utility floor (Researcher example; research lane)

- **Source:** Bera & Park 2008, eqs. (21)–(22), p. 496; Shannon entropy is the q = 1/N case (eq. (1), p. 485).
- **Source check:** the equation numbers, page and form are as stated in S4.14's revision 7 (`S4_AGENTIC_PC.md` 6.9, D13) and have not been re-read against the source since; unverified (no `VERIFIED-SOURCE` tag) until they are.
  - *[2026-12-02]* Re-read against page images of the owner's PDF on 2026-11-24: eqs. (18)–(22), p. 496, as stated; `VERIFIED-SOURCE` (`S4_AGENTIC_PC.md` §3A 7.1).
- **Canonical:** minimise Σᵢ πᵢ ln(πᵢ/qᵢ) subject to π′m̂ − (λ/2)π′Σ̂π ≥ Ĝ⁻¹(r), π ≥ 0 and 1′π = 1, where Ĝ is the empirical distribution of resampled optimal utilities (eqs. 19–20; B = 500) and q is 1/N or the minimum-variance portfolio.
  - *[2026-12-02]* "B = 500": the paper reports 500 statistically equivalent portfolios and 500 data points for ξ in its illustration (pp. 497–498), and states no B, scheme or T. Eq. (19) uses the resampled moments; eq. (20) the original ones.
- **Conflicts to resolve before any lane run:** μ only from S9; λ calibrated at S11; the resampling scheme (BP-3) and F-3; q maps onto the anchor slot (S4.10).
- **Not EQ-AG-4:** ANG's Shannon entropy with a Sharpe floor, a separate method ID and a research object (ANG-10; S414-D13).
- **Status:** EXTRACTED (S4.14): the equation and its source identity are fixed (S414-D13). Not SPECIFIED: the research specification of the Bera & Park candidate is complete only when the owner selects the resampling scheme (BP-3) in Section 7 (Option A, S414-D12), which is also when the candidate reaches the lane state SPECIFIED (ADR-0024 §1). Not VERIFIED; not implementation-ready; no admission.
  - *[2026-12-02]* BP-3 deferred (S414-OD-16, E-6) to S9 and S10/S11, then the owner. The status stays EXTRACTED. Section 7 is recorded (`S4_AGENTIC_PC.md` §3A).

---

## S4.19 reconciliation record

*[2026-12-22, S4.19; owner decision S419-D4 (option A)]*

*[2026-12-23, S4.19 DONE; the owner's confirmation of the exit criterion, 2026-12-23]* **Formal closure.** S4.19 is complete for its authorised scope.
- **Exit criterion** (`S4_PLAN.md` §G, S4.19 row: "All entries reconciled"): met through complete reconciliation accounting:
  - 68 original entries: 67 carry reconciliation blocks, and EQ-AG-4 is accounted for by its owner-approved preservation under its existing research-lane disposition;
  - one supplementary entry, EQ-EPO-6 (S419-D3); 69 entries and 69 index rows;
  - the 23 PLAN §F placeholders, each cross-referenced individually (S419-D1);
  - 21 PC method-status records and two SEMI configuration records (A.4).
- **EQ-AG-4** received no reconciliation block and no new extraction, reference verification, specification, admission, implementation, certification or enablement. Its preservation was an intentional owner-approved scope treatment; its status and downstream dependencies are unchanged, and the Bera & Park question is not reopened.
- **Output and evidence:** this register is the authoritative S4.19 output. The reconciliation was applied in commit `6d83f18`; no entry, block, status, evidence classification or decision is changed by the closure.
- **Step completion only.** Closure does not accept ADR-0027 (PROPOSED) or complete G4 (OPEN). It admits, implements, enables or certifies no method, adopts no open estimator or numerical value, and approves none of the outstanding exposure, calibration or diagnostic contracts.
- **Next:** S4.20, typed contracts (entry: S4.19), not started. It takes the dependencies D-1 … D-30 of Part C, which stay open as designated.

**What this section is.** S4.19's own record (`S4_PLAN.md` §G, S4.19 row, l. 474). It has four parts:
- **Part A** holds the governing requirements that stay in force.
- **Part B** holds the historical reconciliation evidence.
- **Part C** lists the outstanding dependencies handed forward.
- **Part D** gives the references.

Intermediate review documents, scratch logs and drafting artefacts kept outside the repository are provenance only, and are not part of this record.

**Labels used in the S4.19 texts of this register** (labels, not decision IDs):
- **Review rounds.** "Owner Review 1" (OR1) and "Owner Review 2" (OR2) are the owner's review instructions of 2026-12-22. "The final review" is the owner's instruction of 2026-12-22 that approved packaging.
- **Q-1 … Q-19:** the owner's qualifications in those reviews.
- **C-1 and C-2:** owner confirmations.
- **OR2-1 … OR2-5:** the owner's OR2 approvals.
- **C3-1 … C3-3:** pre-existing S4.20 dependencies (Part C).
- **Line numbers** cited in the S4.19 texts are at `d621545` unless stated.
- **Contingent provisions** are written in plain words, never as bracketed markers: "OD" means owner-decided in ADR-0027 (PROPOSED); "Ctg" means resting only on a PROPOSED provision, reconciled at G4.
- **"S4.19 supplement":** the texts that implement S419-D2 and S419-D3 (EQ-EPO-6 and the related annotations).
- **File abbreviations** in the S4.19 texts:
  - REG: this register;
  - PLAN: `S4_PLAN.md`;
  - SRCINV: `S4_0_SOURCE_INVENTORY.md`;
  - MVOF: `S4_MVO_FAMILY.md`;
  - RISK: `S4_RISK_DEPENDENCIES.md`;
  - NT: `S4_NON_TRADITIONAL.md`;
  - CIO: `S4_CIO_INVENTORY.md`, in line and section citations;
  - CRO: `S4_CRO_CONTRACT.md`, in line citations;
  - ANCH: `S4_ANCHOR_BENCHMARK.md`.
  Two-digit numbers such as 05 and 07 are the `notes/v2` design notes, as elsewhere in the repository.

### A. Governing requirements

#### A.1 Owner decisions

| ID | Decision | Carried in |
|---|---|---|
| S419-D1 | **`S4_PLAN.md` §F placeholders, option A.** The 23 §F IDs without an entry (EQ-CMA-1 … 5, EQ-DIAG-1 … 8, EQ-ENS-1 … 7, EQ-DEL-1 … 3) are each cross-referenced with their governing record, status, destination and dependency.<br>• A cross-reference is not extraction, reference verification, adoption, admission, implementation, certification or enablement; it is never counted as an extracted or verified equation.<br>• The register is complete for S4.19 when all existing entries are reconciled, the authorised supplementary equation is processed, and all 23 IDs are accounted for.<br>• This settles the placeholder-coverage component of G4 criterion 5 only. The S4.17 and S4.18 dispositions (EQ-ENS unextracted; no unadopted ensemble formula registered) are preserved | "S4.19 cross-references" (after the index); `S4_PLAN.md` §F annotation |
| S419-D2 | **Engine-wide initial risk-model regularisation.** R_{0.05} is applied once, at the risk-object construction layer, to raw sample conventional covariance (COV-1) and raw sample semicovariance (COV-25).<br>• θ_R is separate from θ_E.<br>• The raw object stays identifiable as the unregularised control.<br>• There is no double application: already regularised or enhanced estimators receive no automatic second step.<br>• It supersedes the S47-D2(i) clause (raw baseline; 5% sensitivity-only), owner confirmation C-1. S47-D2(ii), with its grid and selection authority, is unchanged.<br>• Under ADR-0027 D3.1 (OD), where the conventional model is the baseline sample covariance, the authoritative conventional object is the 0.05-regularised matrix; there are no competing authoritative conventional models.<br>• The departure from `S4_ANG_BASELINE.md` §13.2 point 3 is recorded, not reopened. Alternative estimators stay at their downstream stage | §0.4; EQ-EPO-1 and EQ-EPO-2 annotations; `S4_MVO_FAMILY.md` S47-D2 annotation; `S4_RISK_DEPENDENCIES.md` §0 item 7, COV-1, COV-11, PC-B6 row, §7 item 4; `S4_ANG_BASELINE.md` §13.2 |
| S419-D3 | **EPO Semicov.** The risk-basis configurations PC-B6 · SEMI (Simple) and PC-B7 · SEMI (Anchored), with the field "risk basis ∈ {COV, SEMI}", default COV.<br>• They are not roster items; the four configurations stay distinct in identity, dependencies, verification, admission and reproducibility.<br>• Entry EQ-EPO-6; object RO-9 (COMOM, a second-order N × N object); estimator candidate COV-25.<br>• The risk target, the calibration and the anchors stay on the conventional Σ (AC-5).<br>• The FinSol adaptations of the thesis configuration (calibration on Σ; conventional inverse-volatility anchor) mean it is not an exact replication; thesis results are evidence about the historical configuration only.<br>• S412-D5 (Estrada not adopted for PC-B5) is unchanged.<br>• X-20: under confirmation C-2 (OR2-1), DEPO is the historical name of UEPO, and EPO_DD (EPO_SemiCov) is distinct; Simple and Anchored EPO Semicov were never excluded. No E item changes and no ADR is needed. UEPO, SEPO, DEPO and the other excluded extensions stay excluded.<br>• Inclusion is library coverage only: no admission, certification, default, calibration authority, long–short permission, leverage or enablement | EQ-EPO-6; `S4_MVO_FAMILY.md` "Semicovariance risk basis"; `S4_RISK_DEPENDENCIES.md` RO-9, COV-25, two method rows; `S4_NON_TRADITIONAL.md` l. 316; EQ-DS-1 annotation; `S4_0_SOURCE_INVENTORY.md` §30; `10_SCOPE_EXCLUSIONS.md` X-20 |
| S419-D4 | **S4.19's own record:** this section (option A). No separate step record | This section |
| S419-D5 | **ANG published version.**<br>• The *Financial Analysts Journal* version is recorded in `S4_0_SOURCE_INVENTORY.md` §30, with a dated note on l. 35. ANG v2 stays the historical source-extraction baseline.<br>• The V-1 published-version comparison is triggered. The EQ-AG-1 … 3 passages inspected at S4.19 are unchanged in wording. The repository-wide comparison has not been performed.<br>• It is scheduled as a separately bounded source review before final G4 acceptance (Part C, D-17); it is not a prerequisite for S4.19 application or closure.<br>• ANG v2 is not replaced automatically; S4.14 is not reopened; the agentic architecture is not redesigned | `S4_0_SOURCE_INVENTORY.md` l. 35, §30; EQ-AG family header |
| S419-D6 | **EQ-DIAG-8, diversification ratio (option C).** Mathematical authority EQ-RS-3. Owner-approved for inclusion as a contextual CRO and candidate-card diagnostic, with deterministic computation under the authoritative conventional covariance object. Precise field binding, applicability and failure semantics to be specified at S4.20. No independent scoring weight, binding threshold, veto, admission criterion or implementation authority is granted.<br>• **Definition:** DR(w) = w′σ/√(w′Σw), σ = √diag(Σ), numerator and denominator from the one authoritative conventional object. It is not computed on an EPO optimisation matrix, S⁻, an independently selected estimator or an LLM-generated number; PC-B6/B7 and both SEMI configurations are evaluated in the common conventional geometry.<br>• **Properties:**<br>– DR ≥ 1 for nonnegative weights and σ(w) > 0, a mathematical bound, not a threshold;<br>– DR(kw) = DR(w) for k > 0;<br>– under S419-D2 the numerator is unchanged at fixed weights while the denominator may change, so a change in DR can reflect the risk estimate rather than the portfolio.<br>• **Interpretation:** covariance-implied diversification benefit only.<br>• **Authority:** the CRO stays neutral, without a vote; DR(w_A) > DR(w_B) does not by itself mean A is preferred. Any quantitative scoring role is an S12 decision.<br>• **Record:** S4.16 did not carry it (historical omission); its inclusion is now decided; the field specification is outstanding (S4.20), and implementation and verification are downstream (S4.23/S4.24).<br>• **Counts:** no new entry, estimator or risk object. PC-C4 is preserved | "S4.19 cross-references", EQ-DIAG-8 row; `S4_CRO_CONTRACT.md` §6.9, §16; Part C, D-19 |

#### A.2 Confirmations and qualifications (Owner Reviews 1 and 2)

| Label | Substance | Carried in |
|---|---|---|
| C-1 | S419-D2 supersedes the S47-D2(i) clause, with the 2026-10-08 rationale and evidence preserved | EQ-EPO-2 annotation; `S4_MVO_FAMILY.md` S47-D2 annotation; `S4_RISK_DEPENDENCIES.md` PC-B6 row |
| C-2 | X-20 reading (S419-D3 row above). Under OR2-1 the cross-reference rests on this reading alone; the conditional reopening clause is not invoked | `10_SCOPE_EXCLUSIONS.md` X-20 |
| Q-1 | Grinold breadth (independent bets) is distinct from the model-implied N_eff = N/(1 + Nσ_F²); a conditional approximation is not an identity. C-5 and R-11 are not adopted; Naidu's findings stay a research proposition (S7, S9d) | EQ-MAP-3 block; S4.9 family header |
| Q-2 | The EQ-SIG-2 cancellation is exact under homogeneous normalisation; a binding cap on an unnormalised vector breaks it | EQ-SIG-2 block |
| Q-3 | MAP-1: consistent horizons for SR₀, σ and the forecast. MAP-2: the normalised signal is distinct from a return-calibrated forecast. As clarified by Q-15, the normalised base score c_t(R_i − R̄) is dimensionless, with c_t independent of ν, while the output c_t(R_i − R̄)·σ_i^ν keeps its volatility scaling (σ^ν units for ν = 1, 2). R-1 and R-2 binding; no new mapping | EQ-MAP-1, EQ-MAP-2 blocks |
| Q-4 | Working-version sources under D-3 stay distinguishable, with differences recorded as unchecked; acquisition is not a prerequisite; G4 criterion 5 stays with the gate (extended by OR2-3) | Blocks; B.3 |
| Q-5 | Status from evidence (A.5), never from the existence of a script. Registration-only, research-lane, contingent and non-adoption classifications are preserved. Ordinary work grants NOTATION RECONCILED at most | §0.7; A.4; A.5 |
| Q-6 | EQ-SPLIT-1: the middle frontier segment restored within the verified S4.6 result, without generalising it; "rescaled to σ*" corrected; no projection or repair | EQ-SPLIT-1 annotation |
| Q-7 | Source inspection is proportionate to the entry type; the ANG issues cross-check is completed; existing verification is reused | Blocks |
| Q-8 | Simple EPO (COV, SEMI): the path is a ray in γ. Anchored EPO (COV, SEMI): the path is affine, γ is fixed by the calibration and not varied again, and at θ_E = 1, with a valid positive-definite diagonal risk input and a feasible anchor, the output is a for every γ > 0. Where the anchor is infeasible, the constrained anchor-deviation minimiser governs; its independence from γ > 0 does not make the anchor feasible. The exposure treatment is S4.20's; the fixed-γ hybrid is not authorised | §0.4 γ row; EQ-EPO-3, EQ-EPO-6; Part C |
| Q-9 | The σ*-equation may have zero, one or several admissible solutions: "where an admissible crossing exists"; no nearest-target rule, tie-break, repair or fallback | EQ-SPLIT-1 annotation; EQ-EPO-6; Part C |
| Q-10 | Required calibration (θ_E < 1, v′Σv = 0) is distinct from irrelevant calibration (θ_E = 1); the short-circuit and typed-failure ordering are S4.20's | EQ-EPO-6 (f); Part C |
| Q-11 | Additive covariance aggregation: identical period covariance and zero cross-period covariance suffice. For lower partial moments, exceptions only under stated assumptions; compounding is excluded; no conversion method | §0.6 R-B5 |
| Q-12 | rank(S⁻) = rank(R⁻) ≤ min(T, N); singular for T < N; S⁻ ≻ 0 ⇔ R⁻ has full column rank (PD at T = N under full column rank). The T ≤ N rule belongs to the centred sample covariance | EQ-EPO-6 (b); RO-9; COV-25; `verification/s419_epo_semicov.py` |
| Q-13 | For a fixed long-only x, with A_t = Σᵢ xᵢ min(r^e_{t,i}, 0) and B_t = Σᵢ xᵢ max(r^e_{t,i}, 0), the observation-level contributions agree, A_t² = min(A_t + B_t, 0)², whenever A_t = 0 or B_t = 0. The sample-average quadratic form x′S⁻x equals the exact sample portfolio semivariance SV_p(x) when that condition holds for every included observation. Concordance among the held assets in an observation is sufficient for that observation; concordance across the universe is not necessary. The long–short sentence is corrected | EQ-EPO-6 (h), (i); EQ-DS-1 block; `S4_NON_TRADITIONAL.md` l. 316; COV-25; `verification/README.md` |
| Q-14 | For Σ₀ = R_{θ_R}(Σ̂) = DC₀D with every σ_i > 0 and θ_R ∈ (0, 1], κ₂(Σ₀) ≤ (σ_max/σ_min)²·((1 − θ_R)N + θ_R)/θ_R; the bound does not apply at θ_R = 0. A well-conditioned correlation matrix does not by itself give a well-conditioned covariance matrix | EQ-MVO-E1 block |
| Q-15 | EQ-MAP-2: c_t normalises the base score and is independent of ν; ν = 1, 2 signals carry σ^ν units | EQ-MAP-2 block |
| Q-16 | Horizon aggregation: symmetry of both the one-period and the h-period distributions (diagonal case); no operational conversion | §0.6 R-B5; EQ-EPO-6 (g) |
| Q-17 | μ-route invariance holds only if the mapping produces, or is invariant to, the positive common rescaling; not extended to non-linear mappings | EQ-SIG-2 block; Part C, D-8 |
| Q-18 | IR annualisation assumptions are kept apart from counting independent bets | EQ-MAP-3 block; S4.9 family header |
| Q-19 | Full governing file names; fingerprint claims distinguish recorded-and-matching from unavailable or limited cases | B.3 |
| OR2-2 | EQ-SPLIT-1: the fully invested middle segment between the two tangencies; final-ensemble wording aligned with S4.18, the cap L (strictly restrictive vs equality case) and the final R3 checks | EQ-SPLIT-1 annotation |
| OR2-3 | D-3 extended to EQ-SIG-1R, EQ-SIG-2 (HOP part) and EQ-RS-2. The concordance is derived from the complete register | B.3 |
| OR2-4 | Index status words follow the recorded evidence. Component limitations are kept visible; MAP-1 … 5 keep their registration; EQ-TC-1 stays diagnostic; the signal ladder is unchanged | Index; §0.7 |

#### A.3 Reconciliation conventions and field inheritance

- **Family headers.** Each step's entries have a dated family header: notation and source maps; units and period; return basis (D5); risk objects; shared assumptions and constraints; parameter authority; source versions. It applies to every entry below it unless the entry states otherwise.
- **The ten fields** (this register's l. 6) are each filled one of three ways: **explicit**; **"inherits: family header"**; **"n/a: reason"**. None is left blank.
- **Reconciliation blocks** are appended, dated and plain text, with no bracketed markers. Existing entry text is never edited: reconciliation is append-only.
- **Source-version wording** for a working version accepted under D-3 (`S4_0_SOURCE_INVENTORY.md` l. 189): "Reconciled against <working version> (accepted under D-3). <Published version> governs. Published-version differences: unchecked." Published-version verification is never implied, and acquisition is not a prerequisite.
- **Risk-object provenance.** Four roles are always named, even when one object fills several:
  - raw estimate (Σ̂; S⁻);
  - approved base object (Σ₀; S⁻₀);
  - method-specific optimisation matrix (Σ_{θE}; S⁻_{θE});
  - authoritative evaluation and calibration object (Σ).

  Provenance records the object ID, problem, estimator candidate, transformation chain with authorities (e.g. "COV-1 → R_{0.05} (S419-D2)"), method-internal transformations (ADR-0027 D3.9, OD) and the raw reference.

  Three rules:
  - no double application;
  - an anchor or signal term uses θ_E, never θ_eff;
  - conventional volatility √(p′Σp), the regularised downside measure √(x′S⁻_{θE}x) and the realised portfolio downside deviation are kept apart.
- **Contingent provisions:** as stated in the labels above. S4.2b and S4.15b stay visible; ADR-0027 stays PROPOSED; G4 stays OPEN.

#### A.4 Method-level status after S4.19 (authoritative record)

- **Granted:** NOTATION RECONCILED (S4.19). Each method was at MATHEMATICS EXTRACTED in its step record, and every entry it uses is reconciled (E7) by the S4.19 texts of this register.
- **Not granted:** no other rung. No contract, implementation-level computation verification, fixtures, admission, evaluation, implementation verification, certification or enablement.
- **Step records:** the ladder tables there are unchanged and carry dated pointers to this table.

| Method | Recorded before S4.19 | Entries used (all reconciled) | After S4.19 |
|---|---|---|---|
| PC-A1 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) (`S4_HEURISTICS.md` l. 354) | EQ-H-1, H-1a, H-1b; shared | NOTATION RECONCILED |
| PC-A2 | As PC-A1; data contract open, S45-D3 (`S4_HEURISTICS.md` l. 355) | EQ-H-2, H-2a; shared | NOTATION RECONCILED |
| PC-A3 | As PC-A1 (`S4_HEURISTICS.md` l. 356) | EQ-H-3; shared | NOTATION RECONCILED |
| PC-A4 | As PC-A1 (`S4_HEURISTICS.md` l. 357) | EQ-H-3, H-3a; shared | NOTATION RECONCILED |
| PC-A5 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED for V0 and V1 (`S4_HEURISTICS.md` l. 358) | EQ-H-4, H-4a; shared (A5's own exposure is the EQ-SPLIT-1 exception) | NOTATION RECONCILED |
| PC-B1 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) (`S4_MVO_FAMILY.md` l. 431) | EQ-MVO-1, 2, 2a, 3, 3a, 3b; shared | NOTATION RECONCILED |
| PC-B2 | As PC-B1 (`S4_MVO_FAMILY.md` l. 432) | EQ-BL-1 … 3, MVO-1, 2, 2a; ANC-1 (equilibrium source); shared | NOTATION RECONCILED |
| PC-B3 | As PC-B1 (`S4_MVO_FAMILY.md` l. 433) | EQ-ROB-1, ROB-2, MVO-1, 2, 2a; shared | NOTATION RECONCILED |
| PC-B4 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (specification check) (`S4_MVO_FAMILY.md` l. 434) | EQ-REF-1, MVO-1, 2, 2a; shared | NOTATION RECONCILED |
| PC-B5 | SOURCE REVIEWED · MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) (`S4_NON_TRADITIONAL.md` l. 403) | EQ-DS-1, DS-2, SCN-1, MVO-1, 2, 2a; shared | NOTATION RECONCILED |
| PC-B6 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) (`S4_MVO_FAMILY.md` l. 435) | EQ-MVO-1, 2, 2a, 5, EPO-1, 2, 4, 5; shared | NOTATION RECONCILED |
| PC-B7 | As PC-B6 (`S4_MVO_FAMILY.md` l. 436) | EQ-MVO-1, 2, 2a, 5, EPO-1, 3, 4, 5, ANC-1, FEAS-1; shared | NOTATION RECONCILED |
| PC-C1 | SOURCE REVIEWED · MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) (`S4_RISK_STRUCTURED.md` l. 184) | EQ-MVO-1, 4, 4a, RS-5; shared | NOTATION RECONCILED |
| PC-C2 | As PC-C1 | EQ-RS-1; shared | NOTATION RECONCILED |
| PC-C3 | As PC-C1 | EQ-RS-2; shared | NOTATION RECONCILED |
| PC-C4 | As PC-C1 | EQ-RS-3; shared | NOTATION RECONCILED |
| PC-C5 | As PC-C1 | EQ-RS-4; shared | NOTATION RECONCILED |
| PC-D1 | SOURCE REVIEWED · MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) (`S4_NON_TRADITIONAL.md` l. 402) | EQ-NT-1, SCN-1; shared | NOTATION RECONCILED |
| PC-D2 | As PC-D1 | EQ-NT-2, SCN-1; shared | NOTATION RECONCILED |
| PC-D3 | As PC-D1 | EQ-NT-3, SCN-1; shared | NOTATION RECONCILED |
| PC-D4 | SOURCE REVIEWED · MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level and V1) (`S4_NON_TRADITIONAL.md` l. 538) | EQ-NT-4, ANC-1 (reference), TEV-1, TEV-2, FEAS-1; shared | NOTATION RECONCILED |
| PC-B6 · SEMI (risk-basis configuration; not a roster item) | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level), recorded at S4.19 in `S4_MVO_FAMILY.md` "Semicovariance risk basis" (reference verification `verification/s419_epo_semicov.py`) | EQ-EPO-6, EPO-1, 2, 4, 5, MVO-1, 2, 2a, 5; shared | NOTATION RECONCILED |
| PC-B7 · SEMI (risk-basis configuration; not a roster item) | As PC-B6 · SEMI | EQ-EPO-6, EPO-1, 3, 4, 5, MVO-1, 2, 2a, 5, ANC-1, FEAS-1; shared | NOTATION RECONCILED |

"Shared" means EQ-H-T and EQ-SPLIT-1. Benchmark-relative and anchored candidates also use EQ-FEAS-1, EQ-TEV-1/2 and EQ-ANC-1 where they apply (S410-D6).

**Not assigned:**

| Object | Reason |
|---|---|
| PC-E2 (Adversarial Diversifier) | No MATHEMATICS EXTRACTED recorded. Its entries are SPECIFIED, and `S4_PLAN.md` §C.1 places AdvDiv on the agent-role ladder |
| PC-E1 (Researcher) | A role, on the agent-role ladder. EQ-AG-4 is a research-lane object |
| SIG-1, SIG-2 and their variants | The signal ladder has no NOTATION RECONCILED rung |
| CMA, DIAG, ENS and DEL objects | Other ladders; cross-references only. The S419-D6 inclusion of EQ-DIAG-8 is not extraction, verification, certification or enablement |
| Diagnostics (EQ-H-1a/1b, H-4a, MVO-E1, E2, SIG-5, TC-1, GRS-1) | Not methods; their entries are reconciled |
| EQ-MAP-1 … 5 | Registered, not accepted; registration is never upgraded |

#### A.5 Evidence and status conventions

| Level | Evidence |
|---|---|
| E1 | A reference script exists in `verification/` |
| E2 | The entry cites the script |
| E3 | The script's assertions verify **this construction as written**, checked by reading the assertion, not the file name |
| E4 | Source extraction is complete: equation and page inspected in the stated version |
| E5 | A FinSol derivation has been independently inspected |
| E6 | Reference verification is recorded (step record or README, with PASS) |
| E7 | S4.19 notation reconciliation is complete for the entry |
| E8 | A formal method status was granted (owner-accepted step record) |

| Assign | Requires | Never on |
|---|---|---|
| EXTRACTED | E4 (or E5 for derivations) | E1 or E2 alone |
| EXTRACTED · VERIFIED | E4 or E5, **plus** E3 and E6 | A related script (E1) or a citation (E2) alone |
| SPECIFIED | An owner decision ID, plus inspected consistency | — |
| Method NOTATION RECONCILED | All the method's entries at E7, and the method already at MATHEMATICS EXTRACTED | — |

**Where evidence is short:**
- With E1 or E2 but no E3, record "script present; construction-level coverage not established", and assign EXTRACTED at most.
- For a working-version extraction, E4 is against the working version, and the published-version comparison is recorded as unchecked.
- Registration-only, research-lane, contingent and non-adoption classifications are never upgraded.

### B. Reconciliation evidence (historical, 2026-12-22)

#### B.1 Completeness

| Item | Count | State |
|---|---|---|
| Original entries | 68 | 67 reconciliation blocks; EQ-AG-4 preserved at its recorded status, with no block |
| Supplementary entry | 1 | EQ-EPO-6 (S419-D3), with reference verification |
| Register entries and index rows | 69 | 33 earlier rows unchanged; 1 inserted (EQ-EPO-6); 35 appended. Index status classes:<br>• EXTRACTED · VERIFIED: 58;<br>• EXTRACTED: 2;<br>• SPECIFIED: 4;<br>• registered: 5 |
| `S4_PLAN.md` §F IDs without an entry | 23 | One cross-reference row each (S419-D1), never counted as entries |
| Family headers | 10 | S4.5; S4.6; S4.7; S4.8; S4.9; S4.10; S4.11; S4.12a; S4.12b; S4.14 |
| Renumbered IDs | 0 | `S4_PLAN.md` §F's EQ-RS-2 … 5 reuse is recorded in its §F annotation |

#### B.2 Canonical notation concordance

Every source symbol mapped to a canonical symbol, and every source use of a canonical letter displaced to a local symbol. Source text is never rewritten; the maps live in the family headers and blocks.

**Mapped to a canonical symbol:**

| Canonical | Meaning | Source symbols mapped to it (family) |
|---|---|---|
| w | risky mix, 1′w = 1 | DGU x/\|1′x\| (H); Markowitz X_i (S4.6); KO ω̂_it (H); EQ-SPLIT-1 "p" |
| p; p₀; p̃ | final portfolio; cash; drifted | §0.8 w_t, w_{0,t}, w̃_t; DGU x_t; KO ω, ω̃; Tobin x_i; S45-D1 w_t = s_t·b |
| k | exposure multiplier | S45-D1 s_t (→ k_t); `S4_CIO_INVENTORY.md` e |
| x | generic decision variable | G&I φ; PBL x; S4.14 r_g (→ x_g) |
| a; b | anchor; benchmark | S4.12b w_ref → b; S45-D1 base mix b → w_base (A5 only) |
| w̄ | centroid of eligible proposals | S4.14 c |
| r; r_f | excess return; cash rate | Sharpe P; Tobin r_i (excess of cash, → μ_i); Roll R, Jorion E (→ μ) |
| μ; μₑ | expected (excess) return; authoritative input | Roll R, Jorion E; S4.14 μₑ |
| Σ; Σ₀; Σ_{θE}; V; C | risk object; base; EPO matrix; diagonal; correlation | PBL Σ̃ (→ Σ₀, or Σ in the engine), Σ_w, V, Ω (→ C); Roll V (→ Σ); KO D (→ V) |
| θ_R; θ_E | initial shrinkage; EPO intensity | PBL θ; PBL w |
| γ | risk-aversion scalar (roles i, ii) | BL δ (source symbol kept); Sharpe λ in μ = λΣw_m |
| λ | Lagrange multipliers | DGNU λ |
| ℓ; ℓ_skip | lookback; skip | JT J, MOP k, G&K j, E&L 12, KO L; this register's skip s |
| ν; k_ω; k_SR | MAP volatility exponent; Grinold fn. 9 ratio; Sharpe-floor fraction | MAP-1/2 k; MAP-3 k; AG-3 k |
| c_t; c_z | XSMOM normaliser; score clip | PBL c_t; G&K cap ±2; MAP-1 c |
| σ*; σ*_{A5}; σ*_MOP | engine target; A5's target; MOP's 40% | EQ-H-4 σ*; MOP 40% (σ*_HOP for HOP's 10%) |
| BR; N_eff; N | breadth; model-implied breadth; assets | Grinold BR; RS n → N |
| T | observations | DGU M; G&I p |
| S⁻ and family | lower partial co-moments | Estrada Σ_B (B = r_f); thesis Σ_DD |
| Φ | normal CDF | K&S N(·) |
| i | asset index | MOP/HOP instrument s; SCN n |

**Canonical letters displaced to local symbols (collision maps):**

| Letter (canonical use) | Displaced source uses → local symbol |
|---|---|
| k (exposure) | DGU k → k_DGU; MOP k → ℓ; MAP k → ν, k_ω; AG k → k_SR; SCN scenario index s → m |
| s (signal) | AG floor s → s_SR; MinCorr s → s_ρ; skip s → ℓ_skip; scenario s → m |
| c (normalisers c_t, c_z, c_ERC) | MM c → c_MM; ERC log-barrier c → c_ERC; AG centroid c → w̄; S4.6 Jorion constants c, b, a, d → A, B, C, D (local, scalar) |
| w (risky mix) | PBL w → θ_E; CUZ w_k → R^u_k |
| W (CIO proposal matrix) | S4.14 W → 𝒲; BL W → w_mkt |
| L (leverage cap) | KO window L → ℓ; CUZ L_k → LW_k; S4.14 Σ = LL′ → L_Σ |
| γ (risk aversion) | Roll γ₁, γ₀, γ_B → g₁, g₀, g_B; DM γ̂₀, γ̂_int → g₀, g_int; G&I γ_i → γ^GI_i; G&K information turnover γ → γ_info; CUZ γ → γ_DD |
| λ (multipliers) | Jorion λ → λ_J; BL λ → λ_UH; DM λ → λ_DM; MAP-5 λ → λ_z; G&K λ → λ_GK; EWMA λ → λ_EW; DS-2 λ → λ_DS; T&B λ → λ_TB; PBL Λ = λV kept |
| α (active residual return) | MM α → α_MM; HRP α → α_HRP; R&U α → α_RU; CUZ α → α_CDD; ABD α_i (local, funding-relative) |
| β (market beta) | ERC β_i → β_i^P; R&U β → β_c; ABD funding betas β_i (local) |
| τ (BL/PBL scale) | S4.14 grouping τ → τ_grp (τ_P, τ_SR kept) |
| κ(M) (condition number) | homogenisation κ → κ_h; G&I κ → κ_GI; Kalman κ → κ_K |
| a, b, d (anchor, benchmark, downside deviation) | Roll/Jorion a, b, c, d → a_R, b_R, c_R, d_R; TPA a → a_act; MRT/Varadi a_i → ā_i; T&B b_i → b_i^TB; K&S d → δ_KS |
| N, T | GRS N → N_GRS; TEV T → T_TE |
| η (KO exponent) | R&U target R → r_tgt (also DS-2's target mean) |
| Π (BL equilibrium) | CUZ w_k → R^u_k |
| C (correlation) | BCP C_i → CC_i |
| D⁻ (reserved) | CUZ D_k → DD_k; PBL eigen-decomposition D, P local |
| q, ρ, φ, z, r, p | R&U q → q_S; G&I ρ_i → ρ^GI_i; recency φ → φ_rec; SCN z → z^SCN; Varadi r, p → r_rank, p_rank; MinCorr t_i → t_i^MC |
| Ω (BL view uncertainty) | kept for BL; PBL Ω → C (so the earlier collision is removed) |

No symbol carries two canonical meanings after the maps.

#### B.3 Source-version concordance

Derived from the complete register (OR2-3).

**Classes:**

| Class | Meaning |
|---|---|
| P | Published version (or the cited book or report) inspected; no D-3 qualifier |
| D3 | Working version inspected, accepted under D-3 (`S4_0_SOURCE_INVENTORY.md` l. 189); the published version governs; published-version differences unchecked |
| WP | Working paper or authors' release; `S4_0_SOURCE_INVENTORY.md` records no governing published version |
| DER | FinSol derivation (VERIFIED-DERIVATION) |
| SPEC | FinSol specification by owner decision |
| REC | FinSol record cited in place of a source (no source fingerprint) |
| NIH | A cited source is not in hand (recorded limitation) |
| NRI | A source in `S4_0_SOURCE_INVENTORY.md` not re-inspected at S4.19 (recorded limitation) |
| BL-ANG | Specification sourced from the ANG v2 baseline; the published *FAJ* version is recorded (S419-D5); the V-1 comparison is triggered |
| AS-REC | As recorded in the entry; not examined by S4.19 |

**Families against entries:**

| Family | Class | Version inspected | Governing | Entries | Entry count |
|---|---|---|---|---|---|
| Kirby & Ostdiek | D3 | 9 May 2010 | *JFQA* 47(2) 2012 | EQ-H-3, EQ-H-3a, EQ-H-T (KO part; DGU part published) | 3 |
| Ehsani & Linnainmaa | D3 (EL-1 provisional) | NBER WP 25551, 2019 | *JF* 2022 | EQ-SIG-1F / 2F | 1 |
| Blitz, Huij & Martens | D3 | accepted manuscript | *JEF* 18(3) 2011 | EQ-SIG-1R | 1 |
| Hurst, Ooi & Pedersen | D3 | SSRN copy | *JPM* | EQ-SIG-2 (HOP part; MOP part published) | 1 |
| Maillard, Roncalli & Teïletche | D3 | May 2009 | *JPM* 36(4) 2010 | EQ-RS-1 | 1 |
| López de Prado | D3 | 23 May 2016 | *JPM* | EQ-RS-2 | 1 |
| Rockafellar & Uryasev | D3 | preprint 5 Sep 1999 | *J. Risk* 2(3) 2000 | EQ-NT-1 | 1 |
| Chekhlov, Uryasev & Zabarankin | D3 | UF report 2003-15 | *IJTAF* 8(1) 2005 | EQ-NT-2 | 1 |
| Boudt, Carl & Peterson | D3 | 24 May 2012 | *J. Risk* 15(3) 2013 | EQ-NT-3 | 1 |
| **D-3 total** | | | | **9 families** | **11 entries** |
| Bruder et al. 2011 | WP | working paper | none recorded | EQ-SIG-2T | 1 |
| Spinu 2013 | WP | SSRN 2297383 | none recorded | EQ-RS-1 (supporting) | 1 |
| Varadi et al. 2012 | WP | authors' release | none recorded | EQ-RS-4 | 1 |
| ANG v2 (arXiv, 21 Sep 2026) | BL-ANG | v2, md5 617df77ace2f | *FAJ* (online 30 Nov 2026), recorded at `S4_0_SOURCE_INVENTORY.md` §30 (S419-D5) | EQ-AG-1 … 3 (and every ANG-cited record) | 3 |
| Bera & Park 2008 | AS-REC | as recorded | as recorded | EQ-AG-4 | 1 |

The ANG *FAJ* version is recorded at `S4_0_SOURCE_INVENTORY.md` §30 (S419-D5).

**Limitations, by entry:**
- **Not in hand:**
  - GRS 1989 (EQ-GRS-1; cited through *Advances* ch. 20);
  - Sortino & Price 1994 (EQ-DS-1);
  - Rockafellar & Uryasev 2002 (EQ-NT-1);
  - Boudt, Peterson & Croux 2008 (EQ-NT-3; optional);
  - the supply–demand theorem's bibliographic source (EQ-FEAS-1; the derivation governs).
- **Not re-inspected at S4.19:**
  - the iSTOXX guide §118 (EQ-MAP-5; its inspection stays an outstanding limitation, never represented as completed);
  - Michaud & Michaud 2008 ch. 12 (EQ-MAP-3, EQ-TC-1; secondary).
- **Record citation:** Sørensen (EQ-SIG-3; `S4_SCORING_SORENSEN.md`).

**Fingerprints (Q-19).** Of the sources re-checked at S4.19:
- 38 are recorded in `S4_0_SOURCE_INVENTORY.md` and match the files in hand.
- Nine are recorded in other FinSol records and match:
  - DGU 2009 and Sharpe 1964 (`S4_HEURISTICS.md`);
  - Markowitz 1952, Tobin 1958, Jorion 1986 and DGNU 2009 (`S4_MVO_FOUNDATION.md`);
  - PBL 2021 and BL 1992 (`S4_MVO_FAMILY.md`);
  - ANG v2 (`S4_INPUTS_2026-10-07.md` l. 13).
- The iSTOXX guide is recorded but was not checked (no local copy).

**Per-entry classification:**

| Entry | Classes | Sources and qualification |
|---|---|---|
| EQ-H-1 | P | DGU 2009 |
| EQ-H-1a | P | DGU 2009 |
| EQ-H-1b | P | DGU 2009 |
| EQ-H-2 | P | Sharpe 1964 (convention) |
| EQ-H-2a | P | Sharpe 1964 |
| EQ-H-3 | D3 | KO working version 9 May 2010 |
| EQ-H-3a | D3 | KO working version |
| EQ-H-4 | P | MM 2017; S45-D1 engine form (SPEC) |
| EQ-H-4a | P | MM 2017 |
| EQ-H-T | D3 + P | KO eqs. (5)–(6) working version; DGU eq. (15) published |
| EQ-MVO-1 | P | Markowitz 1952; Tobin 1958 |
| EQ-MVO-2 | DER | VERIFIED-DERIVATION |
| EQ-MVO-2a | P + DER | critical-line form |
| EQ-MVO-3 | P | Tobin 1958 |
| EQ-MVO-3a | DER | VERIFIED-DERIVATION |
| EQ-MVO-4 | P | Jorion 1986; DGNU 2009 |
| EQ-MVO-4a | P | DGNU 2009 |
| EQ-MVO-E1 | DER | VERIFIED-DERIVATION (Q-14 bound) |
| EQ-MVO-E2 | P | Jorion 1986 |
| EQ-MVO-3b | DER | VERIFIED-DERIVATION |
| EQ-MVO-5 | P | PBL 2021 |
| EQ-EPO-1 | P | PBL 2021 |
| EQ-EPO-2 | P | PBL 2021 |
| EQ-EPO-3 | P | PBL 2021 |
| EQ-EPO-4 | P | PBL 2021 |
| EQ-EPO-5 | P | PBL 2021 |
| EQ-EPO-6 | P + SPEC | PBL 2021 final; Estrada 2008; thesis final PDF; S419-D3 |
| EQ-BL-1 | P | BL 1992 |
| EQ-BL-2 | P | BL 1992 |
| EQ-BL-3 | P | BL 1992; S4.4 sources |
| EQ-ROB-1 | P | G&I 2003 |
| EQ-ROB-2 | P | G&I 2003 |
| EQ-REF-1 | P | Michaud & Michaud 2008 (book; md5 d1ae84ec9ade, `S4_0_SOURCE_INVENTORY.md` l. 239) |
| EQ-SPLIT-1 | SPEC + P | S47-D6; Tobin 1958; Sharpe 1964 |
| EQ-SIG-1 | P | JT 1993; AMP 2013 |
| EQ-SIG-1R | D3 | BHM accepted manuscript; JEF 2011 governs |
| EQ-SIG-1F / EQ-SIG-2F | D3 + P | E&L NBER 2019 (JF 2022 governs; EL-1 provisional); G&K 2019 published |
| EQ-SIG-2 | P + D3 | MOP 2012 published; HOP SSRN (JPM governs) |
| EQ-SIG-2T | WP | Bruder et al. 2011, no later version known |
| EQ-SIG-3 | P + REC | AMP 2013; G&K 2019; Sørensen record (no source fingerprint) |
| EQ-SIG-4 | P | B&SC 2015; DM 2016 |
| EQ-SIG-5 | P | Paleologo 2025 (EPUB) |
| EQ-MAP-1 | P | PBL 2021 |
| EQ-MAP-2 | P | PBL 2021 |
| EQ-MAP-3 | P; NRI | Grinold 1994; Advances; Michaud & Michaud ch. 12 secondary, not re-inspected |
| EQ-MAP-4 | P | BL 1992; PBL 2021 |
| EQ-MAP-5 | P; NRI | Renshaw et al. 2026; iSTOXX §118 not re-checked (D-4) |
| EQ-TC-1 | P; NRI | CdST 2002; Advances; Michaud ch. 12 not re-inspected |
| EQ-ANC-1 | P | PBL 2021 |
| EQ-FEAS-1 | DER; NIH | derivation; supply–demand theorem source not in hand |
| EQ-TEV-1 | P | Roll 1992 |
| EQ-TEV-2 | P | Jorion 2003 |
| EQ-GRS-1 | P; NIH | Advances ch. 20; GRS 1989 not in hand |
| EQ-RS-1 | D3 + WP | MRT May 2009 (JPM governs); Spinu 2013 SSRN only |
| EQ-RS-2 | D3 | LdP 23 May 2016 (JPM governs) |
| EQ-RS-3 | P | C&C 2008 |
| EQ-RS-4 | WP | Varadi et al. 2012, authors' release |
| EQ-RS-5 | P | CdST 2011 |
| EQ-NT-1 | D3; NIH | R&U 1999 preprint (J. Risk 2000 governs); R&U 2002 not in hand |
| EQ-NT-2 | D3 + DER | CUZ UF 2003-15 (IJTAF 2005 governs); relative form a derivation |
| EQ-NT-3 | D3; NIH | BCP 24 May 2012 (J. Risk 2013 governs); BPC 2008 not in hand (optional) |
| EQ-DS-1 | P; NIH | S&vdM 1991; MTXY 1993; K&S; Cesarone 2026; Sortino & Price 1994 not in hand |
| EQ-DS-2 | P + DER | MTXY 1993; Cesarone 2026; homogenisation a derivation |
| EQ-SCN-1 | P + SPEC | Grinold Advances ch. 32; rule S412-D6, F-1 |
| EQ-NT-4 | P + SPEC | ABD 2014; T&B 1973; AQR 2026; TPA-R S412-D4 (a) |
| EQ-AG-1 | SPEC; BL-ANG | ANG v2 p. 10; FAJ version recorded (S419-D5), V-1 comparison triggered |
| EQ-AG-2 | SPEC; BL-ANG | as AG-1 |
| EQ-AG-3 | SPEC; BL-ANG | as AG-1 |
| EQ-AG-4 | AS-REC | as recorded in the entry; not examined by S4.19 |

D-3 and G4 criterion 5 are preserved, and acquisition is not a prerequisite.

#### B.4 Verification references

- `verification/s419_epo_semicov.py`: reference verification of EQ-EPO-6 and the SEMI configurations. Not a test of record; nothing is CERTIFIED.
  - Contents: 39 mathematical and 6 policy checks; all 62 computed outputs finite; 0 warnings; synthetic fixtures only.
  - Invocation: `env -u PYTHONOPTIMIZE python3`.
  - Script sha256 `2ba599d73fbc8a65ff1d47b7c3f93a9cc190cbbeffb76689e5b6d3608d95a750`. This is the version reviewed at Owner Review 2 (sha256 `03ee24fd…`) with two changes only: the docstring now describes it as a repository script, and it refuses optimised Python, because its checks are asserts.
  - Output sha256 `b03ccb2587e3ffd3d6cb8b65acb42209d974837b98b5c5e9223818e3f8770acf`, byte-identical for both versions and on every run.
- Existing reference scripts are reused, as cited in each block. No new verification programme was run for ordinary reconciliation.
- **S4.13 checker** (`verification/s413_risk_dependencies.py`, unchanged): its output changes only by the S419-D2/D3 additions:
  - input rows 33 → 35;
  - objects 8 → 9;
  - candidates 24 → 25;
  - ESTIMATOR 7 → 8;
  - Binding unresolved 34 → 36;
  - decision IDs found elsewhere 33 → 35.

  The fingerprints are in the CHANGELOG entry for the S4.19 application.

### C. Outstanding dependencies (handed forward; none resolved by S4.19)

**S4.20 split-rule dependencies (pre-existing):**
- **C3-1:** the frontier geometry and the selection convention for several, or no, σ*-crossings (D-27, D-28).
- **C3-2:** the Anchored EPO exposure, COV and SEMI (D-23 … D-26).
- **C3-3:** the normalisation of zero-net long/short mixes and the base on which L acts (D-1).

| # | Item | Origin | Destination |
|---|---|---|---|
| D-1 | Typed contracts: inputs by ID, declared return basis per μ-consuming method, failure codes, canonical configuration form, contract versions, EQ-SPLIT-1 exception classes (A5, D2, TPA-R), other geometries for EQ-SPLIT-1, normalisation of zero-net mixes | S4.19 blocks; F-1 | S4.20 |
| D-2 | Combination basis of the final ensemble, cap and R3, with no projection or repair (unresolved; preserved) | OR2-2; S4.18 | S4.20, S12 |
| D-3 | Scratch limitations of the split-segments check, recorded for the fixture only (start at the analytic solution, no success or feasibility check, `tf.sum() > 0`) | OR2-2 | S4.24 fixture |
| D-4 | Tests of record (T-1 … T-26, T-6), CERTIFIED under D8(j), level-2 runs; implementation-level COMPUTATION VERIFIED for every method | S4.14; `S4_PLAN.md` l. 478 | S4.23 |
| D-5 | The S4.13 additions for S419-D2 and S419-D3 in `S4_RISK_DEPENDENCIES.md`, with the checker output changing only as stated in B.4 | S419-D2; S419-D3; OR2 | Discharged by the S4.19 application (B.4) |
| D-6 | The S4.19 texts applied by a guarded mechanism, rehearsed on a fresh copy of the baseline | OR2; the final review | Discharged by the S4.19 application (CHANGELOG) |
| D-7 | κ stays a CRO diagnostic (B-9); EQ-MVO-E1 bound per Q-14 | Q-14 | `S4_CRO_CONTRACT.md` §7.1 (done), S4.20 |
| D-8 | μ input route for EQ-SIG-2 (scale constant cancels within one normalised vector only; O-3) | Q-2; Q-17 | S4.20 |
| D-9 | MAP-1 … 4 acceptance; MAP-5 V0 acceptance; R-1/R-2 binding; signal-to-μ route | S49-D4; REN-D3; Q-15 | S9d |
| D-10 | μ from S9 (CMA candidates, EQ-CMA placeholders); TPA alphas from the CMA vector | S4.15; S412-D4 | S9, S9b |
| D-11 | Scenario generation, betas, unsmoothing, RO-2, RO-8, P-SEC fields; BP-3 and the D12 question (EQ-AG-4) | S4.19 blocks; `S4_CRO_CONTRACT.md` | S10/S11, then the owner |
| D-12 | Duplicate grouping rule, metric, τ_grp; ε_Σ | S414-OD-7; S416-D2, D5 | before S4.23 |
| D-13 | k_SR and τ_P values | S414-OD-6, OD-3 | owner or an ADR, before PC-E2 admission |
| D-14 | Ensemble and deliberation formulas (EQ-ENS, EQ-DEL) | S4.17, S4.18 | S12 |
| D-15 | Evaluation hypotheses (K&S persistence, Cesarone comparison, TPA concentration, EQ-H-1b) | S4.19 blocks | S7 |
| D-16 | Published-version comparisons (D-3, 11 entries) | D-3; G4 criterion 5 | G4 judgement; no acquisition prerequisite |
| D-17 | ANG *FAJ* version recorded (S419-D5). The comprehensive V-1 reconciliation of FinSol's ANG v2 records is a bounded source review: material differences affecting adopted mathematics, decisions or dependencies, plus citation and exhibit corrections. ANG v2 is not replaced automatically and S4.14 is not reopened | S419-D5 | before final G4 acceptance; not a prerequisite for S4.19 application or closure |
| D-18 | EL-1 (E&L against *JF* 2022) | S4.8 | as recorded (requested) |
| D-19 | EQ-DIAG-8, diversification ratio: inclusion decided (S419-D6, option C). Open:<br>• the operational field contract: w/p binding and reporting convention, separate construction-level and final-portfolio values only where they differ;<br>• applicability, long–short included;<br>• failure semantics under the S4.16 result kinds and reason codes;<br>• participation in the existing sensitivity framework.<br>Then implementation and verification. Any quantitative scoring role is S12's | S4.19 cross-references; S419-D6 | S4.20; S4.23/S4.24; S12 |
| D-20 | ADR-0027 PROPOSED; G4 OPEN; contingent provisions (Ctg) reconciled at G4 | standing | G4 |
| D-21 | S4.2b (accountability layer, `S4_PLAN.md` l. 263) and S4.15b (downstream inventory, l. 277): DRAFTED as recorded; not affected by S4.19 | standing (kept visible) | as recorded |
| D-22 | EQ-AG-4 and Bera & Park: research lane, as recorded | S4.14 | S9, S10/S11, then the owner |
| D-23 | **Anchored EPO exposure contract (PC-B7, COV).** How the calibrated output reaches σ*, and under which EQ-SPLIT-1 clause | C3-2; Q-8; EQ-EPO-3 block | S4.20 (split rule) |
| D-24 | **Anchored EPO Semicov exposure contract (PC-B7 · SEMI).** As D-23, kept separately identifiable | C3-2; EQ-EPO-6 (exposure); `S4_MVO_FAMILY.md` "Semicovariance risk basis" | S4.20 (split rule) |
| D-25 | **Simple versus Anchored path.** Simple EPO (COV, SEMI): the unconstrained path in γ is a homogeneous ray, and post-scaling is equivalent only when unconstrained. Anchored EPO (COV, SEMI): the path x(γ) = (1/γ)u + b is generally affine; its direction changes with γ unless u ∥ b; at θ_E = 1, with a valid positive-definite diagonal risk input and a feasible anchor, the endpoint is a for every γ > 0; where the anchor is infeasible, the constrained anchor-deviation minimiser governs, and its independence from γ > 0 does not make the anchor feasible. The split-rule contract keeps the two apart | Q-8; §0.4 γ row; EQ-SPLIT-1 annotation | S4.20 |
| D-26 | **Endogenous anchored calibration preserved.** γ is fixed by EQ-EPO-3 eq. (21) or EQ-EPO-6 (f) on the conventional Σ (AC-5). It is not varied again for exposure without explicit authority. The fixed-γ hybrid is not authorised | Q-8; S419-D3 | S4.20 |
| D-27 | **Target crossings.** √(x′Σx) = σ* may have zero, one or several admissible solutions. No nearest-target rule, tie-break, repair or fallback is adopted. Statements of the σ*-point read "where an admissible crossing exists" | Q-9; C3-1 | S4.20 |
| D-28 | **Frontier-selection and feasibility conventions.** For B3, B4, B6 and B6 · SEMI, "their efficient frontier" is the method's own geometry, without generalising S4.6. The final R3 feasibility checks and the S4.18 feasibility result are preserved; no projection or repair. The combination basis is D-2 | C3-1; OR2-2; Q-6 | S4.20 |
| D-29 | **Full-shrinkage short-circuit and typed-failure ordering.** Calibration required (θ_E < 1; v′Σv = 0, for example μₑ = 0) versus irrelevant (θ_E = 1, where the anchor endpoint stands). Open: whether the engine short-circuits the calibration at θ_E = 1, the order of checks, and the codes (zero downside variance included). No fallback | Q-10; EQ-EPO-6 (f); CRO I-2 | S4.20 (codes) |
| D-30 | **Operational downside-risk horizon conversion.** S⁻, d_i and SV_p are estimated at the optimisation period. Any conversion is separately declared and authorised; none is adopted. The aggregation conditions of R-B5 and EQ-EPO-6 (g) are mathematical statements, not a conversion method | Q-11; Q-16; §0.6 R-B5; RO-9 (`S4_RISK_DEPENDENCIES.md`) | S4.20 / S10 |

### D. References

- **Records:**
  - the CHANGELOG entry "S4.19 application" (`notes/v2/CHANGELOG.md`);
  - `notes/v2/HANDOFF.md` §3.1;
  - `verification/README.md` (S4.19 row);
  - the step records' ladder pointers: `S4_HEURISTICS.md` §7, `S4_MVO_FAMILY.md` §8, `S4_RISK_STRUCTURED.md` §7, `S4_NON_TRADITIONAL.md` §8 and §9;
  - `S4_CRO_CONTRACT.md` §6.9 and §16.
- **Formal closure:** S4.19 is closed by a separate owner decision. Until then the `S4_PLAN.md` S4.19 row is unchanged.

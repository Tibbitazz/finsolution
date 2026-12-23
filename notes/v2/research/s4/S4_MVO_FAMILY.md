# S4.7 Mean–variance family — PC-B1, B2, B3, B4, B6, B7: method records

**Document status:** REVIEWED (2026-10-08). Owner decisions S47-D1 … S47-D6 recorded (§5); S47-D7 added 2026-10-15 (Michaud patent family closed). · **Basis:**
- S4_PLAN §G (step S4.7) and §F (EQ-MVO-5, EQ-EPO-1 … 5, EQ-BL-1 … 3, EQ-ROB-1 … 2, EQ-REF-1);
- `S4_METHODS_OUTLINE.md` §1–§2;
- `S4_MVO_FOUNDATION.md` (S4.6; S46-D1);
- ADR-0024 §3–§5, §7 (EPO lineage); ADR-0025 (admission); ADR-0027 D3–D4 (risk model; runtime diagnostics); decision D-2 (Michaud IP check).

**Related files:**
- Equations: `S4_EQUATION_REGISTER.md`, S4.7 entries.
- Verification: `verification/s47_max_sharpe.py`, `s47_epo_pbl.py`, `s47_black_litterman.py`, `s47_robust_mv.py`, `s47_resampled_frontier.py` (all PASS; synthetic data and published inputs). Earlier: `s44_black_litterman_*.py`, `s46_*.py`.
- Issues: `ANG_ISSUES_REGISTER.md` (ANG-41, ANG-47 annotated; ANG-48, ANG-49 new; BL-2, MCH-1, PBL-1, PBL-2).

**Scope:** the mathematics of the six return-optimised methods, verified against their sources. **Nothing here selects or ranks methods** (admission ADR-0025, evaluation S7).

---

## 0. Summary

**Findings:**
1. **Maximum Sharpe (B1)** under Policy Statement constraints (caps, group limits, tracking error) is a convex problem after the substitution y = κx. It matched multi-start direct maximisation in all 25 test problems, with constraints binding.
2. **EPO (B6/B7) unifies the family.** PBL's general EPO contains:
   - standard MVO (w = 0);
   - the anchor (w = 1, or τ = 0);
   - Black–Litterman with absolute views (P = I);
   - robust optimisation with an ellipsoidal set for expected returns;
   - ridge-type regularisation.

   Every one of these identities was verified numerically. The fully shrunk EPO with a TSMOM-type signal is equal-volatility weighting, the same weighting as inverse volatility (PC-A3).
3. **A boundary case in PBL's robust result (PBL-1).** When the uncertainty set is large (c ≥ c*), the robust portfolio is exactly the anchor, which corresponds to τ = 0. Proposition 2's statement covers only τ > 0. This is minor.
4. **Black–Litterman (B2).**
   - BL 1992 optimises with Σ, treating covariances as known (fn. 4), and uses a diagonal Ω.
   - The appendix formula has a misprint (BL-2). Read literally it gives τ²Π instead of Π when there are no views.
   - When Ω is proportional to τ, as in both He–Litterman's and Idzorek's rules, τ cancels from the posterior mean.
5. **Robust mean–variance (B3, Goldfarb & Iyengar).** The verified elements are:
   - the worst-case formulas (vertex enumeration and brute force over the ellipsoid);
   - the factor-model shortcut for the worst case;
   - the robust minimum-variance and maximum-Sharpe problems;
   - the regression-calibrated uncertainty sets, which give 95% coverage at ω = 0.95.

   Two caveats:
   - G&I need a **factor model and its regression statistics**, which ANG's PC inputs do not provide (ANG-48).
   - The simpler robust variant with ellipsoidal uncertainty in expected returns **is EPO** (PBL Prop. 2), so it would not be a distinct method.
6. **Resampled frontier (B4).** Michaud & Michaud's published example reproduces:
   - classical maximum Sharpe within 0.6 percentage points, and minimum variance;
   - resampled minimum-variance, middle and maximum-return portfolios within 0.7, 1.6 and 3.0 percentage points (500 replications).

   The procedure and the "forecast confidence" parameter are patented or patent-pending (D-2). ANG specifies none of its parameters (ANG-49). Table 6.1's "middle" portfolio is not defined (MCH-1).
7. **Estimation error, the common thread.** On the printed inputs, the unconstrained maximum-Sharpe ratio moves between 0.245 and 0.264 from input rounding alone, while the long-only result is stable. This is Michaud's error maximisation, and it is why every method here regularises (shrinkage, constraints, robustness or resampling).

**Decisions for the owner (§5):**
- S47-D1: Black–Litterman convention.
- S47-D2: how the EPO shrinkage w is set.
- S47-D3: the anchor for anchored EPO.
- S47-D4: robust mean–variance specification.
- S47-D5: resampled-frontier specification and the IP check.
- S47-D6: the cash/risky split carried from S46-D1, which affects every method here.

---

## 1. Sources read (stage 1)

| Method | Governing source | Version | Read | Notes |
|---|---|---|---|---|
| PC-B1 | Tobin 1958; Sharpe 1964 (tangency), Markowitz 1952 (problem) | Read at S4.5/S4.6 | — | ANG-47 |
| PC-B2 | Black & Litterman 1992, *FAJ* 48(5):28–43 | Published (JSTOR), md5 `6a8e2bbebdb4` | Views section, appendix (p. 42), footnotes (p. 43); tables located, not transcribed | He & Litterman, Idzorek reproduced at S4.4. Printed page = PDF page + 26 |
| PC-B3 | Goldfarb & Iyengar 2003, *MOR* 28(1):1–38 | Published (JSTOR), md5 `09a33510a521` | §§2–3, §5 and the special case (pp. 1–20); equations from page images | Printed page = PDF page − 1 |
| PC-B4 | Michaud & Michaud 2008, *Efficient Asset Management*, 2nd ed. | Book (owner upload) | Ch. 2 data (p. 16), ch. 5 (pp. 36–39), ch. 6 (pp. 42–56) | Patented procedure (D-2) |
| PC-B6, PC-B7 | Pedersen, Babu & Levine 2021, *FAJ* 77(2):124–151 | Published, open access, md5 `82ce461a4258`; author version md5 `75c0752ae184` (same structure; equation numbers differ) | §§II–III, Tables 1–2, Fig. 2, App. B; equations from page images | Not in ANG (roster extension) |

**Not reproduced:**
- PBL's and BL's empirical tables (they need data).
- BL 1992's tables. Its currency-hedged equilibrium across about 20 assets would need a long transcription from scanned tables; its posterior arithmetic is covered by the He & Litterman and Idzorek reproductions (S4.4).

---

## 2. Lineage (MVO → estimation error → regularisation)

```
                  Markowitz (1952) problem ─── Tobin (1958) / Sharpe (1964): riskless asset, tangency
                                   │
                   PC-B1 maximum Sharpe (EQ-MVO-3, 3a, 3b)
                                   │   estimation error: κ(Σ) amplification (EQ-MVO-E1),
                                   │   problem portfolios (EQ-MVO-5), DGU / Jorion (S4.5, S4.6)
       ┌───────────────┬───────────┴─────────────┬──────────────────────┐
  shrink the inputs   Bayesian prior          robust worst case      resample and average
  (risk and signal)   (equilibrium anchor)    (uncertainty sets)     (estimation noise)
       │               │                         │                      │
  PC-B6 simple EPO    PC-B2 Black–Litterman   PC-B3 robust MV        PC-B4 resampled frontier
  PC-B7 anchored EPO  (P = I case = EPO,      (G&I factor-model      (Michaud & Michaud)
  (PBL 2021)           PBL Prop. 3)            sets; the ellipsoidal-mean
                                                case = EPO, PBL Prop. 2)
```

EPO's Proposition 3 shows that B6/B7 nest MVO, the anchor, BL with absolute views and ellipsoidal-mean robust optimisation. What keeps B2, B3 and B4 distinct from EPO:
- **B2:** relative views (P ≠ I) and the market-equilibrium anchor.
- **B3:** factor-model uncertainty in the covariance, not only in the mean.
- **B4:** a non-parametric averaging of re-optimised portfolios.

---

## 3. ANG and sources (stage 3)

| ID | Finding | Status |
|---|---|---|
| ANG-47 | Maximum Sharpe cites Markowitz 1952; the tangency comes from Tobin and Sharpe | Recorded at S4.6; PC-B1 record below |
| ANG-41 | BL conventions unspecified (Σ vs Σ + M̄⁻¹; Ω; τ) | → S47-D1 |
| ANG-48 (new) | Robust MV: which of G&I's problems (min variance / max return / max Sharpe) and which uncertainty sets is not specified; G&I need a factor model and regression statistics, which are not among ANG's PC inputs (CMAs + Σ); the ellipsoidal-mean alternative coincides with EPO | → S47-D4 |
| ANG-49 (new) | Resampled frontier: replications, simulated sample length (forecast confidence), association rule and frontier point are unspecified; the procedure is patented | → S47-D5 |
| BL-2 | BL 1992 appendix item 8 misprint | Source issue (L) |
| PBL-1 | Prop. 2 boundary at c ≥ c* | Source issue (L) |
| PBL-2 | The grid for the out-of-sample w choice is not stated | Source issue (L) |
| MCH-1 | Table 6.1 "middle" undefined; France/Japan tie in the printed inputs | Source issue (L) |

---

## 4. Method records (stages 2, 4, 5, 7)

Common to all six:
- **Inputs:** μ = CMA excess returns over the cash rate (S46-D1; A.CMA, S9) and Σ (authoritative risk model of the strategic problem, ADR-0027 D3).
- **Domains:** asset class, fund/ETF, security, sleeve, provided μ and Σ are defined there.
- **Constraints:** Policy Statement linear and tracking-error constraints enter natively. Non-linear limits (drawdown, CVaR) do not (S4.12).
- **Output:** risky-asset weights. The cash share is set per S47-D6.
- **Failures:** typed records (I-2), never a silent fallback.

### PC-B1 Maximum Sharpe ratio
- **Sources:**
  - Tobin 1958 §3.6 and Sharpe 1964 Part III: tangency and separation.
  - Markowitz 1952: the problem.
  - ANG cites Markowitz only (ANG-47).
- **Definition:** w_tan = argmax μ′x/√(x′Σx) over the constraint set (EQ-MVO-3/3a/3b). Closed form when only the budget applies.
- **Parameters:** none beyond the constraint set (user-authorised) and r_f (S46-D1).
- **Failures:**
  - `TANGENCY_UNDEFINED`: budget-only problem with r_f ≥ m_g;
  - `NO_POSITIVE_EXCESS_RETURN`.
- **Invariants:**
  - independent of risk aversion (Tobin);
  - invariant to scaling μ by a positive constant;
  - convex solution = direct maximum.
- **Verification:** `s46_mvo_closed_forms.py`, `s47_max_sharpe.py`.
- **Agent-readable summary:**
  - *Objective:* highest expected excess return per unit of risk.
  - *Sensitivities:* the most sensitive method to errors in μ (EQ-MVO-E1; the unconstrained Sharpe moves 0.245–0.264 under input rounding alone).
  - *Valid comparison:* the efficient benchmark when CMAs are trusted.
  - *Invalid comparison:* in-sample Sharpe as evidence of quality (I-9).
- **Ladder:** MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level).

### PC-B2 Black–Litterman
- **Sources:** BL 1992 (governs); He & Litterman 1999 and Idzorek 2005 (S4.4).
- **Definition:**
  - prior Π = δΣw_mkt (EQ-BL-1);
  - posterior E[R]‾ with views (P, Q, Ω) (EQ-BL-2);
  - optimisation on the posterior (EQ-BL-3).
- **Inputs:**
  - w_mkt from PC-A2 data (S45-D3);
  - δ;
  - views from the AC agents' CMAs (S4.15/S9);
  - Ω from the CMAs' confidence.
- **Parameters (recommended, S47-D1):**
  - δ: system-estimated (market risk premium and variance);
  - P = I (absolute views, one per asset class);
  - Q = the CMA vector;
  - Ω diagonal (BL 1992 item 7) with ω_i from each CMA confidence via Idzorek's closed form (IDZ-1);
  - τ fixed (it cancels when Ω ∝ τ);
  - optimisation with Σ (BL 1992).
- **Role boundary:** BL equilibrium returns are also an ANG CMA method (CMA-3, S4.15). As a CMA they are a belief input; as PC-B2 they are a construction method. The two roles stay distinct.
- **Invariants:**
  - no views → Π, hence the market portfolio;
  - full confidence → the views hold exactly;
  - P = I equals Bayesian EPO with the market anchor.
- **Verification:** `s44_black_litterman_*.py`, `s47_black_litterman.py`, `s47_epo_pbl.py`.
- **Agent-readable summary:**
  - *Intuition:* start from the market and tilt toward views in proportion to confidence.
  - *Sensitivities:* the views' confidence; δ; the market weights (data contract).
  - *Failure modes:* market weights undefined for some classes (cash, commodities: S45-D3).
- **Ladder:** MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level); convention pending S47-D1.

### PC-B3 Robust mean–variance
- **Source:** Goldfarb & Iyengar 2003.
- **Definition (recommended, S47-D4):** robust maximum Sharpe (eqs. 35–39) with factor-model uncertainty sets:
  - box for the means;
  - ellipsoids for the loadings;
  - intervals for the residual variances;
  - calibrated by the §5 regression confidence regions at ω.
- **Inputs:**
  - a factor model (V₀, F, D) and its regression statistics (s_i², AᵀA) over p periods;
  - μ (the regression intercepts in G&I, or CMA-based means: S47-D4).
- **Parameters:**
  - ω: fixed at 0.95 (G&I's typical range 0.95–0.99); 0.99 as sensitivity-only;
  - factors: declared in the contract;
  - d̄: a worst-case residual-variance rule.
- **Failures:**
  - `NO_POSITIVE_WORST_CASE_EXCESS_RETURN`: G&I's constraint qualification, i.e. at least one asset's worst-case return above r_f;
  - `NO_FACTOR_MODEL`.
- **Invariants:**
  - zero uncertainty reduces to the classical problem;
  - the worst case is a valid bound;
  - the robust optimum beats the classical portfolio's worst case.
- **Verification:** `s47_robust_mv.py`.
- **Agent-readable summary:**
  - *Intuition:* optimise against the worst parameters inside a confidence region, so noisy estimates are penalised.
  - *Sensitivities:* ω and the factor choice.
  - *Failure modes:* too large an ω gives a very conservative portfolio (G&I p. 18).
- **Ladder:** MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level); specification pending S47-D4.

### PC-B4 Resampled efficient frontier
- **Source:** Michaud & Michaud 2008 (governs; ANG cites Michaud 1998). **IP check first (D-2).**
- **Definition:**
  - simulate T periods from (μ, Σ) and re-estimate;
  - compute the constrained efficient frontier (51 portfolios);
  - repeat K times and average the rank-associated portfolios (EQ-REF-1).
- **Parameters (recommended, S47-D5):**
  - T = the length of the estimation sample. That is the book's base case; tuning T as a "forecast confidence" level is patent-pending and is not adopted;
  - K ≥ 1,000: at 500, our reproduction differed from the book by up to 3 percentage points;
  - rank association (the book's default);
  - seed recorded;
  - proposal = the RE portfolio with the highest Sharpe ratio on the original inputs (parameter-free and consistent with B1); λ-association is the alternative.
- **Invariants:**
  - weights sum to 1 and are non-negative;
  - the fn. 7 identity;
  - large T approaches the classical frontier.
- **Verification:** `s47_resampled_frontier.py` (specification check only).
- **Agent-readable summary:**
  - *Intuition:* average many equally plausible optimal portfolios.
  - *Sensitivities:* T (confidence); K (Monte Carlo noise).
  - *Valid comparison:* against the classical frontier on the same inputs.
- **Ladder:** MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (specification check); implementation blocked until the D-2 check. *[2026-10-15]* D-2 closed for the family (S47-D7); implementation no longer blocked.

### PC-B6 Simple EPO
- **Source:** PBL 2021. Roster extension (ADR-0024 §7). UEPO, SEPO and DEPO are excluded (X-20).
- **Definition:** EPO^s(w) = Σ_w⁻¹s/γ, with Σ_w = (1 − w)Σ̃ + wV (EQ-EPO-1/2). For our long-only use (V1): maximise x′m_w − ½x′Σ_w x under Policy Statement constraints. The unconstrained optimum is eq. (18); the KKT conditions are verified.
- **Inputs:**
  - s = the CMA excess-return vector. EPO is signal-agnostic (PBL p. 136), and signal combinations are S4.9's question;
  - Σ̃ = the authoritative risk model.
- **Parameters (recommended, S47-D2):**
  - θ = 0: the authoritative Σ is the input, and θ and w compound anyway;
  - w: system-estimated by PBL's past-only rule (expanding window, maximum trailing Sharpe on a pre-registered grid, at least 15 years of history), pre-registered at S7;
  - γ: scale only (S47-D6).
- **Invariants:**
  - w = 0 → MVO on Σ̃;
  - w = 1 → V⁻¹s/γ;
  - the Sharpe ratio is independent of γ;
  - θ and w compound as (1 − θ)(1 − w).
- **Caution:**
  - PBL's evidence is long–short futures and industry portfolios.
  - Our M-2 test found that EPO with w = 0.75 over-corrects under long-only caps (`S4_RISK_MODEL_CHOICE.md`). The past-only rule may well pick w ≈ 0 in our setting, and that is a legitimate outcome.
- **Verification:** `s47_epo_pbl.py`.
- **Ladder:** MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level); w protocol pending S47-D2.
- *[2026-12-22, S4.19]* "θ = 0" above reads under S47-D2 as superseded in part (S419-D2): no method-private pre-shrink. Where the problem's object is built from raw sample covariance, it carries the 0.05 initial step.
- EPO Semicov is not an X-20 item. S419-D3 authorises it as a risk-basis configuration of this method and of PC-B7 ("Semicovariance risk basis" below).

### PC-B7 Anchored EPO
- **Source:** PBL eqs. (21)–(22).
- **Definition:** EPO^a(w), with γ set so that the signal component's risk equals the anchor's (EQ-EPO-3).
- **Inputs:** as B6, plus the anchor a (S47-D3 → S4.10).
- **Parameters:** w as B6; the anchor per S4.10.
- **Invariants:**
  - w = 1 → the anchor;
  - w = 0 → MVO scaled to the anchor's risk.
- **Verification:** `s47_epo_pbl.py`.
- **Ladder:** MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level); anchor pending S4.10.

### Semicovariance risk basis (configurations of Simple and Anchored EPO; S419-D3)

*[2026-12-22, S4.19 supplement; owner decisions S419-D2 and S419-D3; Owner Review 1]*

- **What this is:** a risk-basis configuration field on the EPO framework, **risk basis ∈ {COV, SEMI}**, default COV. Two configurations are registered: **PC-B6 · SEMI** (Simple EPO Semicov) and **PC-B7 · SEMI** (Anchored EPO Semicov).
  - They are configurations of PC-B6 and PC-B7, not roster items (precedent: PLAN amendment 19). No ADR-0024 change; the roster count is unchanged.
  - The four configurations stay distinct in identity, dependencies, verification, admission and diagnostics.
  - Whether any becomes a separate roster item is decided by the S4.20 typing.
- **Source:**
  - the thesis *Liquid Illiquid Alpha* (final PDF; SRCINV §30) for the concept;
  - Estrada (2008) eq. (5), p. 58, for the estimator;
  - PBL eqs. (9)–(10), (18)–(22) by substitution for the EPO algebra.
  - The thesis research code is provenance only.
- **Definition:** EQ-EPO-6.
  - The optimisation matrix is S⁻_{θE} = R_{θE}(S⁻₀), with S⁻₀ = R_{0.05}(S⁻) from the object layer (S419-D2).
  - The risk target (σ* on σ(p) = √(p′Σp)), the anchored calibration and the anchors are on the problem's conventional Σ (AC-5; ANCH l. 153).
- **Inputs:**
  - μₑ, the CMA excess-return vector, as B6 (EPO is signal-agnostic; S4.9);
  - RO-9, the problem's downside second-moment object (RISK §2);
  - RO-1 or RO-2 for Σ;
  - for B7 · SEMI, the anchor a per S410.
- **Parameters:**
  - θ_E per S47-D2(ii) (same grid and past-only rule; the SEMI arms pre-registered at S7);
  - θ_R = 0.05 fixed at the object layer and not tuned, so there is no joint calibration (owner §33);
  - γ: role (i) for B6 · SEMI (scale or frontier, S47-D6); role (ii) for B7 · SEMI (endogenous calibration, EQ-EPO-6 (f)).
- **Invariants** (verified, `s419_epo_semicov.py`):
  - B6 · SEMI: θ_E = 0 → MVO on S⁻₀; θ_E = 1 → μₑ,i/(γd_i²); the unconstrained path is a ray in γ.
  - B7 · SEMI: θ_E = 0 → B6 · SEMI on S⁻₀ at the calibrated γ; θ_E = 1 → a, for every γ > 0 (unconstrained, admissible anchor); the unconstrained path in γ is affine, not a ray.
- **Exposure** (OR1 §6–§7):
  - B6 · SEMI: the S⁻_{θE}-efficient portfolio at which conventional σ(p) = σ*, where an admissible crossing exists. There may be zero, one or several crossings; the selection convention is S4.20's (C3-1).
  - B7 · SEMI: the calibrated γ is not varied again. Its exposure treatment is a required S4.20 split-rule provision (C3-2).
  - The fixed-γ hybrid (S⁻ objective plus a conventional-risk constraint at a γ below γ*) is not authorised.
- **Degenerate cases:** EQ-EPO-6 (b) and (f).
  - A zero downside variance and a required-but-undefined calibration are typed failures (CRO I-2).
  - At θ_E = 1 the calibration is irrelevant and the anchor endpoint stands.
  - Codes, the short-circuit and the check ordering are S4.20's.
- **Caution:**
  - x′S⁻x is not a portfolio semivariance (EQ-EPO-6 (h)).
  - Long–short is not authorised (V1 long-only; EQ-EPO-6 (i)).
  - EQ-EPO-4's equivalences are not claimed (EQ-EPO-6 (j)).
  - The thesis evidence is for a historical configuration: FF49 industries, monthly, 60 months, γ = 1, 10% target, calibration on Σ_DD, inverse semi-deviation anchor. It is not an exact replication, and its results are evidence about that configuration only (OR1 §5).
- **Not adopted:** EQ-EPO-6 (l).
- **Verification:** `verification/s419_epo_semicov.py`, with `s47_epo_pbl.py`, `s410_anchor_benchmark.py` and `s412_downside_b5.py` for the shared algebra and Estrada's matrix.
- **Ladder (S4.19, 2026-12-22).** Each configuration separately, PC-B6 · SEMI and PC-B7 · SEMI:
  - first MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level; reference verification `verification/s419_epo_semicov.py`);
  - then NOTATION RECONCILED, recorded in `S4_EQUATION_REGISTER.md`, "S4.19 reconciliation record" (A.4), with EQ-EPO-6 and the PC-B6/B7 entries reconciled.
  - Nothing stronger: no contract, implementation-level verification, fixtures, admission or enablement.

---

## 5. Owner decisions (stage 6)

*[2026-10-08]* **Owner note (cross-cutting): the engine allows both long-only and long/short portfolios, according to the user's preferences and abilities** (Policy Statement and account permissions; e.g. short selling at Nordnet only in the aksje- og fondskonto, with tests: `research/S3_FINDINGS.md`). Consequences:
- **PC-B1:** the homogenised problem handles any linear constraints; long/short adds a gross-exposure limit (linear after splitting x = x⁺ − x⁻).
- **PC-B2:** the BL posterior is unconstrained by nature; constraints enter the optimisation step.
- **PC-B3:** G&I assume long-only after p. 11 but give the transformation φ = φ⁺ − φ⁻ (p. 11).
- **PC-B4:** Michaud's base case is sign-constrained; the long-short treatment is in the book's ch. 9, not yet read (gap for long/short REF). *[2026-10-15]* Ch. 9 (benchmark-relative and long-short, incl. 130/30 resampling, Exh. 9.3) and ch. 7 (rebalancing and monitoring) read; the long/short B4 mathematics is specified when a long/short B4 variant is needed (S47-D7).
- **PC-B6/B7:** PBL's own setting is long/short (unconstrained); long-only uses the constrained V1.
- **PC-A1 … A4** are long-only by definition.


### S47-D1 — Black–Litterman convention

*[2026-10-08]* **Owner decision: follow the 1992 paper** (weights with Σ; Ω diagonal; Π = δΣw_mkt). BL 1992 leaves the construction of Ω to the investor's confidence; mapping each CMA's confidence to ω via IDZ-1 stays the recommended rule within that framework, to be confirmed when CMA confidences are specified (S4.15/S9).
- **Options:**
  - (a) BL 1992: optimise with Σ; Ω diagonal.
  - (b) He & Litterman: Σ + M̄⁻¹ in the weight step; Ω = τ·diag(PΣP′).
- **Further elements:**
  - Ω rule: Idzorek's confidence closed form (IDZ-1) vs He–Litterman's proportional rule;
  - views: absolute (P = I) from the CMAs vs relative views.
- **Recommendation:**
  - (a) BL 1992;
  - absolute views P = I with Q = the CMAs;
  - Ω from each CMA's confidence via IDZ-1;
  - τ fixed.
- **Why:**
  - BL 1992 governs.
  - ANG's AC agents already output a confidence with each CMA (ANG p. 6), which IDZ-1 maps directly to Ω.
  - With Ω ∝ τ, τ cancels from the posterior mean (verified), so its value does not matter under (a).
  - Relative views have no source in our pipeline yet (S9).

### S47-D2 — EPO shrinkage w

*[2026-10-08]* **Owner decision: w is endogenous, chosen by PBL's past-only rule (best trailing Sharpe).** The owner asked (i) raw vs 5%-pre-shrunk risk model and (ii) grid size. Recommendations, from PBL's evidence (Table 2; p. 138) and the design study `verification/s47_epo_grid_design_study.py` (synthetic, protocol resolution only):
- (i) apply EPO to the **authoritative risk model** of the problem (ADR-0027 D3), with no method-private pre-shrink (θ = 0); θ = 0.05 as sensitivity-only. Reasons: for simple EPO θ is an exact reparametrisation of w (correlations × (1 − θ)(1 − w), verified); pre-shrinking raised plain MVO's Sharpe by 0.014–0.027 but changed the past-only EPO result by only +0.001/+0.004 (within 2 s.e.) and the best fixed w by −0.002/−0.000, as PBL report ("almost no effect" once correlations are shrunk heavily).
- (ii) an **11-point, logit-spaced grid {0, 0.01, 0.03, 0.1, 0.25, 0.5, 0.75, 0.9, 0.97, 0.99, 1}**, pre-registered at S7, plus a pre-registered switching margin (hysteresis) tested at S7. Reasons: a 3-point grid lost 0.005–0.018 Sharpe; 8–11 points were indistinguishable; 21 or 101 points added at most +0.004 while w changed in 14–56% of months instead of 6–8%. Trailing-Sharpe estimation error over 15 years (≈ 0.27 annualised for SR ≈ 0.5, iid approximation) dwarfs the difference between neighbouring fine-grid values.
- *[2026-10-08]* **Owner confirmed (i) and (ii).**
- *[2026-12-22, S4.19 — S419-D2; owner confirmation C-1 at Owner Review 1]* **(i) superseded in part.**
  - S419-D2 explicitly supersedes the clause under which the raw risk model was the baseline EPO input and θ = 0.05 was sensitivity-only.
  - Binding:
    - no method-private initial shrinkage inside EPO;
    - the 0.05 baseline is applied at the risk-object construction layer, for raw sample conventional covariance and raw sample semicovariance;
    - EPO consumes the constructed object and does not apply the initial 0.05 again;
    - the unregularised configuration stays available as an explicitly identifiable research and reference control;
    - (ii), with its grid and selection authority, is unchanged;
    - already regularised or otherwise enhanced estimators receive no automatic second 0.05;
    - alternative estimator selection and admission stay under existing governance.
  - The rationale and evidence above remain the record of the 2026-10-08 decision: θ as a reparametrisation of w for simple EPO; pre-shrinking raised plain MVO's Sharpe by 0.014–0.027 and changed past-only EPO by +0.001/+0.004.
  - They agree with PBL Table 2 (p. 137) and Table 5 (p. 142): the initial 5% matters for MVO and low shrinkage and has almost no effect once correlations are shrunk heavily.
  - The engine-wide policy is settled and not reopened.
- **Options:**
  - (a) system-estimated by PBL's past-only rule (expanding window; maximum trailing Sharpe on a pre-registered grid, e.g. {0, 0.1, 0.25, 0.5, 0.75, 0.9, 1}; at least 15 years of history);
  - (b) a fixed w;
  - (c) sensitivity-only.
- **Recommendation:** (a), pre-registered at S7, with θ = 0.
- **Why:**
  - It is PBL's own procedure and is past-only, consistent with P12 and ADR-0027 D4.
  - A fixed w has no transferable value: PBL's best in-sample w varies by sample (Table 2), and our long-only test argues against a large w.

### S47-D3 — Anchor for PC-B7

*[2026-10-08]* **Owner decision: defer to S4.10, and remind the owner of this decision first when S4.10 starts.**
- **Recommendation:** defer to S4.10 (anchor and benchmark architecture), as planned.
- **Candidates:** 1/N (A1; PBL Equity 6), 1/σ (A3; PBL Equity 7), market cap (A2), `POL.benchmark`.

### S47-D4 — Robust mean–variance

*[2026-10-08]* **Owner decision: accepted as recommended** (option (a)).
- **Options:**
  - (a) G&I robust maximum Sharpe with factor-model uncertainty sets, calibrated by §5 at ω = 0.95;
  - (b) G&I robust minimum variance with a target return α;
  - (c) robust MV with an ellipsoidal set for expected returns only.
- **Recommendation:** (a).
- **Why:**
  - It parallels B1 and needs no target parameter.
  - It keeps B3 distinct from EPO; option (c) is EPO (PBL Prop. 2), so it would duplicate B7.
- **Dependency:** B3 needs a factor model and its regression statistics. Either the authoritative risk model for the problem is a factor model that exposes them (S10), or the factors are declared in B3's contract. Otherwise B3 is ineligible for that problem.

### S47-D5 — Resampled frontier

*[2026-10-08]* **Owner decision: accepted as recommended; the owner considers the patent not an obstacle.** IP check (D-2) evidence: the core patent US 6,003,018 ("Portfolio optimization by means of resampled efficient frontiers"; filed 1998-09-09, priority 1998-03-27, granted 1999-12-14) is listed by Google Patents as "Expired – Lifetime", anticipated expiration 2018-09-09 (Google's legal status is an assumption, not a legal conclusion). Related filings are outside B4 as specified: US 2004/0083150 (RE rebalancing; relevant only if S13 adopts RE-based rebalancing) and US 2012/0246095 (derivative overlays); the forecast-confidence level is not adopted. **D-2 closed for PC-B4 as specified.**
- **IP check (D-2):** before any implementation.
  - The book says RE optimisation is patented with an exclusive licensee, and the forecast-confidence level is patent pending.
  - Lead to check (not checked when written; *[2026-10-29, ADR-0028]* addressed by the IP check under S47-D5 above: Google Patents lists US 6,003,018 as expired, 2018-09-09, which is an assumption, not a legal conclusion): a US patent filed around 1998 would normally have expired by about 2018–2019.
- **Recommendation for the specification:**
  - T = the estimation-sample length;
  - K ≥ 1,000;
  - rank association;
  - seed recorded;
  - proposal = the maximum-Sharpe RE portfolio on the original inputs.

### S47-D6 — Cash/risky split (carried from S46-D1)

*[2026-10-08]* Owner asked for a more detailed explanation (given in the session, with a synthetic 5-asset illustration: fully invested mixes ranged 5.3–10.1% volatility; utility-MVO cash moved from −175% to +45% as γ went from 2 to 10).

*[2026-10-08]* **Owner decision: refined option (a), one engine-level risk target applied per method type:**
1. One risk target σ* and one leverage rule for every candidate, from the Policy Statement (risk target, `POL.leverage`, account permissions, borrowing rate).
   - *[2026-10-29, correction C-09; binds at G4 with B-46]* The Policy Statement holds no risk target. σ* is a derived model parameter (`DER.model_risk_parameters`, class D), set by calibration from the raw risk inputs (S2 O7; ADR-0010; RQ-02d, owned by S11); until then it enters S4 contracts as a typed input. L and the borrowing rate come from `POL.leverage`, account permissions and facts, as stated.
2. Return-based methods (B1, B2, B3, B4, B6/B7) reach σ* along their efficient frontier: without leverage, a riskier efficient mix rather than the tangency mix fully invested (Sharpe 1964 p. 433); with leverage, the borrowing segment of the three-segment frontier (S4.6).
3. Methods without expected returns (A1–A4, C-family) are scaled: exposure = min(σ*/σ(p), L); a mix below σ* at the leverage cap is reported by the CRO as under-target.
4. Exceptions: PC-A5 keeps its own exposure rule (the rule is the method); methods with absolute risk limits (CVaR limit, drawdown limit, tracking-error budget) apply σ* inside their optimisation.
5. After the CIO ensemble, the final portfolio is rescaled to σ*; the cash leg is placed per S46-D1 (S13).
Consequences accepted: an ANG adaptation (B-46, `S4_ANG_ADAPTATION.md`; binding by ADR at G4); PC-A5's distinctness tested at admission (ADR-0025), with portfolio-level timing at S13c; long/short mixes scaled on gross positions within margin and shorting permissions; S7 backtests apply the same rule.
- **Options:**
  - (a) one engine-level rule: each method proposes its risky portfolio, and one transparent rule sets the cash/risky split from the Policy Statement risk target, the leverage permission and the borrowing rate;
  - (b) each method sets its own split (through γ, δ or its own definition).
- **Recommendation:** (a).
- **Why:**
  - Tobin's separation (verified at S4.6).
  - Candidates are compared at equal risk.
  - The scale parameters γ and δ are calibration-dependent (RQ-02), so per-method cash shares would be artefacts.
  - ANG's own final portfolio missed its volatility band.
- **Consequences to accept with it:**
  1. Volatility targeting (PC-A5, S45-D1) is itself a split rule. Under (a) it either duplicates the engine rule (static target) or is a time-varying variant of it. Its distinctness is tested at admission (ADR-0025), and portfolio-level timing stays at S13c/T4.
  2. It is an adaptation of ANG, where cash is one of the asset classes. If accepted, it is recorded as an ANG adaptation (B-46) and in the S4.20 contracts.
  3. With borrowing permitted at a higher rate, the levered risky mix should switch to the borrowing tangency (S4.6 discussion).

### S47-D7 — Michaud patent family: closed; components enter as candidates (owner decision 2026-10-15)

*[2026-10-15]* **Owner decision:** the Michaud patents no longer restrict the engine, and the resampling components will be implemented. **D-2 is closed for the whole family**, not only for PC-B4 as specified in S47-D5.

**Evidence** (Google Patents, accessed 2026-10-15; Google's legal status is an assumption, not a legal conclusion):

| Document | Title | Priority / filing | Status |
|---|---|---|---|
| US 6,003,018 | Portfolio optimization by means of resampled efficient frontiers | Priority 1998-03-27; filed 1998-09-09 | Expired – Lifetime (2018-09-09) |
| US 6,928,418 | Portfolio rebalancing by means of resampled efficient frontiers (application US 2004/0083150) | Filed 2002-10-25 | Expired – Lifetime (anticipated 2022-11-23) |
| US 7,412,414 | Portfolio rebalancing by means of resampled efficient frontiers with forecast confidence level (continuation-in-part of 10/280,384) | Priority 2002-10-25; filed 2005-06-21 | Expired – Fee Related (adjusted expiration 2024-03-30) |
| US 7,624,060 | Portfolio optimization by means of meta-resampled efficient frontiers (divisional) | Priority 2002-10-25; filed 2008-07-25 | Expired – Fee Related (anticipated 2022-10-25) |
| US 2012/0116994 A1 | Dynamic portfolio monitoring (calibration of the need-to-trade threshold for datasets with common information) | Priority 2010-09-17; filed 2011-09-16 | Abandoned (application only; owner upload 2026-10-15) |
| US 2012/0246095 A1 | Resampled efficient frontiers for portfolios with derivative overlays | — | Abandoned |

The conclusion does not rest on fee status alone: every granted member claims 1998 or 2002 priority, so the 20-year maximum term from filing has passed in the US and Europe (`INFERENCE`; patent-term adjustment is already reflected in the 2024-03-30 date).

**Conditions (owner-accepted):**
1. **Generic names.** "Resampled frontier", "need-to-trade probability", "meta-resampling", "simulated sample length". New Frontier's trademarks (Resampled Efficiency™, Forecast Confidence™) are not used.
2. **Implementation from the published mathematics** (the book, the patent texts), never from New Frontier code or text.
3. **Components enter as candidates** (ADR-0025); none becomes a default here:

| Component | Placement | Status |
|---|---|---|
| Resampled frontier (PC-B4) | S4.7 | Specified (S47-D5); implementation no longer blocked |
| Simulated sample length different from the estimation sample (the book's "forecast confidence") | PC-B4 parameter | Excluded in S47-D5 on IP grounds only. Now a **sensitivity-only** parameter variant; the default stays T = estimation-sample length until S7 decides otherwise |
| Need-to-trade probability with meta-resampling (ch. 7) | S13b (RQ-44), for **signal-driven target changes** | Candidate. Discussion findings of 2026-10-15 (scratch, to be reproduced in `verification/` at S13b): on the book's data the 90% no-trade region spans a tracking error of roughly 4–6% a year, so as a drift rule it would leave large policy drifts untraded (a 20-point bond-to-equity drift scored 16%); successive estimation windows share data, which the abandoned monitoring application addresses by renormalising the probabilities |
| Per-asset 25th/75th percentile bands (Table 7.1, Exh. 7.2) | S8 display; S16 diagnostics | Display and diagnostics only. Used as triggers, at least one band is breached for almost every draw from the rule's own null distribution (multiple comparisons; discussion finding, to be reproduced) |
| Resampling dispersion of any method's weights, measured in Michaud's relative-variance metric (P − P₀)′Σ(P − P₀) | S7 / S12: candidate definition of ANG's "estimation robustness" dimension (ANG-09) | Candidate |

---

## 6. Verification (stage 7)

| Script | Reproduces / proves | Result |
|---|---|---|
| `s47_max_sharpe.py` | Constrained maximum Sharpe via homogenisation = direct maximisation (25 problems); unconstrained = closed form; infeasibility | PASS |
| `s47_epo_pbl.py` | PBL eqs. (5)–(22), Props. 1–3 (BL, MVO, reverse MVO, Tikhonov, Lavrentiev), Prop. 2 in both regimes (PBL-1), eq. (27) link to inverse volatility, constrained V1 KKT | PASS |
| `s47_black_litterman.py` | BL 1992 item 6 reverse optimisation; limits; the p. 35 full-confidence formula; BL-2; τ cancellation | PASS |
| `s47_robust_mv.py` | G&I eq. (15), Lemma 1, the F = κG closed form, robust minimum variance and maximum Sharpe, regression-set coverage | PASS |
| `s47_resampled_frontier.py` | Michaud Tables 5.1 and 6.1 (MV and RE), unbounded Sharpe, fn. 7, REF below MV, T limits | PASS (specification check, D-2) |

---

## 7. Handed forward

| To | Item |
|---|---|
| S4.8 / S4.9 | EPO with TSMOM/XSMOM signals (EQ-EPO-5); signal units |
| S4.10 | B7 anchor (S47-D3); BL's market anchor |
| S4.11 | EQ-MVO-4a and CdST 2006 for GMV; EPO's fully shrunk portfolio = inverse volatility (A3) |
| S4.13 | B3 needs a factor model with regression statistics; B4 re-estimates μ and Σ inside the method (a method-internal resampling, not a new risk model) |
| S4.15 / S9 | δ; CMA confidence → Ω (IDZ-1); BL equilibrium as CMA-3 kept distinct from PC-B2 |
| S4.16 | κ(Σ) and problem-portfolio diagnostics (EQ-MVO-5) |
| S4.20 | Failure codes; the split rule (S47-D6); the D-2 gate for B4 *[2026-10-15: closed for the family, S47-D7]* |
| S7 | The EPO w protocol (S47-D2); REF Monte Carlo error at the chosen K |
| S10 | Factor-model availability for B3 |

---

## 8. Ladder status after S4.7

| Method | Status |
|---|---|
| PC-B1 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) |
| PC-B2 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level); convention pending S47-D1 |
| PC-B3 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level); specification pending S47-D4 |
| PC-B4 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (specification check); implementation blocked by D-2 *[2026-10-15: no longer blocked; D-2 closed for the family (S47-D7)]* |
| PC-B6 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level); w protocol pending S47-D2 |
| PC-B7 | MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level); anchor pending S4.10 |

*[2026-12-22, S4.19 — S419-D4]* NOTATION RECONCILED is recorded in the S4.19 reconciliation record of `S4_EQUATION_REGISTER.md` (A.4), which is the authoritative method-status record for S4.19, for:
- PC-B1 … PC-B4, PC-B6 and PC-B7;
- the risk-basis configurations PC-B6 · SEMI and PC-B7 · SEMI. These are not roster items. Each is first at MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) under "Semicovariance risk basis" above.

PC-B5 is recorded in `S4_NON_TRADITIONAL.md` §8. The table above is unchanged, and no other rung is granted.

# S4.16 CRO diagnostic contract (`S4_CRO_CONTRACT.md`, draft 2026-12-07)

**Document status:** DRAFT · **Step status: S4.16 DONE 2026-12-07** (the owner's closure decision, on successful post-application verification; §20): the step's analytical-specification scope is complete. Decisions S416-D1 … D8; contract reviewed by the owner and corrected (C-1 … C-6) · **Governance status of this document:** DRAFT; at G4 **registered for S12, not approved** (S4_PLAN §K criterion 10, l. 564) · DONE does not establish production readiness, formal approval at G4, acceptance of ADR-0027 (which stays PROPOSED), method admission or certification, or tests of record; F-11, S414-OD-7, S4.2b and S4.15b stay open · nothing here is admitted, implemented, CERTIFIED or authorised for production.
**Basis:** S4_PLAN §G, S4.16 row (l. 471) and §0 row (l. 278); owner decisions S416-D1 … S416-D8 and the owner's contract review (2026-12-07; §20); the step hand-forwards listed in §12; sources at `fb16f49`.
**Feeds:** S4.17, S4.18, S4.20, S4.23, S12, S14; SYNC-4 (S8).
**Reference diagnostics:** `verification/s416_reference_diagnostics.py` (synthetic only; 54 checks PASS; §18). Not a test of record, and nothing here is CERTIFIED.

**Conventions.** Claim labels per 02 §A and ADR-0028. "Σ" is the problem's authoritative covariance object and "μₑ" S9's expected excess returns, each consumed by ID. Line numbers are at `fb16f49`. Abbreviations for files: AGENTIC `S4_AGENTIC_PC.md`; ANCHOR `S4_ANCHOR_BENCHMARK.md`; NONTRAD `S4_NON_TRADITIONAL.md`; REG `S4_EQUATION_REGISTER.md`; RISKDEP `S4_RISK_DEPENDENCIES.md`; STRUCT `S4_RISK_STRUCTURED.md`; SIGPC `S4_SIGNAL_PC_COMPATIBILITY.md`.

---

## 0. Status, scope and authority

### 0.1 What the contract is

It specifies, field by field, what every candidate exposes to the CRO, reviewers and the CIO:
- the CRO report (A.CRO_REPORT) and the candidate card (A.CARD), the R8 evidence object (B-36; ANG-24);
- the PC-E2 contrast report for the CIO (ESC-2);
- the deterministic total-portfolio evidence packet (Option D, owner decision 2026-10-24).

It specifies definitions, inputs, bases, applicability and status rules. It selects no estimator, threshold, numerical value, grouping algorithm or construction method.

### 0.2 Authority classes (S416-D1)

Every field carries one of three classes. A field with binding and proposed components carries both, component by component.

| Class | Meaning | Marked as |
|---|---|---|
| **Acc** | Established by an accepted ADR, a STABLE governing provision, an accepted step record or an owner decision outside ADR-0027 | the source |
| **OD** | Owner-decided provision recorded in ADR-0027: D3 r3 Option A, including point 5; D3.9; D4.4; D5.1's sixth field; D2.5 (S416-D1). D3.8 is read as part of the unchanged D3 r3 text (`INFERENCE`, S416-D6). Governs Track A specification under S42-D1 | the provision |
| **Ctg** | Rests only on a PROPOSED provision of ADR-0027 | `[contingent: ADR-0027 Dx.y]`, following the S4.13 precedent; reconciled at ADR-0027's G4 formal acceptance review |

- A requirement with an independent accepted source takes that source's authority (S416-D1): "an attractive backtest never makes a method admissible" is ADR-0025's (l. 41), not contingent.
- ADR-0027 is PROPOSED as a whole. OD provisions guide specification; they confer no implementation authority.
- Contingent fields are included to ease reconciliation, not to approve their implementation.

### 0.3 Binding rules every field obeys

| Rule | Source | Class |
|---|---|---|
| Diagnostics are computed in deterministic code; the CRO agent comments on them. The CRO is neutral and has no vote | 05 R3 (l. 11); B-11 (S4.2); ANG p. 10 | Acc |
| No LLM-produced number enters a calculation; agents interpret evidence and never compute, alter or re-normalise it | 05 R1 (l. 9), R8 (l. 51); ADR-0026 §8 point 6 (l. 169) | Acc |
| Every diagnostic is defined by formula and named accurately (e.g. "effective N" is the inverse HHI of weights, not Meucci's ENB) | ANG-11; V-6 (`S4_ANG_ADAPTATION.md` l. 82) | Acc |
| Numbers pass between deterministic steps by reference | I-1 (`S4_GITHUB_IMPL_REVIEW.md` l. 232) | Acc |
| A failed computation emits a typed failure record; a fallback is labelled as the fallback | I-2 (l. 233) | Acc |
| In-sample diagnostics are labelled in every CRO report | I-9 (l. 240) | Acc |
| The sensitivity report is reported, never used to select | ADR-0027 D3.5 (l. 81) | OD |
| An attractive backtest never makes a method admissible; backtest statistics are never admission evidence | ADR-0025 (l. 41); D4.2 (l. 98) `[contingent: ADR-0027 D4.2]` for its own wording | Acc |
| Hard constraints are deterministic predicates checked in code; agents cannot waive them | 05 R3 (l. 11); 07 §3 (l. 42) | Acc |
| Each consumer records which evidence it used and for what purpose | ADR-0026 §8 point 3 (l. 166) | Acc |

### 0.4 Governance boundaries

1. **Deterministic computation.** Every number in this contract is computed in code from inputs identified by ID (§2).
2. **No opportunistic parameter selection by agents.** Agents choose no diagnostic parameter, window, estimator, comparison object or threshold. Parameters are never tuned to win peer approval (ADR-0024 l. 27); PC agents never choose, test or switch estimators (ADR-0027 D3.4).
3. **Authoritative inputs stay unchanged by sensitivity analysis.** Alternative estimators produce sensitivity artefacts only; none replaces the authoritative Σ or μₑ (D3.9; S416-D6 C-2).
4. **What a field may and may not affect: four categories kept apart.**
   - **Informational sensitivity outputs** (the sensitivity line, §7.3; the materiality flag, §7.4) never determine selection. They change no eligibility, weights, estimator selection, CIO recommendation or approval status automatically (S416-D6). Any consequential use needs an explicit decision.
   - **D8(f)'s diagnostic grouping** (§11.2–§11.3) does not determine PC-E2's selected weights (S416-D5).
   - **Binding hard-constraint checks** (§5) keep their established eligibility and failure consequences (05 R3; 07 §3; 06; S4.20); soft-target misses keep 07 §3's recorded owner response. This contract neither weakens nor adds to them.
   - **Candidate-card evidence** (§1.1, §2.2) may inform review and deliberation under the existing governance framework (05 R8; ADR-0026 §8; S4.17, S12), with each consumer's use recorded. Backtest statistics in it are never admission evidence (ADR-0025).

   The duplicate grouping of §9.2 is not an informational output in this sense: through the centroid c it enters PC-E2's construction as AGENTIC D5 specifies (S416-D2, S416-D4).
5. **Analytical funding coefficients do not authorise trades** (S416-D7 C-3). Execution is governed by the approved decision (ADR-0026 §5).

---

## 1. Objects, scope of application and inputs

### 1.1 Objects

| Object | Content | Consumer | Authority |
|---|---|---|---|
| A.CRO_REPORT | Standardised risk report per candidate (§3–§10, §12) | Reviewers; CIO; memo | Acc (`S4_TAXONOMY.md` l. 91) |
| A.CARD | Candidate card: the R8 evidence object for review and vote; carries the A.CRO_REPORT fields with their R8 descriptors (§2.2), evaluation-basis labels, in-sample labelled (§6.2), the sensitivity line (§7.3) | Reviewers; CIO; Portfolio Map | Acc (B-36; l. 92); sensitivity line OD (D3.5); uncertainty `[contingent: ADR-0027 D4.1]` |
| Scoring composite | **Not** part of this contract: a separate object, specified at S12 | — | Acc (B-36; `ANG_ISSUES_REGISTER.md` l. 42) |
| PC-E2 contrast report | §11 | CIO | Acc (ESC-2) |
| Option D packet | §14 | CIO; memo | Acc (owner decision 2026-10-24) |

### 1.2 Scope of application

- **Candidates:** every valid A.PROPOSAL of a method in the run's deliberable set addressing a declared problem (05 R5), including revisions and compositions registered under S49-D5.
- **Excluded:** research candidates (PC-E1 outputs; AGENTIC D5, "never included") and research-lane constructions (S49-D5 condition 4). Research-lane shadow outputs appear only where §14 says so, labelled as such (REN-D5).
- **Failed methods** produce their I-2 failure record. Their fields carry "unavailable" with the method's failure code; they are never imputed (AGENTIC D5).

### 1.3 Inputs, consumed by ID

| Input | ID requirement | Authority |
|---|---|---|
| Problem | Universe × horizon × risk object (P-STRAT, P-SEC, P-SHORT) | OD (D3.1, l. 77); RISKDEP §1.3 |
| Authoritative risk objects | RO-1 … RO-8, as the problem has them (RISKDEP l. 80–87); A.RISK ID and version | OD (D3.1); Acc (S4.13 §8) |
| Expected excess returns | μₑ by ID, the same for every consumer of the problem in the run; derived views declared | OD (D3.9, l. 85) |
| Candidate output | A.PROPOSAL ID: risky mix w (1′w = 1, before the exposure rule) and final portfolio p (after it), with the exposure rule's ID | Acc (S47-D6; AGENTIC D6) |
| Policy Statement | Effective PS version; constraint objects; `POL.benchmark` | Acc (07; ADR-0014) |
| Run | Run ID; data and fact snapshot IDs | Acc (ADR-0026 §9) |

How IDs are assigned, bound once per problem and run, recorded and checked, and how a mismatch is reported: S4.20, S8 and 04 §1 (D3.9 [DEF]).

---

## 2. Identity, provenance and trace keys

### 2.1 Trace keys (Acc: ADR-0026 §9, l. 180)

Each A.CRO_REPORT and A.CARD records the keys that place it in the chain `CIO decision → proposals → methods/evidence (with consumer use) → data/fact snapshot → Effective PS → Declared PS`:
- run ID; problem ID; proposal ID and supersession chain; method ID, version and configuration;
- every consumed object ID (§1.3), including the risk object's A.RISK ID and version and μₑ's ID;
- the contract version and each field's formula ID (this document's section);
- a Decision Record for every report, including a no-report outcome (ADR-0026 §9 point 1).

### 2.2 Descriptor fields on every card value (R8)

Every card value is an evidence descriptor and declares:
- value or status (§4); method ID and version; comparison universe; timestamps; provenance; staleness (05 R8; schema RQ-34). Acc;
- its horizon, and its admitted interpretations per consumer role (ADR-0026 §8 point 2, l. 163). Acc;
- the consumer records which evidence it used and for what purpose (ADR-0026 §8 point 3, l. 166). This is the consumer's obligation, carried by S4.17.

**Sleeve-review output** (S4.2b dependency, S416-D1). A generic evidence slot references Decision Records (ADR-0026 §9). It does not replace any mandatory evidence requirement of an accepted provision. Requirements known so far that the slot carries: ADR-0026 §8.2 (horizon; admitted interpretations per role), §8.3 (consumer use and purpose), §9 trace keys, and the 05 R8 descriptor fields. Re-checked when S4.2b's review is complete; `S4_ACCOUNTABILITY.md` is DRAFT and is not relied on beyond this slot.

### 2.3 Binding check

Every consumed ID is compared with the problem's bound ID. A mismatch is a binding failure of the affected record, reported under the existing failure conventions (I-2), never a computed value (S416-D3 C-3). Mechanism: S4.20, S8.

---

## 3. Units and bases

### 3.1 Units (OD: D3.1; D5.1, l. 108; sixth field S42-D2)

Every risk-bearing field declares the six D5 fields: currency basis; hedging basis; horizon; arithmetic or geometric; nominal or real; total or excess return, with the reference rate for an excess return. Artefacts on different bases are never combined without a declared, versioned conversion `[contingent: ADR-0027 D5.2]` (l. 115). For CMA candidates the accepted invariant I-4 independently requires one declared basis.

- **No unapproved rescaling.** The CRO rescales no horizon. No square-root-of-time scaling is applied; the scaling question is retained at S10 (S416-D8 row 3).
- **The numéraire** is S5's (RQ-07). Until set, fields that need it are unavailable → S5.

### 3.2 Bases declared per field (SCH-1, adopted S416-D8 row 1)

| Declaration | Values |
|---|---|
| Portfolio basis | **Risky mix** w (D6: risky weights with 1′w = 1, before the exposure rule) or **final portfolio** p (after the exposure rule, cash explicit) |
| Exposure rule | EQ-SPLIT-1, PC-A5's own rule, or a method that carries σ* inside its optimisation (S416-D3 C-2). Identical risky mixes can carry different exposure and cash outside the common rule |
| Funding | Risky positions funded from numéraire cash (excess-return basis; S46-D1) unless a field states another funding |
| Aggregation | By asset; by asset class through look-through (R-7); by signal or size (R-7d) where §12 says so |
| Risk measure | Named, with its estimator object's ID |

**Final portfolio and risky mix** (`VERIFIED-DERIVATION`; reference check R-12): with Σ on excess returns and cash carrying no excess-return risk, a final portfolio p = e·w has σ(p) = e·σ(w).

### 3.3 Numerical conventions

Numerical-zero rules, tolerances, rounding and floating-point handling are S4.20's and S4.23's (S416-D3). This contract states mathematical conditions ("σ_ε = 0"); their operational form is S4.20's.

---

## 4. Result kinds and the no-zero rule

### 4.1 Four result kinds (S416-D7; S416-D3 C-3; S416-D6 C-1)

| Kind | Meaning | Example |
|---|---|---|
| **Valid** | A numerical result under the field's definition, including a true zero | Distance 0 between identical mixes; α = 0 for a reference asset funded by itself |
| **Unavailable** | A required input, reference or protocol is missing. Carries a reason and the established destination of the missing item | Security-level β (F-11 → S5, S10) |
| **Undefined** | The mathematical definition yields no value | AR = 0/0; the SCH-2 gap when μₑ′w = 0 |
| **Inapplicable** | The field does not apply to this candidate or method | Distance to base for a method with no base method |

- **None of the last three is encoded as zero**, and none is filled by a substitute: no unrelated covariance object, no historical statistic, no sleeve reference in place of `POL.benchmark` (S416-D7).
- **An unavailable status is not a contract omission.** Each one in this contract names its reason and an established destination (§16). A generic status without both is a defect of the contract.
- A **binding failure** (§2.3) and a method **failure** (I-2) are failure records, not result values.
- A valid unchanged result stays distinct from an unavailable or inapplicable calculation (S416-D6 C-1).
- Status names, reason codes and types: S4.20.

---

## 5. Policy Statement compliance and hard-constraint checks

| Field | Definition | Applies to | Authority |
|---|---|---|---|
| Hard-constraint result, per constraint object | The deterministic predicate of each Effective PS category-2 constraint (07 §3, l. 42) evaluated on the final portfolio p (and on trade lists where the constraint concerns trades): satisfied or violated, with the slack or violation in the constraint's own units, the constraint object ID and the Effective PS version | Every candidate | Acc (05 R3; 07 §3) |
| Soft-target result, per target | Category-3 target met or missed, with the miss in the target's units. A miss is flagged; it requires a recorded owner response in the investment-case report (07 §3, l. 43) | Every candidate with soft targets | Acc |
| Infeasible `POL.benchmark` | The Policy Statement conflict record of S410-D4 (declared → effective), by reference | Problems whose benchmark is infeasible | Acc (S410-D4, ANCHOR l. 180) |

- Agents cannot waive a hard constraint (05 R3). The consequence of a violation follows the existing eligibility and failure rules (06; S4.20); this contract creates none.
- Constraints that methods apply by declared post-processing are reported in §6.6.
- The exact check of the Policy Statement drawdown limit (CDD-3 form) is S13's and G4's (NONTRAD §7), not this contract's.

---

## 6. Standard risk metrics

ANG's list (p. 10: ex-ante and backtest volatility, VaR, maximum drawdown, concentration, factor tilts, IPS compliance; S4.1 DONE) with S4.3's additions (ES, effective N, tracking error; `S4_TAXONOMY.md` l. 59). Acc, with the classes marked.

### 6.1 Ex-ante volatility

- σ(w) = √(w′Σw) on the risky-mix basis and σ(p) on the final-portfolio basis, each labelled (§3.2).
- Applies to every candidate of a problem with an authoritative Σ. For P-SEC, unavailable until RO-2 is established (→ S10, RQ-14).

### 6.2 Backtest volatility and maximum drawdown

- Computed deterministically on point-in-time data under the S7 protocol (window, costs, universe), never chosen by an agent. Runtime scoring metrics are defined by S7 (I-9).
- **Evaluation basis declared.** Each statistic declares its actual evaluation basis under the S7 protocol (for example, in-sample on the estimation window, or out-of-sample). In-sample results are labelled in-sample in every report (I-9, Acc). An out-of-sample result is not labelled in-sample merely because it uses historical data. No protocol, window or basis is chosen here.
- **D4.1's wording** (`INFERENCE`). ADR-0027 D4 point 1 (PROPOSED, l. 94–97) reads "labelled in-sample" for runtime backtest statistics. The contract reads it as applying to statistics that are in-sample (C-2; reading approved by the owner 2026-12-07, §20); the reading is reconciled at ADR-0027's G4 formal acceptance review (§16), and ADR-0027 is not amended.
- **Shown with sampling uncertainty** `[contingent: ADR-0027 D4.1]` (split field, S416-D1).
- Never admission evidence (ADR-0025, Acc).
- **Status:** unavailable until the S7 protocol and S6 data exist (→ S7, P13; S6).

### 6.3 VaR and expected shortfall (SCH-3 reporting part, adopted S416-D8 row 3)

- **VaR is reported only together with ES.** Each declares its method, the confidence level β, the scenario or path object's ID, its location class (demeaned or μ-centred, S412-D6) and its return basis; horizon and currency come from §3.1.
- **ES = CVaR_β** in the Rockafellar–Uryasev definition, with the fractional atom at the VaR boundary; never the naive tail mean (RU-2, NONTRAD §6).
- **Object.** Computed on each authoritative scenario object the problem has (RO-4 demeaned; RO-5 μ-centred), each result labelled. No choice between the two is made here (Annex B, B-2).
- **Tail count.** q(1 − β) is reported. Below the minimum the field fails; the minimum is set at S10 / S4.20 (NONTRAD §2.3, l. 129–134).
- **Not specified:** parametric VaR from Σ under an assumed distribution (an estimator choice → S10); square-root-of-time scaling (→ S10, row 3).
- **Status:** unavailable where the problem has no established scenario object (→ S10, scenario generation; RISKDEP §8).

### 6.4 Concentration

- **Effective number of holdings = inverse HHI of the risky mix,** 1/Σᵢwᵢ². Named exactly so. It is not Meucci's ENB, which concerns correlation-aware diversification and needs a declared decomposition into bets (V-6; S416-D8 C-2).
- For long-short mixes the formula is still defined; it measures weight concentration only.
- Risk concentration is reported through the contributions in §6.5. ENB is not adopted at S4.16 (S416-D8 row 7).

### 6.5 Risk contributions (S4.11 report; SCH-1 and RON-1, adopted S416-D8 rows 1–2, with C-1)

**Volatility under Σ:**
- marginal contribution MCᵢ = ∂σ/∂wᵢ = (Σw)ᵢ/σ(w);
- component contribution RCᵢ = wᵢ·MCᵢ; Σᵢ RCᵢ = σ(w) (Euler, degree 1; check R-2a);
- share RCᵢ/σ(w) = wᵢ(Σw)ᵢ/(w′Σw) (R-2c).

**The Euler rule (S416-D8 C-1).**
- Euler's theorem holds for any differentiable R homogeneous of degree k: Σᵢ wᵢ ∂R/∂wᵢ = k·R(w).
- Conventional, unadjusted component contributions are used as an **additive decomposition** of the risk measure only where degree-one homogeneity and the applicable differentiability conditions hold.
- For variance (degree 2) the same unadjusted contributions sum to twice the variance (R-2b). They are not reported as a decomposition of variance. The shares above coincide with variance shares; no alternative variance-contribution convention is introduced.
- Marginal and component contributions are distinct fields.
- **Interpretation label:** contributions are local, valid at the reported weights.

**CVaR on a scenario object** (PC-D3's decomposition, NONTRAD l. 236; BCP eq. 5):
- Cᵢ = wᵢ·E[−rᵢ | portfolio loss in the tail], computed with the R&U tail weights (fractional atom included);
- the Cᵢ sum to CVaR_β (`VERIFIED-DERIVATION`: for fixed tail weights, CVaR is linear in w; check R-3b);
- they equal wᵢ ∂CVaR/∂wᵢ where CVaR is differentiable (R-3d). Where ties at the VaR boundary make it non-differentiable, the field is labelled "additive tail decomposition; marginal reading not applicable at this point".

**Declarations (SCH-1):** risk measure, basis, funding, aggregation and units, all from §3.2. Group contributions (asset class, sleeve) are sums of component contributions in the group.

### 6.6 Distance moved by post-processing (S411-D4)

For candidates whose Policy Statement bounds are applied by declared post-processing (the heuristics, S4.5; C2, C3, C5, S411-D4; ERC-CVaR bounds, S4.12a §7):
- d₁ and d_Σ (§9.1) between the method's raw and post-processed risky mixes;
- the defining property lost, named from the method record. Where the record states it numerically: ERC and ERC-CVaR report max |share − 1/N| after processing (check R-11b, with a stand-in bound rule).
- **Inapplicable** for methods with native constraint handling.
- The post-processing rule itself is S4.20's.

### 6.7 Tracking error against `POL.benchmark`

- TE = d_Σ(p, b) = √((p − b)′Σ(p − b)) on the final-portfolio basis, b = `POL.benchmark` inside the same problem (AC-2, AC-7).
- **Missing benchmark:** the missing-reference convention (`MISSING_REFERENCE`, NONTRAD l. 478).
- **P-SEC candidates against an asset-class benchmark:** unavailable (F-11 → S5, S10; S416-D7).

### 6.8 Factor tilts

- x = V₀′p, the final portfolio's exposures to the declared factors of the problem's authoritative factor model (RO-8: loadings V₀, by ID).
- **Status:** unavailable until RO-8 is established for the problem (→ S10, F-4).
- **Not this field:** the agent-facing factor-regression output (FF5 and the like) is DEFERRED by the owner (RQ-59, 2026-11-07) and is not part of this contract.

### 6.9 Diversification ratio (owner decision S419-D6, 2026-12-22)

*[2026-12-22, S4.19 — dated cross-reference. S4.16 is not reopened, its closure is not rewritten, and this contract's status is unchanged.]*
- **Historical record.** S4.16 did not carry the diversification ratio. The omission is recorded here, not rewritten.
- **Decision (S419-D6, option C).** Mathematical authority EQ-RS-3 (`S4_EQUATION_REGISTER.md`). Owner-approved for inclusion as a contextual CRO and candidate-card diagnostic, with deterministic computation under the authoritative conventional covariance object. Precise field binding, applicability and failure semantics to be specified at S4.20. No independent scoring weight, binding threshold, veto, admission criterion or implementation authority is granted.
- **Definition.** DR(w) = w′σ/√(w′Σw), with σ = √diag(Σ). Numerator and denominator come from the problem's one authoritative conventional covariance object, Σ (§1.3; ADR-0027 D3.1, owner-decided in a PROPOSED ADR). Where the estimator is the baseline sample covariance, Σ is the 0.05-regularised matrix of S419-D2.
  - It is not computed on:
    - an EPO optimisation matrix;
    - S⁻;
    - an independently selected estimator;
    - an LLM-generated number.
  - PC-B6, PC-B7 and their SEMI configurations are evaluated in this common conventional geometry.
- **Properties.**
  - DR ≥ 1 for nonnegative weights and σ(w) > 0. This is a mathematical bound, not a threshold.
  - DR(kw) = DR(w) for k > 0.
  - Under S419-D2, at fixed weights the numerator is unchanged and the denominator may change; the direction is not universal. A change in DR can therefore reflect the risk estimate rather than the portfolio.
- **Interpretation.** A covariance-implied diversification benefit, conditional on the risk model and composition. It is read alongside §6.1, §6.4, §6.5 and §6.8. It makes no claim of better expected performance, lower tail risk or out-of-sample robustness.
- **Authority (unchanged).**
  - Computed in deterministic code. The CRO is neutral, has no vote, and comments only (l. 41).
  - No ranking, threshold, veto, admission or scoring rule rests on it. DR(w_A) > DR(w_B) does not by itself mean A is preferred.
  - PC-C4 maximises DR, so automatic credit would favour it. Any quantitative scoring role is an S12 decision.
- **Applicability (baseline; the field is specified at S4.20).** Long-only risky portfolios with valid conventional risk inputs and σ(w) > 0.

  | Case | Treatment |
  |---|---|
  | All-cash | Not applicable (§4.1, Inapplicable) |
  | Zero volatility | Undefined (§4.1) |
  | Missing or invalid inputs | The existing conventions (§4.1; §2.3) |
  | Long–short | Separate specification |

  The §4.1 result kinds are reused. There is no silent zero, infinity, floor, substitute or fallback, and no Σ|wᵢ|σᵢ numerator.
- **Outstanding.**
  - The field specification goes to S4.20: the w/p binding and reporting convention, applicability, and failure semantics.
  - Implementation and verification go to S4.23/S4.24.
  - Verification reuses the EQ-RS-3 evidence.

---

## 7. Estimation sensitivity

### 7.1 Condition number κ(Σ) (EQ-MVO-E1, REG l. 346; S4.6 / S4.7 hand-forwards)

- κ = λ_max/λ_min of the matrix actually diagnosed, identified with the field. For the μ-dependent methods that consume a covariance object (B1, B2, B4, B6, B7, D4, E2, μ-consuming compositions) it is the problem's authoritative Σ. Where a method's record declares that it inverts a different matrix (B3's factor-implied Σ; a method-internal transformation declared under D3.3), κ is reported for that matrix, by its derivation, as well.
- It bounds error amplification of the unconstrained solution x = M⁻¹μ for the matrix M inverted: ‖δx‖/‖x‖ ≤ κ(M)·‖δμ‖/‖μ‖, attained (check R-6).
- κ of the authoritative Σ is reported once per problem and referenced by each applicable card. κ is unchanged by a common rescaling of the matrix; it depends on the declared bases (§3.1).
- **Singular Σ** (λ_min = 0 under S4.20's rule): undefined as a finite number; λ_min is reported.
- **Inapplicable** for μ-free methods and for μ-consuming methods that use scenarios instead of Σ (B5, D1 V1, D2).

### 7.2 Problem portfolios (EQ-MVO-5, REG l. 381)

For the same methods, with Λ = diag(σ) (every σᵢ > 0), Ω = Λ⁻¹ΣΛ⁻¹ the correlation matrix and Ω = PDP′:

**Intermediate quantities (computed, not reported).** The eigenvectors P; per component i, the candidate's exposure zᵢ = (P′Λw)ᵢ and the PC Sharpe ratio sᵢ = (P′Λ⁻¹μₑ)ᵢ/√Dᵢ (EQ-MVO-5). Each eigenvector is determined only up to sign, and within a repeated eigenvalue only up to an arbitrary rotation of the eigenspace. Per-component values are therefore not reporting fields.

**Reporting fields, per eigenspace** E_λ of Ω (each distinct eigenvalue λ, with Π_λ the orthogonal projector onto its eigenspace). Each is invariant to sign changes and to rotations within the eigenspace (checks R-5b, R-5c):
- the eigenvalue λ and its multiplicity;
- the variance share v_λ = Σ_{i∈E_λ} zᵢ²Dᵢ/(w′Σw) = λ‖Π_λΛw‖²/(w′Σw); the shares sum to 1 (R-5a);
- the **eigenspace Sharpe magnitude** S_λ = (Σ_{i∈E_λ} sᵢ²)^½ = ‖Π_λΛ⁻¹μₑ‖₂/√λ, for λ > 0: the largest Sharpe ratio of a portfolio within the eigenspace. It is nonnegative, and it is not the signed Sharpe ratio of the candidate's own exposure to the eigenspace;
- Σ_{i∈E_λ} zᵢsᵢ = (Λw)′Π_λ(Λ⁻¹μₑ)/√λ, the eigenspace sum of the per-component quantity zᵢsᵢ.

**Zero and repeated eigenvalues are different cases.**
- **Zero eigenvalue** (λ = 0): v_λ = 0 is a valid zero. S_λ and Σzᵢsᵢ divide by √λ and are **undefined**, not zero (R-5d).
- **Repeated eigenvalue:** the eigenspace quantities above are well defined; per-component values are not.
- Whether two computed eigenvalues are equal, or one is zero, is decided by S4.20's numerical rule; R-5 uses a declared fixture tolerance. Any further per-component reading, and the field types, go to S4.20.

**Use:** explains error amplification. The least important components get the largest leveraged bets on the noisiest Sharpe ratios (EQ-MVO-5).

### 7.3 Risk-model sensitivity line (OD: ADR-0027 D3.5, l. 81; S416-D6)

Per candidate: risk and weights under at least one alternative admissible estimator. Reported, never used to select.

| Field | Content |
|---|---|
| Alternative estimator | Its A.RISK ID and version. The sensitivity set is S10's (D3.8 [DEF], l. 84; RQ-14) |
| Comparison mode | **F:** weights held fixed, risk recomputed under the alternative. **R:** the applicable portfolio reconstructed under the alternative |
| Four declarations | Portfolio basis; risk-model basis; comparison mode; weight representation |
| Dependence classification (C-1) | Dependence is judged across the whole chain of construction and exposure. (i) No direct covariance dependence in building the risky mix: not enough on its own. (ii) Indirect dependence through derived quantities or exposure: weights may change and are reconstructed. (iii) Demonstrably no covariance dependence anywhere: unchanged weights may be recorded without rerunning |
| Substitution scope (C-2) | What was substituted and what held fixed. Quantities derived from the substituted object are recomputed. Holding μₑ fixed while substituting Σ is a covariance-only experiment, not a full end-to-end substitution (upstream beliefs can depend on Σ, e.g. through CMA-3) |
| Results | Mode F: σ and the §6 risk fields under the alternative. Mode R: the reconstructed risky mix and final portfolio, and their d₁ and d_Σ distances (under the authoritative Σ) from the authoritative ones |
| Status | Per alternative: valid; unavailable with a reason (including a reconstruction that cannot be performed) |

**Worked case (S416-D6 C-1; check R-9).** An equal-weight mix (0.5, 0.5) under authoritative volatility 10% and alternative 20%, with σ* = 10% and L = 1, gives exposures 1 and 0.5. Under Mode R the final risky weights change from (0.5, 0.5) to (0.25, 0.25), the difference held in cash.

**Boundary.** The authoritative risk and expected-return objects are unchanged. The alternative object is identified separately. Recomputed quantities and reconstructed weights are sensitivity artefacts and never replace an authoritative object. The actual recommendation does not depend on them. Upstream beliefs are not recomputed automatically, eligibility is not changed, and the deliberation is not rerun.

**Status now:** unavailable until S10 establishes the sensitivity set (→ S10, RQ-14).

### 7.4 Material change of the CIO recommendation (OD: D3.5; S416-D6)

A flag in the board memo (§14), not on candidate cards.
- **Three states:** material change detected; no material change detected; assessment unavailable, with a reason.
- **Coverage (C-3).** Per-alternative results are kept. An aggregate conclusion must respect the registered rule's coverage requirements; a failed reconstruction for a required alternative prevents "no material change detected" across the required set.
- **The rule** (measure, thresholds, required alternatives, aggregation, treatment of incomplete coverage) is registered under the applicable S7 protocol once S12 has defined how the recommendation is represented, and before the results it governs are produced. It is never calibrated after those results are seen.
- **Until then the flag is "unavailable".**
- **Informational only.** A material change in the measured risk of an unchanged recommendation is not, by that fact, a material change of the recommendation. No flag for risk breaches under the alternative model is added; existing compliance reporting stays.
- **Distinct from D1.4's materiality,** which concerns learning changes. The two never share a field.

### 7.5 Not in this contract

- The S414-D12 statistical-equivalence lead (retained at S9, S10/S11 then the owner, S13; S416-D8 row 18).
- EQ-H-1b, the critical estimation window (retained at S7 as a model-dependent research diagnostic; never an eligibility threshold, a general sample-size rule or evidence of out-of-sample superiority; S416-D8 row 19, C-3).
- Stale-price betas and crisis correlations (retained at S10; rows 13 and 14).

---

## 8. CMA use

### 8.1 Identity (OD: D3.9)

Per candidate:
- whether the method consumes μₑ (its method record; RISKDEP §3);
- μₑ's ID and the A.CMA it derives from, with the declared conversion to the investor's excess return (D5.5, OD; S42-D2);
- every derived view, declared as such (volatilities and correlations read from Σ; method-internal regularisation, D3.3).

No separately estimated μₑ or Σ replaces the authoritative one in the run.

### 8.2 Implicit expected-return belief per method (S4.11 hand-forward; STRUCT l. 56)

A method-level descriptor taken from the method record: the implied expected returns that make the method's portfolio the tangency portfolio (STRUCT l. 56). Each statement is a proportionality; as §8.3 shows, the tangency reading holds for a positive proportionality constant and under the record's conditions:
- GMV ⇔ equal expected returns;
- MDP ⇔ μ ∝ σ;
- ERC ⇔ constant correlation and equal Sharpe ratios;
- market capitalisation ⇔ μᵢ ∝ ρ_iB σᵢ (with EQ-H-2a);
- 1/N ⇔ μ ∝ Σ1 (EQ-H-1a).

Each statement keeps its conditions. For a method whose record states none, the field is inapplicable, and §8.3 applies to the candidate.

### 8.3 SCH-2: implied-return diagnostic, relative scale (S415-D3; method specified here)

**Definition** (from Sharpe's linear relation, EQ-H-2a, REG l. 138). For a risky mix w with w′Σw > 0 and μₑ′w ≠ 0:
- implied relative returns: βᵢ(w) = (Σw)ᵢ/(w′Σw), the betas of the assets on w;
- relative CMA returns: μₑᵢ/(μₑ′w);
- **gap** gᵢ(w) = μₑᵢ/(μₑ′w) − βᵢ(w).

**Properties** (`VERIFIED-DERIVATION`; checks R-4a–R-4i):
- **Proportionality.** g(w) = 0 exactly when μₑ = kΣw for a scalar k; then k = (μₑ′w)/(w′Σw), non-zero wherever g is defined. g = 0 establishes proportionality only.
- **The sign of k matters.** With Σ positive definite and 1′w = 1, k > 0 makes w the maximum-Sharpe (tangency) fully invested mix under μₑ and Σ, and k < 0 the minimum-Sharpe one (Cauchy–Schwarz; R-4i). Example: Σ = I₂, w = (0.5, 0.5), μₑ = (−0.5, −0.5) gives g = 0 with k = −1 and negative expected excess return (R-4g). A tangency reading also needs the unconstrained problem; constrained portfolios are labelled as below.
- w′g(w) = 0 for every w.
- g is invariant to any non-zero rescaling of μₑ, a sign change included, and to positive rescaling of Σ (R-4e, R-4h). The gap alone therefore cannot show the sign of k: **the sign of μₑ′w (the sign of k) is reported with the gap.** Only relative values and that sign are reported; no level is pinned.

**Rules (S415-D3; SCH-2):**
- Applies to every candidate, and to the current portfolio in the Option D packet (§14).
- **Constraint distortion is labelled.** Constrained portfolios have distorted implied returns. The field lists the binding constraints where the method reports them; otherwise it states "binding status unavailable". The multiplier decomposition is not part of this field (SCH-10, retained at S14 with S4.20; row 8).
- **Scenario-based methods** (B5, D1, D2, D3) are not mean–variance optimal by construction. Their gap is labelled "mean–variance reverse optimisation under Σ".
- **Never a μ input.** Implied returns reach μ only through a governed CMA (CMA-3); the diagnostic is distinct from CMA-3.
- **Status:** undefined when w′Σw = 0 or μₑ′w = 0 (R-4f).

**EQ-H-1a** (S4.5 hand-forward; REG l. 91). On PC-A1's card, the distance of the CMAs from the 1/N optimality condition μ = kΣ1 is g(1/N), with the sign of k. g(1/N) = 0 exactly when μₑ = kΣ1 for some k (R-4d); 1/N is then the tangency portfolio only if k > 0, under the conditions above. Its basis is declared as in §6.2 (S4.5's hand-forward: labelled, I-9).

### 8.4 Transfer coefficient (EQ-TC-1, REG l. 605; S4.9 hand-forward)

- TC = ρ_PQ, the correlation of the residual returns of the candidate P and the unconstrained optimal paper portfolio Q for the same forecast input, under Σ (RO-1), as the register defines it.
- Residuals are taken against `POL.benchmark` inside the same problem.
- **Applies** to μ-consuming candidates and compositions. Inapplicable for μ-free methods; unavailable with `MISSING_REFERENCE` without a benchmark.
- A construction diagnostic only; never an admission criterion (ADR-0025). Its ex-post use is S17's.

---

## 9. Distance to other proposals and duplicate grouping

### 9.1 Reporting metrics (S416-D3)

- **Tracking-error distance** d_Σ(w₁, w₂) = √((w₁ − w₂)′Σ(w₁ − w₂)), under the problem's authoritative Σ by ID.
- **Weight distance** d₁(w₁, w₂) = Σᵢ |w₁ᵢ − w₂ᵢ|. ½d₁ is the theoretical one-way turnover between compatible, equally funded target risky mixes (check R-1c). For long-short mixes it is measured on the declared normalised risky-mix capital basis. It is never an executable trade estimate.
- **Basis:** D6 risky mixes, before the exposure rule. Exposure differences lie outside these fields (S416-D3 C-2).
- **Per field:** metric ID and version; problem ID; Σ's ID and whether a projection was applied (d_Σ); horizon and units (d_Σ); the basis label.
- **Range:** d₁ ∈ [0, 2] for long-only mixes, with no finite bound for long-short mixes.
- **d₁ needs no Σ.** The common-object binding governs whether the comparison record is valid; Σ is not an input to the L1 calculation.

**Metric versus pseudometric (C-1).**
- On the fully invested set, d_Σ is a metric if null(Σ) ∩ 1^⊥ = {0}, even for singular Σ (check R-1e).
- Otherwise distinct mixes can have zero distance (R-1f).
- Zero tracking-error distance does not in general establish identity. **Exact identity is tested on the recorded weights.**

**Comparability.** Same problem and run; compatible universe instance and allocation unit; identifiers aligned in canonical form; the same authoritative Σ by ID; compatible horizon and return conventions; no implicit reconciliation. A reconciliation-ID field is reserved; a future declared reconciliation authorises no unrelated Σ or silent alignment.

These are reporting metrics, not the grouping metric. Statistical distance is not a field (row 9 and 11, retained at S414-OD-7).

### 9.2 Fields (S416-D2)

| Field | Content | Status cases (C-3) |
|---|---|---|
| Pairwise distances | d_Σ and d₁ for each comparable pair in the problem and run | Incomparable pair: no valid distance |
| Distance to base | For compositions (S49-D5), to their base method's proposal | No base method: inapplicable. Base output missing: unavailable |
| Nearest neighbour | Minimum over other comparable eligible proposals, under each metric | No other comparable proposal: unavailable |
| Exact-identity flags | Equality of the recorded weight vectors | — |
| Group membership; duplicate flag | Co-membership under the declared grouping rule. **Interim rule: exact identity**, the same for the reviewer-facing flag and PC-E2's centroid | — |
| Grouping rule identity and version | Exact identity until S414-OD-7 | — |
| **Reserved** | τ; τ's ADR-0024 §3 class; group diameter; chaining | Filled when S414-OD-7 specifies them |

**What the flag means (C-2).** Membership under a declared rule, not pairwise economic equivalence. Under single linkage, d(A, B) = d(B, C) = 0.75τ and d(A, C) = 1.5τ put A and C in one group. The diameter and chaining fields expose this.

**Accepted interim limitation.** Near-duplicate compositions may show distances without a near-duplicate flag until the grouping rule and threshold configuration are established. Passing the exact-identity fixture verifies exact-duplicate flagging only.

### 9.3 What the contract records about τ (S416-D4)

- **Four roles kept apart:** τ in the reviewer-facing flag; τ in PC-E2's centroid; τ's possible influence on construction, through c and PC-E2's objective; what grouping then means for review, voting and ensemble construction (S12).
- **The provision:**

  > No authority class is inferred from τ being a threshold, from its effect on outputs or from its discontinuity; S414-OD-7 states τ's ADR-0024 §3 class and whether it is a 07 §3 category-6 default, with reasons.

- The piecewise-constant argument keeps its `INFERENCE` label and its stated assumption (a rule that uses τ only through comparisons of distances with τ).
- A production threshold that enters PC-E2's construction cannot be sensitivity-only. Other values may be examined in diagnostic sensitivity analyses under the applicable protocol.
- No general mapping between ADR-0024 §3 classes and 07 §3 categories is inferred.

**Sequencing.** S4.16 records τ's function and reserves fields. S414-OD-7 (before S4.23 and before S12 needs it) fixes the grouping mechanism, metric, threshold specification and class. S4.23 verifies the exact and τ cases with declared fixture parameters (T-18). S7 calibrates and evaluates empirically. S12 specifies deliberation consequences. A fixture parameter is not a production default.

---

## 10. Funding report (S412-D4; S416-D7)

### 10.1 The report against `POL.benchmark` (mandatory on every candidate card)

Per asset i of the candidate, against the funding set R = the assets of `POL.benchmark` inside the same problem (NONTRAD l. 472):
- **β_i:** ABD's constrained minimum-variance funding regression, minimise Var(rᵢ − β′r_R) subject to 1′β = 1, from Σ;
- **σ²_ε,i and σ_ε,i:** the minimum residual variance of that regression, min over 1′β = 1 of Σᵢᵢ − 2β′Σ_Rᵢ + β′Σ_RRβ, and its square root. It is the value at any minimiser and is unique even when β is not (§10.3);
- **α_i = μₑᵢ − β′μₑ,R**, from S9's μₑ;
- **AR_i = α_i/σ_ε,i**, the unsquared appraisal ratio. It is not active return.
- **The funding set is stated.**

Quantities are per asset. No candidate-level weighted average of AR, β or α is introduced.

### 10.2 Availability, field by field

| Field | P-STRAT candidate (benchmark in the same problem) | P-SEC candidate against an asset-class `POL.benchmark` |
|---|---|---|
| Funding set | Valid | Valid where `POL.benchmark` is established; else `MISSING_REFERENCE` |
| β | Valid when the minimiser is unique. Otherwise unavailable: non-unique funding coefficients, with no selection convention yet (→ S4.20, §10.3) | Unavailable: F-11 (→ S5, S10) |
| Minimum residual variance σ²_ε; residual volatility σ_ε | Valid, including a true zero. A non-unique β does not make them undefined: the minimum residual variance is unique, and so is its square root; neither needs a selection convention. The numerical procedure for a singular reference block is S4.20's, as for every field (§3.3) | Unavailable: F-11 (→ S5, S10) |
| α | Valid when β is unique, or when α is the same at every minimiser (§10.3). Otherwise unavailable: α depends on the unselected β (→ S4.20) | Unavailable: F-11, and P-SEC basis, horizon and currency (→ S5, S10) |
| AR | Undefined where σ_ε = 0 (whatever α is). Otherwise valid where α is valid, and unavailable with α's reason where α is unavailable | Unavailable: as α |

**No substitutes:** no unrelated covariance object, no historical regression, no sleeve reference in place of the benchmark.

### 10.3 Degenerate cases (C-1)

- **A reference asset funded by itself:** β = eᵢ, α = 0 and σ_ε = 0 are valid; **AR = 0/0 is undefined, not zero** (check R-7d).
- **σ_ε = 0 with α ≠ 0:** AR undefined. No floor, no substituted denominator, no fabricated finite value.
- **Uniqueness** (`VERIFIED-DERIVATION`): the minimiser is unique exactly when null(Σ_RR) ∩ 1^⊥ = {0}. Otherwise the minimisers form an affine set, the minimum residual variance is unique, and α varies along the set unless μ_R′d = 0 for every d in null(Σ_RR) ∩ 1^⊥ (R-7f, R-7g).
- **Routed to S4.20, verified at S4.23:** the undefined-AR status, the singular-reference case, and a uniqueness or selection convention for β, with PC-D4's failure codes (NONTRAD §9.7). Until then, field by field (§10.2): a non-unique β is unavailable; the minimum residual variance and volatility stay valid; α is valid only where it is the same at every minimiser, otherwise unavailable; AR is undefined where σ_ε = 0 and otherwise follows α (checks R-7f–R-7h). **No pseudoinverse, regularisation, denominator floor or tie rule is introduced.**
- **Single reference asset:** 1′β = 1 forces β = 1 (R-7e). This differs from the general multi-asset regression.

### 10.4 Reserved within-sleeve fields (conditional diagnostic)

- Separately labelled fields for funding against a declared sleeve reference. Filled only once the reference, the funding construction and the required numerical inputs are legitimately established; until then unavailable (→ S5, S10, S11).
- They do not replace the `POL.benchmark` report and establish no mandatory sleeve benchmark.
- **A composite reference is not funding over its constituents (C-2).** With one composite reference, β = 1 is imposed by the constraint, not an estimated beta; a regression over constituent funding assets need not give the same β, σ_ε, α or AR. Neither construction is chosen here. A composite built from RO-2 weights is not a new risk object.

### 10.5 Boundaries

- **Three funding notions kept apart (C-3):** the reference-asset funding set of S412-D4; the host-class funding structure of a long-only sleeve; the implementation funding of an approved decision. Different funding sets *can* give different alphas. **The analytical coefficients do not authorise trades.** No implementation-funding report is introduced.
- **Benchmark roles:** anchor, comparison benchmark and funding reference are different roles. A default market-capitalisation anchor, or its 1/N fallback, does not become a funding reference. No sleeve reference is declared here.
- **Historical data:** compatible historical series may support realised comparisons (S7, S14, S16). They never populate fields specified on Σ and μₑ. No historical-statistics field is approved.

### 10.6 Reconciliation

The S4.13 row for this report (RISKDEP l. 146) keeps its markers, including `[unresolved → S4.16]` and the F-11 hand-forward. A dated annotation records that the reporting contract is specified here while the numerical dependency remains open (reconciliation package §2). F-11 is not represented as resolved.

---

## 11. PC-E2: contrast report and solver diagnostics

### 11.1 Contrast report for the CIO (ESC-2; AGENTIC l. 899; report contents here, CIO protocol at S12)

Shown, never imposed as a constraint (AGENTIC 6.5). PC-E2 stays a weight candidate.

| Field | Definition |
|---|---|
| f | f(w) = (w − c)′Σ(w − c) (AGENTIC 6.2, l. 117), with c the centroid of the eligible proposal groups (D5, l. 273) |
| Assets driving the distance | The active weights wᵢ − cᵢ, and the Euler component contributions of d_Σ(w, c) = √f in the active weights: (wᵢ − cᵢ)(Σ(w − c))ᵢ/√f, which sum to √f (degree 1; check R-8c). Local reading. Undefined when f = 0 |
| Sharpe ratio relative to the floor | Reported as components: SR(w) before scaling; the floor value s; D4's level and the level's SR_max value (ŜR at level 1, the range at level 2, the interval at level 3); k. Two labelled differences: SR_max estimate − SR(w), and SR(w) − s. Neither difference is called a bound (Annex B, B-5) |
| The 6.5 blend diagnostic | For p(α) = (1 − α)p₀ + αw: a = p₀′Σ(w − p₀), b = (w − p₀)′Σ(w − p₀); the best variance reduction over α ∈ [0, 1] is 0 if a ≥ 0 or b = 0, a²/b if 0 < −a/b ≤ 1, σ²(p₀) − σ²(w) if −a/b > 1 (check R-8a). With p₀ = c, b = f(w) (R-8b). f does not determine the sign of a |
| D7 scaling lines | r_f with source and basis; r_b with source (tax basis OPEN, S13); L, σ*, σ(w), e, under-target flag; whether leverage is used, the drag, the post-financing Sharpe ratio; the statement that the floor is not re-imposed (AGENTIC D7) |
| The CRO report | PC-E2's A.CRO_REPORT, by reference |

**Status.** PC-E2 is not admissible until k is set (S414-D3; S414-OD-6). Until then the report exists only for fixture runs. Its economic case remains unproven until S7's pre-registered comparison.

### 11.2 Solver diagnostics (D8(f), AGENTIC l. 362–365)

Reported as diagnostics only: starts by outcome; distinct stationary points; how many starts reached the best value; the Euclidean spread within each group; and the record's own status field for the D8(h)–(i) procedures (l. 365).

### 11.3 ε_Σ, the Σ-distance tolerance of D8(f) (S416-D5)

- **Form:** d_Σ(w₁, w₂) ≤ ε_Σ·√v_s, ε_Σ dimensionless, with v_s the recorded variance scale (AGENTIC l. 121). Justified by D8's relative-tolerance convention; no new reference scale is computed.
- **Both D8(f) tests are kept:** objective-value proximity under ε_dup·v_s and Σ-distance proximity under ε_Σ·√v_s. |√f₁ − √f₂| ≤ d_Σ(w₁, w₂), so neither test implies the other. The wording reads most naturally as conjunctive; the exact combination is confirmed downstream.
- **Limitations kept:** v_s is a recorded number, not necessarily v_min; a positive tolerance can merge distinct portfolios; ε_Σ does not guarantee recovery of the true number of stationary points or flat families; equal ε values do not make the two tests equally strict (equicorrelation multiplier √(1/N + ρ/(1 − ρ)), assuming v_s = v_min).
- **Architectural qualification:**

  > D8(f)'s diagnostic grouping does not determine the selected PC-E2 weights. D8(l)'s operational tie and flat-family criteria must be separately specified and verified. Any proposed use of D8(f)'s grouping or its diagnostic tolerances in solution selection requires an explicit owner-approved methodological decision and reassessment of their authority and verification requirements.

- **Class:** ADR-0024 §3 `fixed` for the declared diagnostic parameter; 07 §3 category 6, by its numerical function. `fixed` governs how the value is established and changed; it does not prevent an authorised, version-controlled update. Reassessed if any consequential use is ever introduced.
- **Value:** `OPEN`. The scratch setting ε_Σ := ε_dup is a fixture parameter only. Destination: with the category-6 defaults (AGENTIC l. 879); S4.20 names it, S4.23 declares fixture parameters.
- **Routing:** D8(l) (ties, flat families, minimum norm, lexicographic selection, canonical order) and D8(f) (combination of tests, pair-to-group rule, count interpretation, spread) are specified at S4.20 and verified at S4.23, separately. Independence of the selected weights from D8(f) is a requirement, verified at S4.23, not represented as verified.

---

## 12. Family-specific card lines (step hand-forwards)

Every accepted hand-forward naming S4.16, and where this contract carries it.

| Step | Hand-forward (record) | Applies to | Here |
|---|---|---|---|
| S4.5 | EQ-H-1a and EQ-H-4a as in-sample diagnostics, labelled (`S4_HEURISTICS.md` l. 340) | A1; A5 | §8.3; §12.1 |
| S4.6 | κ(Σ) for μ-dependent methods (`S4_MVO_FOUNDATION.md` l. 168) | μ-dependent methods consuming Σ | §7.1 |
| S4.7 | κ(Σ) and problem portfolios, EQ-MVO-5 (`S4_MVO_FAMILY.md` l. 420) | As above | §7.1–§7.2 |
| S4.9 | EQ-TC-1; R-7d look-through exposures; duplicate detection for compositions near their base (SIGPC l. 264) | μ-consuming candidates; every candidate; compositions | §8.4; §12.2; §9.2 |
| S4.10 | IR with total risk and beta; anchor-feasibility and projection gaps (ANCHOR l. 199) | Benchmark-relative and anchored candidates | §12.3–§12.4 |
| S4.11 | Implicit belief per method; distance moved by post-processing; risk-contribution report (STRUCT l. 173) | As stated there | §8.2; §6.6; §6.5 |
| S4.12a | Tail count; VaR and CVaR; γ_min; deviation of %Cᵢ from 1/N; MAR; normal-limit twin (NONTRAD l. 391) | D1, D2, D3, B5 | §6.3; §12.5 |
| S4.12b | Funding report on every card (NONTRAD l. 530) | Every candidate | §10 |
| S4.13 | Inputs by ID; sensitivity line; security-level funding report; Option D packet; Renshaw diagnostics (RISKDEP l. 288) | — | §1.3; §7.3; §10; §14 |
| S4.14 | PC-E2 contrast report; τ and the metric; ε_Σ (AGENTIC l. 281, 893, 899) | PC-E2 | §11; §9 |
| S4.15 | SCH-2 (`S4_UPSTREAM_INVENTORY.md` l. 103) | Every candidate; current portfolio | §8.3 |

### 12.1 EQ-H-4a for PC-A5 (REG l. 239)

- From the regression f^σ = α + βf + ε of the volatility-managed portfolio on its unmanaged base: α, σ_ε, the appraisal ratio α/σ_ε, and SR_new = √(SR²_old + (α/σ_ε)²).
- A time-series statistic on realised returns, never a selection rule. Its evaluation basis is declared as in §6.2; estimated in sample, as S4.5's hand-forward describes it, it is **labelled in-sample** (I-9).
- **Status:** unavailable until the S7 protocol fixes the window and S6 the data (→ S7, S6).

### 12.2 Look-through exposures (R-7d, SIGPC l. 133)

- The final portfolio's exposure by asset class (look-through of sleeve holdings, R-7), by signal (active exposure (w − b)′z to each signal score) and by size (exposure to the declared size descriptor).
- The contract predicate is S4.20's.
- **Status:** unavailable until point-in-time sleeve holdings (→ S6, F-5) and the descriptors exist.

### 12.3 Information ratio with total risk and beta (S410-D6; ANCHOR l. 134)

- For benchmark-relative candidates, against their declared benchmark b:
  - IR = (p − b)′μₑ/d_Σ(p, b);
  - total risk σ(p);
  - β = p′Σb/(b′Σb).
- **IR is never shown alone** (Roll; Jorion).
- **Inapplicable** for candidates without a benchmark-relative objective or constraint.

### 12.4 Anchor feasibility and projection gap (AC-4; S410-D4)

For anchored candidates (PC-B7; any configuration declaring an anchor, including EQ-MAP-5's anchor):
- the anchor rule's ID (AC-1);
- the feasibility status: feasible; household-level, with EQ-FEAS-1's result; or projected by rule (ii), with ineligible weight moved to cash;
- the risk gap σ(a_projected) − σ(a), both in the problem's Σ (check R-13).

Unavailable where the original anchor's assets lie outside the problem's authoritative object. Never silent (AC-4).

### 12.5 Scenario and downside lines (S4.12a)

| Field | Definition | Applies to |
|---|---|---|
| Tail count | q(1 − β) for the method's own scenario object (β = 0.95 for D1 and D3, S412-D1, S412-D3) | D1, D3 |
| VaR and CVaR | §6.3, on the method's own object | D1, D3; B5 and D2 where they have a scenario object |
| γ_min | min over the feasible set of MaxDD on the path object (RO-6), reported with `INFEASIBLE_DRAWDOWN_LIMIT` and, when feasible, the margin γ − γ_min (NONTRAD l. 206) | D2 |
| Deviation of %Cᵢ from 1/N | max \|%Cᵢ − 1/N\| with %Cᵢ = Cᵢ/CVaR (§6.5) | D3 |
| MAR | c, the cash rate per period, with the return basis declared (S412-D5) | B5 |
| Normal-limit twin | The twin method's ID (D1 V0 → GMV; D3 → ERC; B5 → maximum Sharpe; NONTRAD §2.2), and d₁ and d_Σ between the candidate and the twin's proposal in the same run (Annex B, B-6). A diagnostic comparison, not evidence that the theoretical equivalence holds empirically. Twin not in the run: unavailable | D1 V0, D3, B5 |

---

## 13. Interim-risk-limit fields (ADR-0026 §5 point 1, l. 85; Acc)

The approved portfolio decision fixes, and the contract carries by reference to its Decision Record:
- target w* (version); the rebalancing rule (version); the permitted implementation window;
- **the maximum interim deviation**, with the deviation measure it is stated in;
- the urgency class; the escalation triggers; the admitted timing-evidence method(s), if any; the default action while escalated.

- **Not assigned here:** who proposes or sets these values (S4.18 / S4.20, with S4.2b's review; S416-D1).
- **Not done here:** evaluating interim deviation during implementation. That is the deterministic rebalancing determination (ADR-0026 §5 point 2), with value conventions at S13 (RQ-53). Where the declared measure is d₁ or d_Σ, §9.1's definitions apply.

---

## 14. Option D total-portfolio packet (owner decision 2026-10-24; RISKDEP §8)

The contract and the funding report applied to the CIO's final ensemble and to the current holdings. Reads RO-1 and RO-2. Deterministic.

| Part | Content | Status now |
|---|---|---|
| Final ensemble | §5–§10 on the ensemble's final portfolio | Valid for a P-STRAT ensemble once its inputs exist. A mixed asset-class and security portfolio: joint risk fields unavailable (F-11 → S5, S10) |
| Current holdings | §5–§10 and SCH-2 (§8.3) on the holdings mapped to the problem's universe | Unavailable until point-in-time holdings and look-through exist (→ S6; R-7) |
| Materiality flag | §7.4, in the board memo | Unavailable until the rule is registered (→ S7 after S12) |
| Renshaw diversification diagnostics (REN-D1 … D7; `S4_SCORING_RENSHAW_ANG.md` l. 200) | (i) Factor-portfolio correlations: ex ante, a_j′Σa_k/√(a_j′Σa_j · a_k′Σa_k) for the factor portfolios' active weights a_j under RO-2; realised, from factor-portfolio returns, labelled historical, with its evaluation basis declared (§6.2). (ii) Nominal against effective exposures: the composite's nominal factor weights against its active exposures (w − b)′z_j (P-R2). (iii) Effective number of factors: the inverse HHI of the composite's factor weights, 1/Σv_j² (P-R6: 3.6 static; check R-14b). Not Meucci's ENB. (iv) Leave-one-out, **provisional specification** (a research lead, not a source-derived definition; Annex B, B-8): each factor portfolio's correlation with the composite of the other factors | (iii) valid from the weights. (i) ex ante, (ii) and (iv): unavailable until RO-2 (→ S10, F-4, F-12). (i) realised: unavailable until the factor portfolios have history (prospective, REN-D1) and S7's window |
| Renshaw timing monitoring | Monitoring of the timing tilts (the shadow-logged doublings and halvings, REN-D5) against the null band. The record names "tilt frequency"; the null model, the monitored statistic and its calibration are unresolved (Annex B, B-8) | Research lane, shadow mode, no effect on production. Unavailable until the applicable downstream specification sets the null model, statistic and calibration (S7 null calibration, S4_PLAN l. 88) |

**Kept out:** market-similarity diagnostics (distances to past months, analogues), Q-2, and the other similarity questions Q-1, Q-3, Q-4. They remain separate and open; none is a field of this packet.

---

## 15. Learning hooks

- Each CRO flag and status record carries the IDs of its inputs (§2.1), so it can be captured as a learning object from the first run (S4.3; DR-2).
- **CRO flags as learning objects:** `[contingent: ADR-0027 D1.1]` (l. 37).
- D1.4's materiality (learning changes) is distinct from §7.4's (S416-D6).

---

## 16. Deferred decisions and dependencies

| Item | Destination | Record |
|---|---|---|
| Economic duplicate grouping: algorithm, representative, weighting, grouping metric, τ and its class | S414-OD-7, before S4.23 and before S12 needs it; S4.23 (T-18); S7 calibration; S12 consequences | S416-D2; S416-D4 |
| ε_Σ value | Category-6 defaults; S4.20 names it; S4.23 fixture parameters | S416-D5 |
| D8(f) grouping and D8(l) tie criteria | S4.20 (specification), S4.23 (verification), separately | S416-D5 |
| F-11 (joint or hierarchical risk for mixed portfolios) and the security-level funding fields | S5, S10 | S416-D7; RISKDEP §8 |
| Undefined AR, singular reference block, β uniqueness convention | S4.20; S4.23 | S416-D7 C-1 |
| Materiality rule: registration; empirical thresholds | S7 after S12; S17 | S416-D6 |
| Sensitivity set; estimators; scenario and path generation; tail-count minimum; factor-model form | S10 (RQ-14); S4.20 | D3.8; RISKDEP §8 |
| S7 protocol for backtest statistics and their uncertainty | S7 (P13) | I-9; D4.1 (Ctg) |
| Within-sleeve funding fields | Reference and funding specification: S5, S10, S11 | S416-D7 |
| Numéraire; P-SEC basis, horizon and currency; universe instances | S5 (RQ-07); S10 | D5.4; RISKDEP §8 |
| Point-in-time holdings; factor-portfolio history | S6 | RISKDEP §8; REN-D1 |
| Typed fields, status names, reason codes, numerical-zero rules, canonical ordering, post-processing rule | S4.20 | S416-D3, D5, D7; S411-D4 |
| PC-E2's k | Owner or an ADR (S414-OD-6) | S414-D3 |
| Interim-limit values and who sets them; mandate fields | S4.18 / S4.20, with S4.2b | S416-D1 |
| Sleeve-review evidence slot contents | Re-checked after S4.2b's review | S416-D1 |
| Scoring composite; CIO use of the contrast report; RQ-16 | S12 | B-36; ESC-2 |
| Report presentation | S14 | — |
| Evidence-packet storage and run structure | S8 (SYNC-4) | S4_PLAN l. 493 |
| Retained D-8 leads (not mandatory methodology; each subject to source verification, admission requirements and later decisions) | Row 3 scaling, 4, 13, 14 → S10; 8 → S14 with S4.20; 9, 10, 11 (statistical part) → S414-OD-7; 11 (no-trade test) → S13; 12 (universe rule) → S5; 15 → S4.17 with S4.20; 16 → S14 with S9; 18 → S9, S10/S11 then the owner, S13; 19 → S7 | S416-D8 |
| Reading of ADR-0027 D4 point 1's "labelled in-sample" as applying to in-sample statistics (§6.2) | ADR-0027's G4 formal acceptance review | Owner, 2026-12-07 (C-2; §20) |
| Eigenvalue tie and zero rule for the EQ-MVO-5 eigenspace fields; further per-component readings | S4.20 | Owner, 2026-12-07 (C-4; §20) |
| Renshaw leave-one-out definition (provisional); null model, monitored statistic and calibration of the timing monitoring | Field specification S4.20; null calibration S7 | REN-D5; owner, 2026-12-07 (C-6; §20) |
| Agent-facing factor-regression output | DEFERRED (owner, 2026-11-07) | RQ-59 |
| Q-1 … Q-4 (similarity diagnostics) | Separate and open; not part of this contract | Standing reminder |
| Diversification ratio (EQ-DIAG-8; §6.9): w/p binding and reporting convention, applicability (long–short included), failure semantics | Field specification S4.20; implementation and verification S4.23/S4.24; any scoring role S12 | S419-D6 (owner, 2026-12-22) |

**S4.2b stays an outstanding review** (SYNC-1; G4 criteria 19, 21, 24). This contract depends on it only through the two slots above.

---

## 17. Exit criterion: "Every PC output can populate it"

### 17.1 What is established, and what is not

- **Established (interface):** for every PC family, every field is either computed from the candidate's output and its authoritative inputs, or carries a status whose reason and destination are established in the records (§4, §16). No field lacks both a definition and a destination.
- **Not established (numerical architecture):** many fields cannot yet be computed in production, because their numerical inputs do not exist. They are the "U" entries below, each with its destination.
- **Synthetic computability** (§18): every formula marked "S" in the reference script has been exercised on synthetic inputs.

### 17.2 Population by family

Legend:
- **V:** computable from the candidate's output and the authoritative objects the field requires (Σ, μₑ, `POL.benchmark`, a scenario object; by ID), once those objects exist for the problem. **A candidate's output does not establish them.** μ-free and Σ-free methods produce outputs without consuming μₑ or Σ (1/N consumes neither; the scenario-based methods consume no Σ), so a field such as SCH-2 on a 1/N card still needs μₑ and Σ to be established for the problem. Where a required object is missing, the field is U with that object's destination (Σ → S10; μₑ → S9; `POL.benchmark` → `MISSING_REFERENCE`).
- **U:** unavailable because something beyond the field's required authoritative objects is missing, or one of them is not yet established; the destination is named.
- **I:** inapplicable. **S:** exercised on synthetic inputs in §18.
- **†** VaR / ES: V for every candidate of a problem that has its authoritative scenario object (it has one whenever D1, D3 or B5 runs there); otherwise U → S10 (scenario generation).
- **‡** Factor tilts: V for every candidate of a problem that has its authoritative factor model RO-8 (it has one whenever B3 runs there); otherwise U → S10 (F-4).

| Family / method | Core fields: σ, concentration, contributions, compliance, distances (§5, §6.1, §6.4–6.6, §9) | TE; funding report (§6.7, §10) | Backtest stats (§6.2) | VaR / ES (§6.3) | Factor tilts (§6.8) | κ; EQ-MVO-5 (§7.1–7.2) | Sensitivity line (§7.3) | SCH-2 (§8.3) | TC (§8.4) | Family lines |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 1/N | V (S) | V in P-STRAT; U in P-SEC (F-11) | U → S7 | † | ‡ | I | U → S10 | V (S); EQ-H-1a | I | Post-processing distance (§6.6) |
| A2 market cap | V | as A1 | U → S7 | † | ‡ | I | U → S10 | V | I | Implicit belief (§8.2); post-processing |
| A3, A4 inverse vol / var | V (S) | as A1 | U → S7 | † | ‡ | I | U → S10 | V | I | Post-processing |
| A5 vol targeting | V on the P-STRAT basis; distances on its base mix (D6) | as A1 | U → S7 | † | ‡ | I | U → S10 (RO-1 and RO-3) | V | I | EQ-H-4a U → S7, S6 (§12.1) |
| B1 max Sharpe | V (S) | as A1 | U → S7 | † | ‡ | V (S) | U → S10 | V (S: zero gap with k > 0, unconstrained) | V | — |
| B2 Black–Litterman | V | as A1 | U → S7 | † | ‡ | V | U → S10 | V | V | — |
| B3 robust MV | V | as A1 | U → S7 | † | ‡ | V on the factor-implied Σ; U until RO-8 (→ S10) | U → S10 | V | V | — |
| B4 resampled | V (seed recorded) | as A1 | U → S7 | † | ‡ | V | U → S10 | V | V | — |
| B5 mean–downside | V | as A1 | U → S7 | † (its own RO-5 object) | ‡ | I (scenarios, not Σ) | U → S10 | V, labelled | V | MAR; twin (§12.5) |
| B6 Simple EPO | V | as A1 | U → S7 | † | ‡ | V | U → S10 | V | V | — |
| B7 Anchored EPO | V | as A1 | U → S7 | † | ‡ | V | U → S10 | V | V | Anchor feasibility and gap (§12.4, S) |
| C1 GMV | V (S) | as A1 | U → S7 | † | ‡ | I | U → S10 | V; implicit belief | I | — |
| C2 ERC | V (S) | as A1 | U → S7 | † | ‡ | I | U → S10 | V; implicit belief | I | Post-processing distance and property lost (S) |
| C3 HRP | V | as A1 | U → S7 | † | ‡ | I | U → S10 | V | I | Post-processing |
| C4 MDP | V | as A1 | U → S7 | † | ‡ | I | U → S10 | V; implicit belief | I | — |
| C5 MinCorr | V | as A1 | U → S7 | † | ‡ | I | U → S10 | V | I | Post-processing |
| D1 V0 min-CVaR | V | as A1 | U → S7 | † (its own RO-4 object; S) | ‡ | I | U → S10 | V, labelled | I | Tail count; twin GMV |
| D1 V1 | V | as A1 | U → S7 | † (its own RO-5 object) | ‡ | I | U → S10 | V, labelled | V | Tail count |
| D2 max drawdown | V | as A1 | U → S7 | † | ‡ | I | U → S10 | V, labelled | V | γ_min (§12.5) |
| D3 tail-risk parity | V | as A1 | U → S7 | † (its own RO-4 object; S) | ‡ | I | U → S10 | V, labelled | I | %Cᵢ deviation; twin ERC; post-processing |
| D4 TPA | V | as A1; its own funding lens is the same §10 report | U → S7 | † | ‡ | V | U → S10 | V | V | IR with total risk and beta (§12.3, S) |
| E2 Adversarial Diversifier | V | as A1 | U → S7 | † | ‡ | V | U → S10 | V | V | Contrast report (§11.1, S); solver diagnostics (§11.2); production output needs k (S414-OD-6) |
| Compositions (S49-D5) | V; distance to base (§9.2) | as A1 | U → S7 | † | ‡ | V if μ and Σ consumed | U → S10 | V | V if μ-consuming | Look-through (§12.2) U → S6 |
| Security-level candidates (P-SEC, incl. EQ-MAP-5) | U until RO-2 (→ S10); weight-only fields (d₁, concentration, weight-bound compliance) V | U: F-11 | U → S7 | † | ‡ | U until RO-2 | U → S10 | U until RO-2 | U until RO-2 | Anchor (§12.4); IR (§12.3) |
| Option D: final ensemble; current holdings | §14 | §14 | U → S7 | † | ‡ | I | Materiality flag U → S7 after S12 (§7.4) | §14 | I | §14 |

**Notes:**
- "as A1" means: TE and the funding report are valid for P-STRAT candidates whose `POL.benchmark` lies in the same problem, field by field as §10.2 states (β unavailable where the minimiser is not unique, the minimum residual variance and its square root, the residual volatility, valid, α and AR as §10.2; AR undefined for reference assets funded by themselves, §10.3), and unavailable in P-SEC (F-11).
- Backtest statistics are U → S7 for every family, PC-E2 included: whether and how each is backtested, and on which evaluation basis, is the S7 protocol's (§6.2; I-9; D4.1, Ctg). Agent-requested analyses (ADR-0027 D4.4) are not card fields.
- Every "U" names a destination listed in §16. No entry rests on a generic status.

---

## 18. Verification: reference diagnostics on synthetic portfolios

`verification/s416_reference_diagnostics.py` (synthetic inputs; numpy; self-asserting; run as `env -u PYTHONOPTIMIZE python3 s416_reference_diagnostics.py`). **54 checks PASS** (run 5, 2026-12-07; CPython 3.9.6, numpy 2.0.2, macOS arm64).

**Run history** (logs kept outside the repository with the S4.16 drafts, including both failed runs):
- Run 1 stopped at R-4f: an exact-zero test on a floating-point product. Fixed with a declared fixture tolerance.
- Run 2: 48 checks PASS.
- Run 3, after the owner's contract review (C-3, C-4, C-5 checks added), stopped at R-5c: a fixture error. The chosen μ gave equal Sharpe ratios, so its projection on the repeated eigenspace was zero up to round-off and a square root of about −1e-18 returned NaN. Fixed by unequal Sharpe ratios in the fixture and by clipping the round-off of that non-negative quadratic form at 0, as the script's d_Σ already does. **This clipping is a declared synthetic-fixture convention only** (owner, 2026-12-07): it is not a production rule for materially negative quadratic forms, invalid covariance inputs or other numerical failures. No production tolerance or numerical-zero convention is approved; those are S4.20's.
- Run 4: 54 checks PASS. Only the R-4, R-5 and R-7 checks differ from run 2.
- Run 5, after the owner's package approval: R-5d's label and two comments renamed ("eigenspace Sharpe magnitude"; the clipping declared fixture-only); no check logic changed; 54 checks PASS.

**Fixture tolerances** (ZERO_TOL for exact-zero denominators, EIG_TOL for eigenvalue ties and zeros, NULL_TOL for null directions of the reference block) are fixture parameters standing in for S4.20's numerical rules (§3.3). None is a production value. The numpy matmul RuntimeWarnings printed on this platform are spurious; the scenario matrix's finiteness is checked rather than the warnings ignored.

| Check | What it exercises | Contract § |
|---|---|---|
| R-1a … R-1i | d_Σ symmetry and triangle inequality; ½d₁ = one-way turnover; L1 range; metric vs pseudometric (C-1) examples; exact identity on weights; nearest neighbour; unavailable ≠ 0 | §9 |
| R-2a … R-2d | Volatility Euler sum; variance contributions sum to 2σ² (C-1); shares; marginal = gradient | §6.5 |
| R-3a … R-3d | R&U VaR and CVaR with fractional atom; tail-contribution sum; tail count; Euler equality at a differentiable point | §6.3, §6.5, §12.5 |
| R-4a … R-4i | SCH-2 gap: zero under proportionality; w′g = 0; EQ-H-1a at 1/N; scale invariance; undefined at μₑ′w = 0; the C-3 example (g = 0, k = −1); invariance to a sign change of μₑ; k > 0 maximum and k < 0 minimum Sharpe ratio | §8.3 |
| R-5a … R-5d; R-6 | EQ-MVO-5: variance shares; sign changes; rotation within a repeated eigenspace (per-component values change, eigenspace fields do not); zero eigenvalue (share a valid zero, Sharpe magnitude undefined); κ bound attained | §7.1–7.2 |
| R-7a … R-7h | Funding regression: 1′β = 1, optimality, α; self-funded reference asset (AR undefined); single reference; non-unique β unavailable, with the minimum residual variance valid and equal at every minimiser, α and AR unavailable where α varies and valid where it does not | §10 |
| R-8a … R-8c | Blend diagnostic closed form against a grid; b = f with p₀ = c; Euler contributions of √f | §11.1 |
| R-9a … R-9c | S416-D6 C-1 worked case, Modes F and R | §7.3 |
| R-10a, R-10b | IR reported with total risk and beta | §12.3 |
| R-11a, R-11b | ERC fixture; distance moved and property lost under a stand-in bound rule | §6.6 |
| R-12; R-13 | σ(p) = e·σ(w); anchor projection gap | §3.2; §12.4 |
| R-14a, R-14b | Inverse HHI of 1/N = N; Renshaw effective number of factors 3.6 | §6.4; §14 |

**What this does not do:** it is not S4.23's verification and not a test of record, and nothing in it is CERTIFIED. It uses no production data, sets no production value, and does not reproduce S4.14's verification. Fixture values (including the stand-in tolerances and bound rule) are not defaults. In R-7 the fixture builds one minimiser by removing a duplicated reference asset; that minimiser is not reported and implies no selection convention.

---

## 19. Hand-offs

| To | Item |
|---|---|
| S4.17 | Deliberation metadata reads the card; consumer use of evidence recorded (ADR-0026 §8.3); NWS-4 evidence pattern (row 15) |
| S4.18 | The Option D packet applied to the CIO's final ensemble; interim-limit values |
| S4.20 | Typed fields, names (ε_dup, ε_Σ), status names and reason codes; numerical-zero rules; D8(f) and D8(l) specifications; AR/β conventions with PC-D4's failure codes; post-processing rule; anchor slot; R-7d predicate; ID binding (with S8, 04 §1) |
| S4.23 | Exact and τ grouping cases (T-18); separation of D8(f) from the selected weights; implementation of every formula here against the reference script's identities |
| S12 | The scoring composite (separate from the card); the CIO's use of the contrast report; the recommendation object that the materiality rule needs |
| S14 | Presentation; SCH-10 constraint cost (row 8); BKM-5 (row 16) |
| S8 (SYNC-4) | Evidence-packet storage, review records, run structure |

---

## 20. Owner decisions (2026-12-07)

Each row states the decision's substance, and the sections cited carry the full specification; together they are sufficient to read the decisions. The drafting records kept outside the repository with the S4.16 drafts are provenance only. D-1 … D-8 are settled within their approved analytical-specification scopes; no retrospective review is to be started.

| ID | Decision | Carried in |
|---|---|---|
| S416-D1 | **Authority classes.** Accepted, owner-decided and contingent requirements are kept distinct field by field, and component by component in split fields. A requirement with an independent accepted source takes that source's authority. ADR-0027 is not binding as a whole; owner-decided provisions guide Track A specification and confer no implementation authority; the contract is registered for S12 at G4, not approved. Contingent fields are reconciled at ADR-0027's G4 formal acceptance review. S4.2b: a generic sleeve-review evidence slot; the interim-limit fields are specified without assigning who sets them | §0.2; §2.2; §13; §16 |
| S416-D2 | **Duplicate detection and grouping.** S4.16 specifies the distance and flag interface. The interim grouping rule is exact identity, the same for the reviewer-facing flag and PC-E2's centroid. Economic grouping (algorithm, metric, τ, its class) → S414-OD-7, before S4.23 and before S12 needs it; specifying is not calibrating (C-1); the flag means membership under a declared rule (C-2) | §9.2; §16 |
| S416-D3 | **Reporting distances.** d_Σ under the authoritative Σ and d₁ on D6 risky mixes; ½d₁ the theoretical one-way turnover. d_Σ is a metric on the fully invested set only where null(Σ) ∩ 1^⊥ = {0}; exact identity is tested on recorded weights (C-1). Exposure differences lie outside these fields (C-2). Unavailable distances are not zero (C-3) | §9.1; §4 |
| S416-D4 | **τ.** Four roles kept apart. No authority class is inferred from τ being a threshold, from its effect on outputs or from its discontinuity; S414-OD-7 states τ's ADR-0024 §3 class and whether it is a 07 §3 category-6 default, with reasons | §9.3 |
| S416-D5 | **ε_Σ.** Form d_Σ ≤ ε_Σ·√v_s; both D8(f) tests kept; ADR-0024 §3 `fixed`, 07 §3 category 6; value `OPEN`. D8(f)'s diagnostic grouping does not determine PC-E2's selected weights; D8(f) and D8(l) are specified at S4.20 and verified at S4.23, separately | §11.3; §0.4 |
| S416-D6 | **Sensitivity line and materiality flag.** Modes F and R with four declarations; dependence judged across the whole chain of construction and exposure (C-1); substitution scope declared, authoritative objects unchanged (C-2); coverage of the required alternatives (C-3). The materiality rule is registered under the applicable S7 protocol once S12 has defined the recommendation, never calibrated after the results; informational only | §7.3–§7.4 |
| S416-D7 | **Funding report.** Mandatory against `POL.benchmark` on every card; the security-level numerical fields unavailable, F-11 open (S5, S10); four result kinds. AR = 0/0 is undefined; the singular reference block, β uniqueness and the undefined-AR status → S4.20, verified at S4.23 (C-1). A composite reference is not funding over its constituents (C-2); analytical funding is not implementation funding (C-3). No pseudoinverse, regularisation, denominator floor or tie rule | §10; §4 |
| S416-D8 | **Research leads.** All 19 dispositions as tabled: rows 1–3 adopted as definition requirements of approved fields (SCH-1; RON-1; SCH-3's reporting part); the others retained at their destinations or declined. Euler's theorem holds for degree k; unadjusted contributions are an additive decomposition only for degree one (C-1). Meucci's ENB not adopted at S4.16 (C-2). EQ-H-1b retained at S7 as a model-dependent research diagnostic (C-3). The S416-D6 authority clarification on D3 point 5 is included as a reconciliation note. D-8 and the agenda closed | §3.2; §6.3–§6.5; §7.5; §16 |
| Contract review | **The owner's review of this contract, 2026-12-07** (not a new decision item; D-1 … D-8 not reopened). Wording (a) for the two S4.13 annotations; the synthetic reference script included; the S4.13 marker inventory (37 contingent-marker occurrences on 31 lines) preserved. Corrections: **C-1** the diagnostic-only boundary in four categories; **C-2** the evaluation basis of backtest statistics; **C-3** a zero SCH-2 gap is proportionality, and the sign of k matters; **C-4** EQ-MVO-5 intermediates and eigenspace fields, zero and repeated eigenvalues; **C-5** β, minimum residual variance and volatility, α and AR separated; **C-6** Renshaw's leave-one-out provisional, the null band's model, statistic and calibration unresolved. Annex B approved as corrected; the §17 legend qualified | §0.3–§0.4; §6.2; §7.1–§7.2; §8.2–§8.3; §10; §14; §17; Annex B |
| Package approval and closure | **The owner's approval of the package and closure of S4.16, 2026-12-07** (no earlier decision reopened). Approved: the corrected contract (C-1 … C-6, Annex B, the §17 qualifications, this table); wording (a) for the two S4.13 annotations; the S416-D2 notes joined into sentences in table cells; note 4.4 omitted as redundant; the synthetic reference script; the deferred-dependency assignments. Resolved: ADR-0027 D4 point 1's "labelled in-sample" read as applying to in-sample statistics (`INFERENCE`; reconciled at G4; ADR-0027 not amended); the sign of k reported with the SCH-2 gap, the tangency qualifications kept; the eigenspace Sharpe magnitude S_λ (λ > 0; nonnegative; not a signed Sharpe ratio); the funding wording (the minimum is the residual variance, the volatility its square root). The R-5c round-off clipping is a synthetic-fixture convention only; no production tolerance or numerical-zero convention is approved. **S4.16 DONE** on successful post-application verification: the analytical-specification scope is complete. DONE does not establish production readiness, formal approval at G4, acceptance of ADR-0027, method admission or certification, tests of record, or the resolution of F-11, S414-OD-7, S4.2b or S4.15b. The contract stays DRAFT, registered for S12 at G4, not approved | Header; §6.2; §7.2; §8.3; §10.1–§10.2; §16; §18 |

---

## Annex A. Traceability summary

### A.1 S4.16 scope (S4_PLAN §G S4.16 row, l. 471, and §0 row, l. 278; the step hand-forwards of §12)

| # | Item | § |
|---|---|---|
| 1 | Diagnostic contract: ANG list, IPS/PS compliance, estimation sensitivity, CMA use, distance | §5, §6, §7, §8, §9 |
| 2 | Candidate card as the R8 evidence object; duplicate detection by distance | §1.1, §2.2; §9 |
| 3 | Trace keys; interim-risk-limit fields | §2.1; §13 |
| 4 | Risk-model sensitivity line; material change flagged | §7.3; §7.4 |
| 5 | Option D packet; RO-1, RO-2; F-11 | §14; §10 |
| 6 | RO-1 … RO-8 by ID; funding report for security-level candidates | §1.3; §10 |
| 7 | Renshaw diversification diagnostics and timing monitoring | §14 |
| 8 | ESC-2 contrast report | §11.1 |
| 9 | SCH-2 | §8.3 |
| 10 | Identity rules (D3.1, D3.9, CMA-3 clause) | §1.3, §8.1 |
| 11 | τ, metric, ε_Σ | §9.3; §11.3 |
| 12 | Leads (dispositions) | §16 (S416-D8) |

### A.2 Decisions

| Decision | § |
|---|---|
| S416-D1 authority classes; S4.2b slots | §0.2; §2.2; §13; §16 |
| S416-D2 distance and flag interface; interim exact identity | §9.2 |
| S416-D3 d_Σ, d₁; C-1 … C-3 | §9.1; §4 |
| S416-D4 τ | §9.3 |
| S416-D5 ε_Σ; architectural qualification | §11.3; §0.4 |
| S416-D6 sensitivity line; flag; C-1 … C-3 | §7.3; §7.4 |
| S416-D7 funding report; C-1 … C-3; four result kinds | §10; §4 |
| S416-D8 lead dispositions; C-1 Euler; C-2 ENB; C-3 EQ-H-1b | §6.3–§6.5; §6.4; §7.5; §16 |
| Owner's contract review, 2026-12-07: C-1 … C-6; Annex B; the §17 legend | §0.3–§0.4; §6.2, §12.1, §14; §8.2–§8.3; §7.2; §10.1–§10.3; §14; Annex B; §17.2 |

### A.3 Hand-forwards: §12 table (eleven steps). A.4 PC families: §17.2 (22 methods, compositions, P-SEC candidates, Option D objects). A.5 Outstanding dependencies: §16.

---

## Annex B. Drafting specifications (approved by the owner 2026-12-07, as corrected)

The records named these items without fixing every detail. The contract completes them as follows. None selects a method, estimator, threshold or value. The owner approved B-1 … B-9 on 2026-12-07, subject to the corrections recorded in §20.

| # | Item | Specification made | Why |
|---|---|---|---|
| B-1 | SCH-2's method ("its method is S4.16's") | The relative gap gᵢ = μₑᵢ/(μₑ′w) − (Σw)ᵢ/(w′Σw), from EQ-H-2a | Scale-free, as S415-D3 requires; zero exactly when μₑ = kΣw, with the sign of k reported because g cannot show it (C-3); includes EQ-H-1a as the case w = 1/N, so no second measure is needed |
| B-2 | Which scenario object VaR/ES use | Each authoritative scenario object of the problem, labelled | Avoids choosing between demeaned and μ-centred objects, which is S10's ground |
| B-3 | Tracking-error basis | Final portfolio against `POL.benchmark` | What the investor holds; matches the Policy Statement checks |
| B-4 | "The assets driving the distance" (ESC-2) | Active weights, and the Euler contributions of √f | A degree-one decomposition, consistent with S416-D8 C-1 |
| B-5 | "The Sharpe ratio given up relative to the floor" (ESC-2) | The components and both labelled differences, without choosing one reading | The phrase admits two readings (against SR_max, against s) |
| B-6 | "Normal-limit twin" (S4.12a) | The twin's identity and the distances to the twin's proposal in the run | Uses existing metrics; adds no computation. A diagnostic comparison, not evidence that the theoretical equivalence holds empirically |
| B-7 | EQ-MVO-5 fields | Intermediate per-component quantities; reporting fields per eigenspace (eigenvalue and multiplicity, variance share, eigenspace Sharpe magnitude, Σzᵢsᵢ); undefined at a zero eigenvalue (C-4) | Eigenvectors are arbitrary in sign and, within a repeated eigenvalue, in rotation; eigenspace quantities are not |
| B-8 | Renshaw "leave-one-out", "nominal versus effective exposures", "null band" | As in §14. Leave-one-out is a provisional specification, a research lead, not a source-derived definition; it could also concern the change in the composite's risk, diversification or performance when a factor is removed. Timing monitoring against the null band is kept; the null model, the monitored statistic and the calibration stay unresolved until the applicable downstream specification (C-6) | The record names these without definitions (`S4_SCORING_RENSHAW_ANG.md` l. 200 is their only mention). `INFERENCE`. No source is acquired now; if the source is later consulted and defines them differently, the source governs |
| B-9 | κ for the actual matrix diagnosed; "undefined" for a singular one | The authoritative Σ once per problem; a different matrix a method inverts (B3's factor-implied Σ; a declared method-internal transformation), separately | κ is a property of the matrix diagnosed, not of a candidate |

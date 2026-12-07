# ADR-0027 — ANG adaptation decisions: governed learning, registry evolution, one authoritative risk model per problem, runtime diagnostics, declared units

- **Status:** PROPOSED
- **Date proposed:** 2026-10-08 · **Date decided:** —
- **Decided by:** — (owner; at G4 or earlier) · **Gate:** G4 · **Stage:** S4 (S4.2)
- **Supersedes:** none · **Extends:** ADR-0023 §8 ("a learning loop with human approval above materiality"), ADR-0024 §1, ADR-0025, ADR-0026 §4.4 and §8 · No body edits
- **Resolves:** C-5, C-6, C-11, C-12, C-13 (`research/s4/S4_ANG_ADAPTATION.md` §2); ANG-31, ANG-33, ANG-37 (in principle)
- **Spec commit / tag:** —
- **Revision history (pre-acceptance; PROPOSED text may change until decided):**
  - r1, 2026-10-08 (`37f81df`): D3 = one authoritative risk model per declared horizon per run, used by every PC method and the CRO.
  - r2, 2026-10-08 (owner review question: "should the risk estimation depend on the PC method, not one universal estimate applied to all?"): D3 split into **method-specific construction risk models** and **one common reference risk model per horizon for evaluation**. Evidence added: RMT cleaning by universe size (`S4_ANG_BASELINE.md` §13.3, Appendix C). **Withdrawn:** the owner had asked for an opinion, not a change.
  - r3, 2026-10-08 (**owner decision: Option A**): one authoritative risk model per problem (universe × horizon × risk object); estimator chosen by the risk role on a pre-registered risk-accuracy test; method-internal regularisation stays in the methods; CRO sensitivity report.
  - r4, 2026-12-02 (**owner decision ESC-5**): D4 point 4 added, agent-requested analyses; a Consequences line. No other content changed.
  - r5, 2026-12-07 (**owner decisions S42-D1 … D6**, the S4.2 review): D2 point 5 added, charter P7 for registry methods (S42-D4); D3 point 1, a sentence on CMA-3 (S42-D6), and point 9, the same μₑ by ID (S42-D5); D5 point 1, a sixth declared field (the fifth field's full stop becomes a semicolon), and point 5, the investor-specific conversion (S42-D2); three Consequences lines. Disposition (S42-D1): the ADR stays PROPOSED; its formal acceptance review is at G4, where D1 and D4 points 1–3 are reviewed; recording these decisions approves no other provision. S42-D3 (F-8) changes no text. No other content changed.

## Basis labels
**[SRC]** cited source (scope stated) · **[AD]** architecture decision · **[GR]** governance rule · **[DEF]** deferred to the named stage · **[DER]** derivation or simulation, with location.

## Context
- ANG v2 makes self-learning a core pillar: abstract; p. 2; pp. 27–29; lecture s12.
- ANG also says unsuccessful PC methods can be culled (fn. 4 p. 9; p. 10).
- ANG warns that correlated LLM errors can turn 21 methods into "a single hidden bet" (pp. 24–25). It never addresses how learning interacts with that risk (ANG-37).
- ANG has three unreconciled risk inputs (ANG-33). Its covariance agent produces **one** matrix that feeds all 21 PC agents (p. 6, step 4; p. 9 §3.3), while §6 suggests different covariance estimators for short- and long-horizon volatility (p. 29).
- ANG uses backtest Sharpe at runtime while stating that the pipeline "cannot be cleanly backtested" (ANG-19).
- ANG's CMA unit convention is implicit (USD, 3-year, nominal).

The owner requires that agents learn and evaluate portfolio-construction methods. Records: `S4_ANG_BASELINE.md` §13 and `S4_ANG_ADAPTATION.md`.

## Decision

### D1 — Learning is a core component, governed by rules L-1 … L-7 [AD/GR]
1. **[AD]** Learning covers:
   - forecasts (macro, CMA);
   - **PC methods** (deterministic evaluation records);
   - review and vote quality;
   - CIO ensemble choices;
   - CRO flags.

   Learning objects are captured from the first run (S4.3; DR-2).
2. **The rules:**

   | Rule | Content | Basis |
   |---|---|---|
   | L-1 | Learnable *parameters* (forecast-model parameters, CMA-method weights, eligibility thresholds) are estimated **in code** under pre-registered statistics. Prompts and skills change only through the gated path | [GR] |
   | L-2 | PC methods are evaluated **deterministically** under the S7 protocol, over minimum horizons fixed in advance. Evaluation informs CIO weighting (the ADR-0025 axis) | [GR] |
   | L-3 | A family-coverage floor applies (see D2) | [GR] |
   | L-4 | A change is promoted only if measured cross-agent error correlation and proposal dispersion do not deteriorate beyond a margin fixed in advance (RQ-56, M6) | [GR] |
   | L-5 | Promotion is **per role**, after replay and shadow testing, with rollback. No automatic deployment of a learned skill to all agents | [GR] |
   | L-6 | Judge ≠ author: a learning agent proposes; a deterministic test battery and a human decide above materiality. Mandates are never self-modified (ADR-0026 §4.4) | [GR] |
   | L-7 | Only outcomes after the producing model's training cutoff count as learning signals; a model upgrade resets the window | [GR] |

3. **[DER]** Why L-3 and L-4 exist:
   - N agents with pairwise error correlation ρ act as N_eff = N / (1 + (N−1)ρ) independent agents. For N = 21: 7.0 at ρ = 0.1; 3.0 at ρ = 0.3 (`S4_ANG_BASELINE.md` §13.1).
   - Outcome signals at strategic frequency have low power (D9, D10), so unguarded learning largely fits noise (D7).
4. **[DEF]** Materiality thresholds, horizons, margins and test batteries → S7 and S17 (RQ-22, RQ-55, RQ-56).

### D2 — Governed registry evolution [GR]
1. Methods are **added** only through the research lane (ADR-0024 §1).
2. **No automatic culling.** A method is `RETIRED` only by ADR (02 §D), on:
   - (a) failing its admission criteria (ADR-0025); or
   - (b) pre-registered evaluation evidence with multiple-testing control.
3. Weak recent performance alone changes the method's **weight** at the CIO stage, not its **existence**.
4. **Family-coverage floor:** the deliberable set keeps at least one admitted method in each family that the Policy Statement makes eligible. This generalises ANG's "≥ 3 of 5 families" shortlist rule (p. 12) to the registry.
   - **[SRC]** ANG p. 20: the ensemble benefits "precisely from learners that make forecasting errors in uncorrelated dimensions". Scope: motivates diversity preservation; not a proof.
5. **[GR] Charter P7 for registry methods: existence, enablement and weight are separate (r5; owner decision S42-D4).**
   - (a) **Existence** follows points 1–2: a method leaves the registry only as `RETIRED`, by ADR.
   - (b) **Enablement** is production enablement: `PRODUCTION` = admitted, deliberable in context, and enabled by an accepted ADR (02 §D; ADR-0025 §7). Admission and deliberability follow ADR-0025 and need no evaluation evidence. The absence of evidence neither confers enablement nor withdraws an enablement already granted. Continued enablement is subject to charter P7 under (c)–(e).
   - (c) **Verdicts.** At each pre-registered evaluation point of the S7 protocol, with multiple-testing control, the outcome is classed, by criteria fixed in advance, as evidence supporting continued enablement (the method beats the simple control, RQ-25), evidence supporting withdrawal, or inconclusive. Failing to establish superiority is not inferiority, and adequate power does not make every outcome decisive.
   - (d) **Inconclusive evidence** allows conditional continuation up to a decision horizon fixed in advance by the protocol. If the method has still not shown by then that it beats the simple control, P7's condition is not met and enablement is withdrawn on that ground. The record says "superiority not established", not "inferior", and that ground is not by itself a reason for retirement under point 2(b).
   - (e) **Implementation.** A valid withdrawal verdict under (c) or (d) binds. The owner implements it through the instrument that granted the enablement (an accepted ADR; P10); that approval governs the status change and does not invalidate the verdict. A pending status change does not extend production use after a binding withdrawal verdict; its operational handling follows the downstream governance and runtime specifications. The owner may contest a verdict's validity on a documented ground (the protocol was not followed; a data, code or protocol defect): a defective evaluation is corrected under the protocol, and protocol changes apply only to later verdicts (P13). Further evidence is gathered only as the protocol provides. An exception is permitted only where authorised by the existing governance framework and must be recorded through an accepted ADR stating the exception and its reasons. No other override is permitted (cf. 06 §2 rule 6).
   - (f) **After withdrawal** the method stays registered and admitted, takes no weight in production runs, and continues in governed shadow evaluation (S17). Re-enablement requires passing the same comparison, through the same instrument.
   - (g) **Weight** among enabled methods follows point 3 and the evaluation axis (L-2): weak recent performance changes weight, not existence or enablement.
   - (h) **Family floor.** Point 4 protects families against elimination on noise; it does not override a valid withdrawal. If a withdrawal leaves an eligible family without an enabled method, this is reported to the owner through the existing process, and the family stays in shadow evaluation.
   - **[DEF]** S7: the baseline (RQ-25), the evaluation object (stand-alone or contribution to the ensemble), hypotheses, margins, windows, the decision horizon, power (stated honestly; RQ-26) and multiple-testing treatment. S12, S17: weighting. S17: shadow evaluation, re-enablement mechanics and any status name. P7 for layers and agents is unchanged (RQ-16, RQ-55).

### D3 — One authoritative risk model per problem per run [AD] (r3, Option A)
1. The risk role produces **one authoritative risk model per declared problem**: universe (e.g. the asset-class SAA set; a security sleeve) × horizon (e.g. SAA; short horizon) × risk object (Σ; scenarios; factor model). Universe, horizon and the D5 units are mandatory fields. Every PC method addressing that problem consumes it by ID; the CRO, Policy Statement limit checks, candidate cards, Portfolio Map and learning records use the same model. *(r5; S415-D1)* When computing CMA-3, the CMA role consumes by ID the authoritative Σ of a declared equilibrium problem on the CMA grid (ESC-1), with w_mkt conformable with it. Where that universe differs from a PC problem's, the relationship is declared, never a silent substitution of one Σ for another (`research/s4/S4_UPSTREAM_INVENTORY.md` UF-1, UE-4). **[SRC]** ANG p. 6 and p. 9: one covariance matrix feeds all PC agents.
2. **Estimator selection** is made by the risk role, once per problem, under a protocol fixed in advance (S7), on **out-of-sample risk accuracy** (realised variance of minimum-variance and tracking-error portfolios; robust volatility losses; model confidence set), and re-evaluated on a fixed cadence (S17). Never per run, never per PC method, never on portfolio return outcomes. If candidates are statistically indistinguishable, the simplest is chosen. Record: `research/s4/S4_RISK_MODEL_CHOICE.md`.
3. **Method-internal regularisation** stays inside each method as its source defines it (EPO correlation shrinkage, Black–Litterman prior, resampling, robust uncertainty sets), with parameters declared and tuned per constraint regime under S7/S11. No PC method receives a tailored risk model. **[SRC]** PBL 2021 pp. 125–127.
4. **PC agents never choose, test or switch estimators** (specification search; gameable limits; ADR-0026 §4.1).
5. **CRO sensitivity report:** each candidate's risk and weights under at least one alternative admissible estimator; a material change of the CIO recommendation is flagged in the board memo. Reported, never used to select. **[SRC]** ANG pp. 12, 19, 29.
6. AC-level volatility estimates and correlation rows are evidence only; assembled matrices are symmetrised and projected to the nearest PSD correlation matrix, with the distance reported.
7. **[DER]** Estimator choice matters greatly in unconstrained and high-dimensional problems and little under long-only bounds, and the ranking depends on the problem (`S4_ANG_BASELINE.md` Appendices B and C; `S4_RISK_MODEL_CHOICE.md` M-1, M-2). Hence per problem, not per method.
8. **[DEF]** Estimators, windows, eligibility regions and the sensitivity set → S10 (RQ-14); protocol → S7; method parameters → S11.
9. **[AD] The same expected excess returns (r5; owner decision S414-D2, 2026-11-17, `research/s4/S4_AGENTIC_PC.md` D2).** Point 1's rule also binds μₑ: every consumer of a problem in a run that uses expected excess returns uses the same μₑ (S9's, in excess of the investor's cash rate, S46-D1), identified by ID, as it uses the same Σ. Scope:
   - it binds only what a consumer's specification uses, and adds no input to a method that uses neither μₑ nor Σ;
   - a consumer of several problems takes each problem's own objects (e.g. PC-A5);
   - a consumer whose contract declares another return representation obtains it from the same object by a declared, versioned conversion (D5 points 2 and 5), not by a separate estimate;
   - views and transformations derived from the authoritative objects (volatilities and correlations read from Σ; method-internal regularisation, point 3) are declared as such; the CRO's sensitivity report (point 5) is shown alongside. No separately estimated μₑ or Σ replaces the authoritative one for the same problem in that run.

   **[DEF]** How the IDs are assigned, bound once per problem and run, recorded by each consumer and checked, and how a mismatch is reported → S4.20, S8, 04 §1 (`research/s4/S4_AGENTIC_PC.md` §4).

### D4 — Runtime backtest diagnostics [GR]
1. Backtest statistics used at runtime (candidate cards, metric score, CIO dimensions, ensemble weights) are:
   - computed **deterministically** under the S7-defined protocol (window, costs, point-in-time universe and data);
   - **labelled in-sample**;
   - shown with their sampling uncertainty.
2. They are **never** evidence for methodological admission (ADR-0025) and never a Method-Library selection criterion.
3. **[SRC]** ANG pp. 2, 14, 22: the agentic pipeline "cannot be cleanly backtested". Scope: applies to the agentic layer. Deterministic method backtests are possible but carry the overfitting risk quantified in D7.
4. **[GR] Agent-requested analyses (r4; owner decision ESC-5, 2026-12-02).** An agent may request a backtest or drawdown analysis from a registered deterministic tool, by a declared specification (method, window, universe, costs). The tool runs it in code on point-in-time data under the S7 protocol.
   - Every request is logged and counted per agent and run, and the count is shown with the results, so that specification search stays visible.
   - Results carry the labels of point 1 and the limits of point 2. They may support narrative, reviews and bounded choices (05 R1); they never enter a calculation as a free number.
   - Code written by an agent does not run (consistent with S414-OD-9).
   - **[SRC]** ANG p. 23: agents call quantitative methods that are estimated and evaluated with out-of-sample backtests; the new leakage risk sits in the agentic layer. Scope: supports code-run analyses requested by agents; it does not address request counting, which is **[GR]**.
   - **[DEF]** The tool set, the counting unit and any limits → S7, S8.

### D5 — Declared units for beliefs and risk [AD]
1. Every CMA and risk artefact declares:
   - currency basis;
   - hedging basis;
   - horizon;
   - arithmetic vs geometric;
   - nominal vs real;
   - total or excess return, and for an excess return the reference rate *(r5; total or excess: owner decision F-1, 2026-10-28, `research/s4/S4_RISK_DEPENDENCIES.md` §6.1; reference rate: S415-D1, 2026-12-07, `research/s4/S4_UPSTREAM_INVENTORY.md` UF-5)*.
2. Artefacts on different bases are never combined without an explicit, versioned conversion.
3. **[DER]** The numéraire changes portfolios (D6: GMV weights are invariant to a NOK/USD change only if every asset's covariance with the exchange rate is equal).
4. **[DEF]** The engine's computation numéraire is decided at S5 (RQ-07), from `INV.reporting_currency`, `INV.consumption_currencies` and `POL.currency_hedging`.
5. **[AD] Investor-independent beliefs, investor-specific excess returns (r5; owner decision S42-D2).** CMAs are produced independently of any investor (ESC-1, RQ-12). Where a consumer needs μ in excess of the investor's cash rate (S46-D1: after tax, on the same tax and currency basis as the risky returns), the restatement is a declared, versioned conversion between A.CMA and that consumer (point 2), not a change of belief (`research/s4/S4_UPSTREAM_INVENTORY.md` UE-10, UF-5). **[DEF]** The reference rate A.CMA is stated in, and the conversion method → S9b; the contract fields → S4.20; the numéraire → S5 (point 4).

## Alternatives considered
| Option | For | Against |
|---|---|---|
| Adopt ANG's learning as described (global skill deployment, performance culling) | Faithful; fast adaptation | Homogenises agents (ANG-37); culls on noise; conflicts with ADR-0025 and 02 §D |
| Disable learning until S17 | Simple | Contradicts the owner priority and ANG's pillar; loses data that must be captured from day one |
| **Governed learning (this ADR)** | Keeps the pillar; protects diversity; testable | More machinery (promotion gates, correlation measurement) |
| Method-specific construction risk models + one common reference model (r2, withdrawn) | Estimator tailored to each method; one yardstick for evaluation | Two risk systems; per-method estimator choice is a specification search; the methods' real need (dampening return-error amplification) is met better inside the method (`S4_RISK_MODEL_CHOICE.md` M-2) |
| Each PC method picks its own Σ **and is evaluated on it** | Flexible | Candidates are incomparable; a method can pass limits by choosing a low-risk estimate; non-PSD inputs |
| PC agent tries several risk models and keeps the best | Appears adaptive | Backtest overfitting (Bailey et al. 2014); gameable limits; non-deterministic if an LLM chooses |
| **One authoritative risk model per problem, selected on pre-registered risk accuracy; regularisation inside methods; CRO sensitivity (this ADR, r3 = Option A)** | ANG-consistent (pp. 6, 9); comparable candidates; one yardstick for limits and learning; testable choice | Cannot tailor the estimator to one method within a problem; mitigated by method-internal regularisation and the sensitivity report |
| Leave units implicit | Less paperwork | D6 shows the numéraire changes weights; silent unit mixing |

## Evidence
- `VERIFIED-SOURCE`: ANG v2 pp. 0, 2, 9 (fn. 4), 10, 12, 20, 24–25, 27–29; lecture s12, s16, s36.
- `VERIFIED-DERIVATION`: N_eff formula; GARCH horizon share; D6.
- Synthetic simulations (illustrative, one data-generating process each): `S4_ANG_BASELINE.md` Appendix B (estimator target × constraints) and Appendix C (RMT cleaning × universe size × constraints); `S4_RISK_MODEL_CHOICE.md` M-1, M-2 (covariance vs return errors in mean–variance optimisation; method-level regularisation vs swapping the risk model).
- `VERIFIED-SOURCE` / `VERIFIED-SECONDARY` (abstract; re-tagged 2026-10-29, ADR-0028) literature for D3: listed in `S4_RISK_MODEL_CHOICE.md` §1–§2.
- `ASSUMED` (architecture decisions, not empirical claims): L-1 … L-7; the family floor; one authoritative risk model per problem (universe × horizon × risk object).

## Consequences
- S4.3 adds learning objects for PC methods, review/vote, CIO and CRO, plus a risk-model artefact type with universe, horizon, risk-object, estimator, version and unit fields.
- S4.13 makes a per-method risk-representation dependency mandatory and registers estimator candidates per problem, with eligibility over (N, q_eff, constraint regime, horizon).
- S4.16/S4.17: candidate cards and diagnostics carry in-sample labels and uncertainty, and a risk-model sensitivity line (risk and weights under at least one alternative admissible estimator).
- S4.20 contract fields: currency, hedging, horizon and return-convention fields.
- S4.20 (r5): a total-or-excess field and a reference-rate field (D5 point 1); the conversion step of D5 point 5.
- S4.20, S8 (r5): μₑ and Σ consumed by ID per problem and run; binding, recording and mismatch reporting (D3 point 9).
- S8: promotion pipeline (replay, shadow, promote, rollback); error-correlation measurement; no global auto-deploy path.
- S8 (r4): a registered analysis tool for agent requests, with a request log and counts (D4 point 4).
- S17: thresholds and margins.
- Charter P7 and 02 §D (r5): on acceptance, annotated (not rewritten) to point to D2 point 5. P7's text is unchanged.

## Revisit trigger
- S7/S17 evidence that the guardrails block measurably beneficial learning.
- S10 evidence that, within one problem, the best estimator differs materially by method in a way that method-internal regularisation cannot address.
- S10/S17 evidence that the authoritative model's choice changes the CIO recommendation materially and often (then report a set of models, not one).

# S4.15 — Upstream inventory: CMA methods, combination and judge, horizon grid, regime, risk inputs, signals

**Document status:** REVIEWED · **S4.15 DONE: accepted by the owner 2026-12-07** (S415-D1 … D4, §11; inventory only: nothing here is admitted, specified, CERTIFIED or ready for implementation; acceptance does not accept ADR-0027, which stays PROPOSED, and the items handed forward in §8 and §10 stay open) · **Prepared:** 2026-12-06 · **Independent review and corrections A-1 … A-5:** 2026-12-07 · **Basis:** ADR-0023 (the ANG baseline); ADR-0024 §1; ADR-0026 §8; ADR-0027 D3, D4 point 4 and D5 (PROPOSED); RQ-11, RQ-12, RQ-14, RQ-28, RQ-33, RQ-35; owner decisions ESC-1 and ESC-5 (2026-12-02); `S4_TAXONOMY.md` (M.CMA, M.REGIME, M.SIGNAL, M.SCORE, M.MAPPING, A.CMA, A.REGIME, A.RISK, A.EVIDENCE_PANEL)

**Rules:**
- **Inventory only.** No method here is admitted, specified or reviewed mathematically in S4. Nothing here is CERTIFIED, ready for implementation or a test of record.
- Methodology belongs to S9a (regime), S9b (CMAs, combination, judge, horizon grid), S9c–d (signals, aggregation, mapping) and S10 (risk), each with S7 evaluation (S4_PLAN row S4.15: "→ S9, S10").
- Inventory exit states: `REMOVED / RELOCATED / MERGED`, each with a reason (S4_PLAN §E.2).
- Source authority follows S4_PLAN §E.1; claim labels follow 02 §A as extended by ADR-0028. Practitioner, owner-supplied and side-session material are research leads, never evidence.
- **Exit criterion (S4_PLAN):** "Dependency structure fixed". §1 states the structure; §8 lists what it leaves open and where.

## 1. Dependency structure

```
S6 data (point-in-time) ──► prices, valuation ratios, macro series, rates
   │
   ├─► M.REGIME (Macro role; S9a) ───────────► A.REGIME ──────────────┐
   ├─► M.SIGNAL / M.SCORE (S9c) ─────────────► A.DESCRIPTOR ──────────┤ judge rule 4; evidence panel;
   │                                                                  │ security sleeve only via M.MAPPING (S9d)
   ├─► M.RISK (risk role; S10) ──────────────► A.RISK per problem × horizon (ADR-0027 D3)
   │                                              │ Σ(h)
   └─► M.CMA: CMA-1, CMA-2 (◄ A.REGIME), CMA-4, CMA-5, CMA-6, leads; CMA-3 (◄ Σ(h), w_mkt, δ)
                    ▼
        basis conversion at each grid point h (ADR-0027 D5; I-4)
                    ▼
        CMA-7 auto-blend over the methods valid at h
                    ▼
        judge, only if RQ-12 permits one (ESC-5): a choice among the candidates, bounded to [min, max] at h
                    ▼
        cross-horizon check (HG-3) ──► A.CMA: the curve over the grid, with units and confidence
                    ▼  where a consumer needs μ in excess of the investor's cash rate: a declared conversion (S46-D1; UF-5)
consumers: PC methods (S11) at each portfolio's horizon; CRO (S4.16); CIO report (the curve);
goal projections (the whole path; a lead for batch B-2); tactical work (short end only; RQ-17);
Forecast Records and learning (S17)
```

**Edges, with their sources:**

| # | Edge | Source |
|---|---|---|
| UE-1 | Regime → CMA-2 and the judge's rule 2 | ANG Exh. A.2 p. 39 (`S4_ANG_BASELINE.md` l. 185, 193) |
| UE-2 | Signals → the judge's rule 4 (signal alignment), as evidence bounded by [min, max] | ANG Exh. A.2 p. 39; ANG-23 option (a) |
| UE-3 | Valuation ratios → the judge's rule 3 (P/E above 30× or below 12×) | ANG Exh. A.2 p. 39 |
| UE-4 | Σ(h), w_mkt and δ → CMA-3 | EQ-BL-1 (Π = δΣw_mkt; w_mkt from PC-A2 data, S45-D3; δ system-estimated) |
| UE-5 | Each method → its confidence score → CMA-7's weights; for Black–Litterman, confidence → Ω (IDZ-1) | ANG p. 6 and Exh. A.2; `S4_MVO_FAMILY.md` l. 276 |
| UE-6 | Candidates → common basis → [min, max] bound | RQ-12 (2026-10-07); I-4; ADR-0027 D5 |
| UE-7 | Scores → belief for the security sleeve only through a declared mapping | M.MAPPING; EQ-MAP-1 … 5; RQ-33; REN-D3 |
| UE-8 | AC volatility estimates and correlation rows → evidence only, never the authoritative Σ | ADR-0027 D3 point 6; `S4_TAXONOMY.md` F-8 |
| UE-9 | A.CMA, A.DESCRIPTOR, A.RISK → the asset-class evidence panel (deterministic assembly) | `S4_SCORING_PEER_METHODS.md` §9.6; A.EVIDENCE_PANEL |
| UE-10 | A.CMA at each grid point → its consumers; the investor's horizon selects a point and never alters a belief. Restating that point in excess of the investor's after-tax cash rate is a declared conversion, not a change of belief (UF-5) | ESC-1 (RQ-12); P3; S46-D1 |

**Split of the work (S4 / S9 / S10):**

| Area | S4.15 (this inventory) | S9 | S10 | Elsewhere |
|---|---|---|---|---|
| CMA methods | list, sources, inputs, candidate horizon validity | S9b: specification, confidence scores, per-family method sets, the grid | Σ(h) for CMA-3 | S6 data; S7 evaluation |
| Combination and judge | rules, preconditions, what the agent may do | S9b, with the RQ-12 decision | — | S7 (judge evaluation; RQ-56 assessor families) |
| Horizon grid | the items HG-1 … HG-9 | S9b fixes points, ranges, thresholds | risk per horizon in use (RQ-14) | S7 per-horizon evaluation (RQ-26) |
| Regime | candidates RG-1 … RG-5 | S9a (RQ-11) | — | S6 series; S7 |
| Signals | asset-class and security-level lists | S9c families; S9d mapping and aggregation | security risk models (R-13) | S4.20 contracts; S4.24 fixtures; S13d timing use |
| Covariance role | the dependency (UE-4, UE-8) | — | estimators (RQ-14) | ADR-0027 D3 at G4 |

## 2. CMA methods

ANG's seven candidates (Exh. A.2 p. 39; `S4_TAXONOMY.md` M.CMA; `S4_TAXONOMY.md` F-4: the auto-blend is a CMA method, a combination subtype). In ANG each method returns a point estimate, a confidence score, a component breakdown and a rationale (`S4_ANG_BASELINE.md` l. 106).

| ID | Method | Located primary sources (status) | Inputs and dependencies | Basis notes | Stage | Status |
|---|---|---|---|---|---|---|
| CMA-1 | Historical ERP + Rf | Merton 1980 (AVAILABLE) | Long return history (S6); Rf | μ for a PC problem is in excess of the investor's NOK cash rate (S46-D1), so "+ Rf" is a conversion, not part of the estimate (UF-5) | S9b | Registered |
| CMA-2 | Regime-adjusted | None located; ANG names the method only | A.REGIME (UE-1) | As CMA-1 | S9b with S9a | Registered (source gap) |
| CMA-3 | Black–Litterman equilibrium | BL 1992 (AVAILABLE); EQ-BL-1 | Σ(h), w_mkt, δ (UE-4); RON-11: a calibration lead (δ from a target Sharpe ratio, τ from a tracking-error target) | Π is an **excess** return (`S4_GITHUB_IMPL_REVIEW.md` §5.1 row 3; I-4). w_mkt for non-equity classes is a data question (S6). Kept distinct from PC-B2 (`S4_MVO_FAMILY.md` l. 166) | S9b, S10 | Registered |
| CMA-4 | Inverse Gordon (building blocks) | Gordon 1959 (MISSING); Grinold & Kroner 2002 (MISSING; full text on third-party mirrors only, the mirror copy's identity unconfirmed) | Dividend or payout yield, growth, repricing; forecast source | Nominal or real growth must match the declared basis (ADR-0027 D5) | S9b | Registered (source gap) |
| CMA-5 | Implied ERP from CAPE | Campbell & Shiller 1998 (MISSING; paywalled) | CAPE history (S6) | As CMA-4 | S9b | Registered (source gap) |
| CMA-6 | Survey / analyst | None: ANG cites no methodology or data source (acquisition checklist M-4); absent from Exh. 6 (ANG-03) | Survey vintages, dated (S6) | The survey's own horizon, currency and basis; forecast optimism | S9b | Registered (source gap); a `REMOVED` candidate at S9b if M-4 stays unresolved |
| CMA-7 | Auto-blend (confidence-weighted CMA-1 … 6) | ANG Exh. A.2 | The six methods' estimates and confidence scores (UE-5) | Only after UE-6; in Exh. 6 the auto-blend is not the equal-weighted mean of the five methods shown (V-7) | S9b | Registered |

**What the third-party code does** (`S4_GITHUB_IMPL_REVIEW.md` §5.1, `VERIFIED-SOURCE`, code read; the code is not executed here):

| ID | Formula in the code | Confidence in the code (a placeholder) | Verdict recorded there |
|---|---|---|---|
| CMA-1 | r_f,now + 12 · mean(r − r_f) over the history | logistic(IR) | ADOPT-WITH-FIX: geometric or arithmetic, and the horizon, declared |
| CMA-2 | As CMA-1 over the months in the current regime (at least 12), else the full history with a penalty | regime confidence × sample factor | ADOPT-WITH-FIX: the regime history must be point-in-time; a small sample disclosed |
| CMA-3 | π = δΣw_mkt with δ = 2.5 | w_i / max w | FIX: π is an excess return (I-4) |
| CMA-4 | dividend yield + buyback yield + g + Δvaluation | fixed, by a proxy flag | ADOPT-WITH-FIX: Grinold & Kroner as the primary (checklist M-2); the growth proxy disclosed |
| CMA-5 | earnings yield from CAPE | 1 − CAPE percentile | FIX: an earnings yield is approximately a **real** return; convert to the common basis |
| CMA-6 | the survey value | decays with months of staleness | ADOPT-WITH-FIX: the survey source is unresolved (M-4) |
| CMA-7 | Σ cᵢeᵢ / Σ cᵢ; confidence Σ cᵢ² / Σ cᵢ | — | ADOPT-WITH-FIX: the auto-blend is the deterministic fallback (05 R2) |

The code bounds excess (CMA-3), real (CMA-5) and nominal total (the others) candidates together by [min, max]. That is the defect invariant I-4 forbids (§5.1, `VERIFIED-SOURCE`).

**Leads beyond ANG** (each recorded elsewhere; listed here so that the dependency structure is complete):

| ID | Lead | Where recorded | Type | Notes | Stage | Status |
|---|---|---|---|---|---|---|
| CMA-L1 | Bayes–Stein expected returns | EQ-MVO-E2 (Jorion 1986, `EXTRACTED · VERIFIED`); `S4_MVO_FOUNDATION.md` l. 167 | M.CMA estimator | The predictive covariance of EQ-MVO-E2 is a risk object: **`RELOCATED` to S10** (owner decision S415-D3; reason: wrong layer. A split of responsibility, not of method: both parts keep their common lineage in EQ-MVO-E2 and Jorion 1986, so S9b and S10 can consider joint estimation) | S9b | Lead |
| CMA-L2 | Damodaran's implied ERP and country risk premiums | RQ-12 (owner, deferred lead, 2026-11-07); S6 lead l. 74 | Implied-ERP variant (CMA-4/5 family) | The latest vintage; rating-based and CDS-based estimates kept apart; country exposure by look-through, not domicile; USD over a US riskless rate, so conversion under ADR-0027 D5; dated past vintages for tests (S7) | S9b | Lead |
| CMA-L3 | Fair-value expected returns from growth and inflation; error-correction | RON-12 (`S4_BOOK_REVIEWS_2026-11-13.md`; Roncalli 2013 pp. 40–44) | Convergence path (HG-2) | `PARTIAL` in that review, which links it to CMA-4 | S9b | Lead |
| CMA-L4 | Carry | ANG review R-10b (RQ-12); Koijen et al. 2018 (to obtain; source inventory §28) | Short-end building block; also a signal family (RQ-28) | Subject to S7 and owner decision D-D; an input to the S5 hedging policy (RQ-07) | S9b, S9c | Lead |
| CMA-L5 | Parametric curve: a short-run view decaying to a long-run anchor by a rule in code | ESC-1 (RQ-12) | Combination method across the grid | A candidate within the grid, not a replacement for it | S9b | Lead |
| CMA-L6 | Bottom-up method | ESC-5 (RQ-12) | M.CMA | Enters only through the research lane (ADR-0024 §1) | S9b | Lead |

**Not CMA methods, listed because they consume CMAs:**
- **SCH-2**, the implied-return diagnostic (reverse optimisation of each candidate and of the current portfolio against S9's CMAs; relative scale only): type M.DIAGNOSTIC. **`RELOCATED` to S4.16** (owner decision S415-D3; reason: a diagnostic of portfolios, not a belief; its method is S4.16's). μ enters only through CMA-3, as SCH-2 itself states.
- **The asset-class evidence panel** (`S4_SCORING_PEER_METHODS.md` §9.6: "its content belongs in S4.15"). Candidate columns: each method's estimate at each grid point in use; the final estimate and its [min, max]; the dispersion class; confidence; units (ADR-0027 D5); the regime state; the TSMOM state (SIG-2); carry (CMA-L4); valuation (CAPE, P/E); volatility under the authoritative risk model for that problem, with its horizon (ADR-0027 D3). Column order and display: S9c, S14, S8.

**Non-equity classes (ANG-28; `S4_ANG_ADAPTATION.md` B-30).** ANG's judge is used by the equity asset-class agents only (p. 37), and Exh. 6 covers equities and REITs. Method sets for fixed income, cash, gold and commodities are specified in S9b from primary sources. Recorded so far:
- **fixed income:** the third-party code's candidate (yield, roll-down, spread, expected default loss), ADOPT-WITH-FIX: roll-down uses modified duration, not maturity; the spread-carry and default-loss treatment needs a source (`S4_GITHUB_IMPL_REVIEW.md` §5.3);
- **cash:** the current cash yield as a proxy, with the horizon mismatch disclosed (§5.4);
- carry for bonds (yield plus roll-down minus financing) and for currency (R-10b);
- the Norges Bank published policy-rate path and SSB series for the Macro role (R-22);
- ANG's lecture lists credit-, cash- and real-assets-analysis skills (s27).

Gold and commodities have no recorded method. `OPEN` → S9b.

## 3. Combination and judge

**Deterministic combination:** CMA-7 at each grid point, over the methods valid there (HG-2), after basis conversion (UE-6).

**Judge (RQ-12: whether a bounded LLM judge is permitted is still `OPEN`).** ANG's judge (Exh. A.2 p. 39; `S4_ANG_BASELINE.md` l. 181–197):
1. dispersion class: tight below 3 pp, moderate 3–6, wide above 6;
2. regime logic (UE-1);
3. valuation context (UE-3);
4. signal alignment (UE-2);
5. select one, set custom weights, or blend;
- constraint: the final estimate lies in [min_method, max_method].

**Preconditions and limits already recorded:**
- candidates on one basis before the bound (RQ-12, 2026-10-07; I-4);
- "conviction" is a code-derived dispersion class, never the agent's own (RQ-12);
- bounded at each grid point (ESC-1);
- the agent's part: a choice among the code-computed candidates at each grid point, with a written rationale (05 R1); otherwise the deterministic combination applies; support from requested deterministic analyses (ADR-0027 D4 point 4, r4, PROPOSED) and from flagged, unverified evidence (RQ-34) (ESC-5);
- overreaction guard: no single text item may move a bounded judgement beyond a pre-set share of its range (ANG review R-9(a), RQ-11);
- assessor and assessed on different LLM families (ESC-3; RQ-56, RQ-10);
- the pattern recorded for S9b from the third-party code (ADOPT; `S4_GITHUB_IMPL_REVIEW.md` §5.2): a mandatory tool sequence; the deterministic checks as tools; a two-layer range gate (clip in the loop, halt on the persisted file); the deterministic fallback. Its thresholds are the paper's illustrations, not defaults;
- judge evaluation sources: Zheng et al. 2023 (MISSING, located, open) and Du et al. 2023 (MISSING, located, open); source inventory §5.

**Confidence scores.** ANG reports a confidence score for each method (`S4_ANG_BASELINE.md` l. 106); the third-party code's scores are placeholders (table in §2). They set CMA-7's weights (UE-5) and, if adopted, Ω for Black–Litterman (IDZ-1, to be confirmed when CMA confidences are specified; `S4_MVO_FAMILY.md` l. 276). Definition per method: `OPEN` → S9b.

## 4. Horizon grid (ESC-1)

ANG shows CMAs for a single 3-year horizon (Exh. 6 p. 17). ESC-1 replaces this with a declared grid per asset class, independent of any investor, and sends "grid points, validity ranges and the check's thresholds" to S4.15 and S9b. The items:

| ID | Item | What S4.15 records | Fixed at |
|---|---|---|---|
| HG-1 | Grid points per asset class | Candidates to choose from: a short point for tactical use (RQ-17); 3 years (ANG's horizon); 5 and 10 years; a long-run anchor for goal horizons (`DER.horizon_per_portfolio`). The set must cover every horizon a consumer declares (UE-10) | S9b |
| HG-2 | Validity range of each method | Proposed below | S9b |
| HG-3 | Cross-horizon consistency check | The implied forward return between adjacent points, with outlier flags (formula below) | Thresholds: S9b |
| HG-4 | One basis at every point | ADR-0027 D5; R-10a(2)(i) | S9b |
| HG-5 | Cumulative equals compounded path | R-10a(2)(ii) | S9b |
| HG-6 | Uncertainty per point; parameter uncertainty widens long-horizon bands | R-10a(2)(iii); Pástor & Stambaugh 2012 and Barberis 2000 (to obtain) | S9b |
| HG-7 | Judge bounded at each point | ESC-1 | S9b (with RQ-12) |
| HG-8 | Risk per horizon in use | Σ(h) is not linear in h under mean reversion or volatility clustering (R-10a; RQ-14) | S10 |
| HG-9 | Evaluation per horizon; few independent long-horizon observations | R-10a(4); RQ-26. Each method declares the horizon it optimises, since a curve removes the i.i.d. approximation behind 07 §5 item 2 | S7 |

**HG-2, proposed validity ranges** (`INFERENCE` unless marked; premises: each method's construction as recorded in §2, and R-10a(1), `research lead`):

| Method | Proposed range | Reason |
|---|---|---|
| CMA-1 | Long end | An unconditional mean carries no information about the current state |
| CMA-2 | Short to medium | Valid for as long as a regime state persists; durations measured at S9a |
| CMA-3 | The horizon of the Σ it consumes | UE-4: one Π per Σ(h) in use (HG-8) |
| CMA-4, CMA-5, CMA-L2 | Long end only | An implied return is an internal rate of return over the whole cash-flow path, not the expectation for any one year. Further evidence for this row is approved for batch B-2 (see the note below) |
| CMA-6 | The survey's own stated horizon only | No conversion to other points without a declared rule |
| CMA-7 | Each point, over the methods valid there | — |
| CMA-L3 | Between the ends: the convergence path | R-10a(1) |
| CMA-L4 (carry), SIG-2 (momentum), regime state | Short end | R-10a(1); for momentum see UF-2 |
| CMA-L5 | The whole grid | ESC-1 |

*Note for batch B-2:* the side session on expectations investing (2026-12-05) proposed an annotation on RQ-12 for this inventory: implied-return methods are valid at the long end only; when built from analyst forecasts they inherit forecast optimism, so the forecast source is recorded with each estimate; and they are more reliable in changes over time than across units. The owner approved it on 2026-12-06 and it is held for batch B-2 (HANDOFF §6 item 38). When B-2 is recorded, it links back here.

**HG-3, the forward return** (`VERIFIED-DERIVATION`, by compounding). With geometric per-annum expectations r(h₁) and r(h₂) at points h₁ < h₂ on one basis, the implied per-annum forward return between them is f = [(1 + r(h₂))^h₂ / (1 + r(h₁))^h₁]^(1/(h₂ − h₁)) − 1, since (1 + r(h₁))^h₁ · (1 + f)^(h₂ − h₁) = (1 + r(h₂))^h₂. The check flags f outside a declared range (thresholds at S9b). For arithmetic expectations, and for an excess return stated as a simple spread r − r_f (which does not compound), the conversion follows ADR-0027 D5 first.

## 5. Regime

ANG's Macro agent scores four dimensions (growth, inflation, monetary policy, financial conditions) with a weighted scoring in code and classifies one of four regimes with a confidence (p. 6–7; Exh. A.1; `S4_ANG_BASELINE.md` l. 70–71, l. 105). Consumers in ANG: CMA-2, the judge's rule 2, the regime-dependent weight in the vote–metric blend (S4.17) and the Meta agent's regime accuracy (S17).

| ID | Candidate | Where recorded | Stage | Status |
|---|---|---|---|---|
| RG-1 | ANG four-dimension scoring and four-regime classification | `S4_TAXONOMY.md` M.REGIME; RQ-11 | S9a | Registered. The third-party code's version (expanding z-scores, placeholder weights, threshold boxes, softmax confidence) is ADOPT-WITH-FIX as the candidate deterministic fallback; the four-regime scheme is illustrative (`S4_GITHUB_IMPL_REVIEW.md` §4) |
| RG-2 | A few hidden states estimated from the full history of many macro series; also a reference classifier | ANG review R-9(b) (Chen, Pelger & Zhu; the published version to obtain) | S9a | Lead |
| RG-3 | Factor-timing candidates | RQ-11 (discussion record of 2026-10-15); factor momentum per S48-D6 and REN-D4; the Renshaw timing models in shadow mode (REN-D5) | S9a, S9c | Registered (research lane) |
| RG-4 | Positioning descriptor from the CFTC Commitments of Traders | ANG review R-9(c) | S9a | Lead |
| RG-5 | Norwegian official series as Macro descriptors | ANG review R-22 (RQ-08, RQ-11) | S6, S9a | Lead |

**Rule already recorded:** regime states change only through deterministic scoring with hysteresis; no single text item flips a state (R-9(a)). RQ-11 itself ("whether and how") stays `OPEN` → S9a.

## 6. Risk inputs at the upstream stage (the covariance role)

- **ANG has three potential risk inputs:** the AC agents' volatility estimates, their correlation rows and the covariance agent's Σ. ANG does not say how they are reconciled (ANG-33; `S4_ANG_BASELINE.md` §13.2).
- **Settled in principle by ADR-0027 D3 (PROPOSED):** one authoritative risk model per problem (universe × horizon × risk object); AC volatilities and correlation rows are evidence only (UE-8).
- **What this inventory fixes:** the CMA role produces no risk model. It consumes one, for CMA-3 (UE-4), and it shows one, in the evidence panel (UE-9). Σ for each grid point in use is S10's (HG-8).
- **ANG-29** (Exh. A.1 step 2 says "correlations vs 12 other asset classes" in an 18-class universe): recorded here, as its disposition requires. Under UE-8 the rows are evidence only, so the count does not affect the structure.
- Security-level risk models (ANG review R-13: Barra-type, IPCA, PCA or RP-PCA, matrix completion) → S10 (RQ-14).

## 7. Signals

**Asset-class level** (inputs to the judge's rule 4, the evidence panel and the short end of the grid):

| Signal | Record | Use recorded so far | Stage |
|---|---|---|---|
| SIG-2 TSMOM, variants F and T (trend filters) | `S4_MOMENTUM.md` | Construction specified; admitted uses open (ANG-23; ADR-0026 §8) | S9, S13d for timing use |
| SIG-1 relative momentum across asset classes | `S4_MOMENTUM.md` (AMP 2013) | As above | S9c |
| Carry (CMA-L4) | ANG review R-10b | Candidate family (RQ-28) | S9b, S9c |
| Valuation (CAPE, P/E) | ANG Exh. A.2 rule 3 | Judge input (UE-3); CMA-5 input | S6, S9b |
| Mean reversion | RQ-35; family T3 (`S4_DOWNSTREAM_INVENTORY.md`) | Family question first | Stays with RQ-35, family T3 (S4.8's annotation on ANG-23) |
| Positioning (RG-4) | ANG review R-9(c) | Regime descriptor | S9a |

**Security level** (the security sleeve; S9c–d):

| Item | Record | Status |
|---|---|---|
| Renshaw multifactor composite: 18 signals, four factor scores, the dynamic multifactor score, EQ-MAP-5; three timing models in the research lane, shadow mode | `S4_SCORING_RENSHAW_ANG.md` (REN-D1 … D7) | Reference specification; only the construction adopted (REN-D1). **Folded in here** as its §12 asks: S4.20 contracts, S4.24 fixtures, S6 data map, S7 pre-registration follow |
| Sørensen value and momentum definitions | `S4_SCORING_SORENSEN.md` | Replaced by Renshaw for value and momentum factor scores (REN-D2); kept as the 0–100 display transform and as a reproduction oracle |
| SIG-1 XSMOM; SIG-1/R residual; SIG-1/F factor momentum | `S4_MOMENTUM.md` | Construction specified |
| Peer scores: Greenblatt, O'Shaughnessy, quality family | `S4_SCORING_PEER_METHODS.md` §6, §8 | Candidates for the S9c grid; decision protocol D-1 … D-7 |
| Text-derived firm topic exposures (NWS-2) | `S4_NEWS_LITERATURE_2026-11-15.md` | Candidate (RQ-28) |
| Shallow nonlinear aggregation with the Renshaw linear composite as control | ANG review R-11 (RQ-32) | Candidate; tuning counts as trials (RQ-37) |
| Analyst revisions | REN-D6 | Missing until a licensable, dated source (S6) |
| The code-computed DCF (AlphaAgents note) and the refinement of its reverse-DCF descriptor (expectations-investing note) | Owner-settled leads held for batch B-2 (HANDOFF §6 item 38) | Not yet in the repository |

**Route to beliefs:** a security score reaches μ only through a declared mapping (UE-7). At asset-class level ANG uses signals only as alignment evidence within [min, max] (UE-2); see UF-2.

## 8. Findings (what the structure leaves open)

| ID | Finding | Label | Goes to |
|---|---|---|---|
| UF-1 | CMA-3 needs Σ, so the risk role runs before CMA-3 for each grid point in use. ANG runs the covariance agent in parallel with the AC agents (`S4_ANG_BASELINE.md` l. 121), which fits only if CMA-3 uses another Σ. ADR-0027 D3 point 1 lists the consumers of the authoritative model (PC methods, CRO, Policy Statement checks, cards, Portfolio Map, learning records) but not the CMA role. Proposed: CMA-3 consumes, by ID, the authoritative Σ of a declared equilibrium problem (universe × grid point × Σ; ADR-0027 D3 point 1), with w_mkt on the same universe, units and asset order. Because A.CMA is investor-independent (ESC-1), that universe may differ from a PC problem's; the relationship is then declared, never a silent substitution of one Σ for another | `INFERENCE` (premises: EQ-BL-1; ADR-0027 D3 points 1 and 6; ESC-1) | S9b, S10; a note for the ADR-0027 decision at G4 *[2026-12-07]* Recorded in ADR-0027 r5, D3 point 1 (S42-D6); still PROPOSED, not accepted, decided at G4 |
| UF-2 | No route is recorded from an asset-class signal to an asset-class CMA. R-10a puts momentum at the short end; ANG uses signals only as evidence within [min, max]. Either a declared asset-class mapping (M.MAPPING; RQ-33) or a declared CMA method is needed before momentum or carry can set a short-end point | `INFERENCE` (premises: ANG-23; R-10a; M.MAPPING) | S9b, S9d |
| UF-3 | If CMA-3 is in the auto-blend and PC-B2 uses Π as its prior with views from the same CMAs (S47-D1), the equilibrium informs both the prior and the views. The roles are kept distinct (`S4_MVO_FAMILY.md` l. 166), but this prior–view overlap is not yet handled: its effect on the posterior mean and on the views' confidences (Ω) is open | `INFERENCE` (premises: EQ-BL-1, EQ-BL-2; S47-D1; the R-7 double-counting rules of S4.9 as an analogue) | S9b, S11 |
| UF-4 | CMA-7's confidence weights, and the judge's [min, max], are per grid point over the valid methods only, so the set of methods differs by point (HG-2) | `INFERENCE` | S9b |
| UF-5 | Basis conversion is a step of its own between the methods and the bound: versioned, and logged in the run manifest (UE-6). CMA-L2 is the clearest case (USD over a US riskless rate). A second conversion follows A.CMA: the grid is investor-independent (ESC-1), while μ for a PC problem is in excess of that investor's after-tax cash rate (S46-D1). The reference rate A.CMA itself is stated in, and the conversion method, are not fixed here. ADR-0027 D5's declared fields do not include the total/excess basis or the reference rate (RQ-12, 2026-10-07, lists total/excess) | `INFERENCE` (premises: ADR-0027 D5; RQ-12; S46-D1; ESC-1) | S9b, S4.20; a note for the ADR-0027 D5 decision at G4 *[2026-12-07]* Recorded in ADR-0027 r5, D5 points 1 and 5 (S42-D2); still PROPOSED, not accepted, decided at G4 |
| UF-6 | Three of the four classical sources for CMA-4 and CMA-5 are missing, and CMA-6 has none (M-4). These methods cannot be specified at S9b until the sources are obtained | Source status (§9) | S9b (obtain with per-item permission) |
| UF-7 | The judge's rules 2–4 depend on regime, valuation and signals, so its inputs carry those stages' staleness and provenance (ADR-0012 §2). A stale input must be visible in the judge's evidence packet | `INFERENCE` | S4.20, S9b |
| UF-8 | Learning consumes A.CMA per grid point and A.REGIME (ANG's Meta agent: regime accuracy, rank correlation of expected returns, signal hit rates). Forecast Records therefore need the grid point and the basis | `INFERENCE` (premises: `S4_ANG_BASELINE.md` l. 117; ESC-1) | S17, S7 |

## 9. Sources

| Source | Status | For |
|---|---|---|
| Merton 1980 | AVAILABLE | CMA-1 |
| Black & Litterman 1992 | AVAILABLE | CMA-3 |
| Jorion 1986 | Read (EQ-MVO-E2 verified) | CMA-L1 |
| Gordon 1959 | MISSING (JSTOR; a third-party academic copy is listed in the acquisition checklist) | CMA-4 |
| Grinold & Kroner 2002 | MISSING (full text on third-party mirrors only; the mirror copy's identity unconfirmed) | CMA-4 |
| Campbell & Shiller 1998 | MISSING (paywalled) | CMA-5 |
| Survey or consensus source | Not identified (M-4) | CMA-6 |
| Zheng et al. 2023; Du et al. 2023 | MISSING, located, open | Judge |
| Koijen et al. 2018, "Carry" | To obtain (source inventory §28) | CMA-L4 |
| Chen, Pelger & Zhu, published version | To obtain | RG-2 |
| Pástor & Stambaugh 2012; Barberis 2000 | To obtain | HG-6 |
| Damodaran data | Lead (S6 lead l. 74) | CMA-L2 |

Nothing is downloaded in S4.15 (owner decision S415-D4). Each source is obtained and verified at the stage that uses it, before it is cited as evidence, with the owner's permission per item. A missing source is not evidence, and the candidates it supports keep their current status.

## 10. Handed forward

| To | Item |
|---|---|
| S9a | RG-1 … RG-5; durations for CMA-2's validity (HG-2); hysteresis rule (R-9(a)) |
| S9b | CMA-1 … 7 and CMA-L1 … L6 specified from primaries, with the third-party code's fixes (§2); confidence definitions; HG-1 … HG-7; non-equity method sets (ANG-28; fixed income and cash candidates); the judge pattern (§3); UF-1 … UF-7; the RQ-12 judge decision |
| S9c | Asset-class signal families (carry, momentum); the security-level list of §7; the evidence panel's columns (with S14, S8) |
| S9d | UF-2 (an asset-class mapping or method); EQ-MAP-1 … 5; aggregation (R-11) |
| S10 | Σ(h) per grid point in use (HG-8); UF-1; CMA-L1's predictive covariance; security risk models (R-13) |
| S11 | UF-3 (the prior–view overlap of the equilibrium) |
| S4.16 | SCH-2 as a diagnostic |
| S4.17 | The regime-dependent blend weight (A.REGIME as an input to deliberation) |
| S4.20 | Typed contracts: A.CMA with grid point and units; the conversion step (UF-5); staleness in the judge's packet (UF-7) |
| S6 | Data for every method and descriptor here; dated vintages (CMA-6, CMA-L2) |
| S7 | Per-horizon evaluation (HG-9); judge evaluation; the Renshaw pre-registration; UF-8 (with S17) |
| S17 | Forecast Records per grid point (UF-8) |
| G4 | UF-1 and UF-5 as notes for the ADR-0027 decision (D3, D5) |

## 11. Owner decisions (2026-12-07)

| ID | Decision |
|---|---|
| S415-D1 | **Content accepted; S4.15 DONE.** After an independent review, the owner approved corrections A-1 … A-5: the investor-specific cash-rate conversion after A.CMA (UE-10, UF-5, the diagram); the declared equilibrium problem for CMA-3 (UF-1); the domain of the HG-3 check; UF-3 restated as a prior–view overlap; the §10 rows for UF-6 … UF-8. The proposed clarification on EQ-MAP-5 was withdrawn (REN-D3 already covers it). The exit criterion, "Dependency structure fixed", is met. Acceptance does not accept ADR-0027, which stays `PROPOSED`, and the items in §8 and §10 stay open at their destinations |
| S415-D2 | **EI-R2 described, not recorded here.** The note in §4 stands; batch B-2 records EI-R2 and links back to §4 (HANDOFF §6 item 38) |
| S415-D3 | **Two relocations.** The predictive covariance of CMA-L1 → S10, as a candidate risk object: a split of responsibility, not a claim that the two parts are independent; the common lineage (EQ-MVO-E2; Jorion 1986) is kept, and the predictive covariance is not selected as the authoritative risk model. SCH-2 → S4.16, as a portfolio diagnostic; the relative-scale limitation and its distinction from CMA-3 stay; its method is S4.16's |
| S415-D4 | **Sources: none downloaded now.** Each missing source is obtained and verified at the stage that uses it, with the owner's permission per item. Missing sources are not evidence, and the candidates they support keep their current status |

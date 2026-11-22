# S4 record — reviews of four owner-supplied books (2026-11-13)

**Document status:** DRAFT (review record; nothing adopted; addendum 2026-11-15 in §8) · **Basis:**
- owner request 2026-11-13: review four uploaded books fully, identify the sections relevant to the engine and to how the agents operate (risk contributions, implied returns, VaR and other relevant sections), approach them critically, and give a fit verdict per section;
- review rules: every upload gets FITS / PARTIAL / DOES NOT FIT (S4 plan §E); source authority per S4 plan §E.1; claim labels per 02 §A as extended by ADR-0028.

**Status effect:** none. No method, roster entry, equation, decision or open question changes. The books are review inputs. Scherer and Roncalli are SECONDARY wherever a primary paper exists (S4.0 status classes); Tharp's books are practitioner material, a research lead only (§E.1). Each finding is routed to the stage where it would be considered (§6).

**Labels:** a statement of what a book says is `VERIFIED-SOURCE`, scoped to that book and page. A book's account of another paper is `VERIFIED-SECONDARY` for that paper. Mappings to the engine and assessments are `INFERENCE`.

**Copyright:** no text is reproduced; content is paraphrased and cited by printed page. Local copies stay outside the repository (HANDOFF §9).

## 0. Identity and reading coverage

| Source | Copy in hand (md5 of PDF) | Pages | Authority class | Coverage |
|---|---|---|---|---|
| Scherer, B. (2010), *Portfolio Construction and Risk Budgeting*, 4th ed., Risk Books (Incisive Media), ISBN 978-1-906348-35-9 | Owner upload (zip), `ed5de9f405f3` | 498 PDF pages; printed page = PDF page − 19 | SECONDARY (methodological textbook) | Read closely: chs. 1–8, 10–13. For substance: ch. 15. Skimmed (out of scope): chs. 9, 14, 16 |
| Roncalli, T. (2013), *Introduction to Risk Parity and Budgeting*, Chapman & Hall/CRC Financial Mathematics Series | Owner upload (zip), `603da0080a23` | 430 PDF pages; printed page = PDF page − 31 | SECONDARY (textbook; ch. 2 rests on the author's papers, including Maillard, Roncalli & Teïletche 2010, the PC-C2 primary) | Read closely: chs. 1–2. For substance: chs. 3, 5.2, 6 and the conclusion. Skimmed: ch. 4, appendices |
| Tharp, V. K., *Trade Your Way to Financial Freedom* (first edition; the scan has no copyright page; the foreword cites fund returns for 1996–97) | Owner upload (zip), `c8eb492bdcb0` | 183 PDF pages, two book pages per PDF page; cited by chapter and the printed pages of its contents list | Practitioner material; IDENTITY UNCONFIRMED (edition) | Read: chs. 1–4, 6, 9, 11–13. Skimmed: chs. 5, 7, 8, 10 |
| Tharp, V. K. (2008), *Van Tharp's Definitive Guide to Position Sizing*, International Institute of Trading Mastery | Owner upload (zip), `bfd248a50476` | 399 PDF pages, image-only scan; printed page = PDF page − 19 | Practitioner material | Read: chs. 1–4, 7–11, 14–15. Skimmed: chs. 12–13, 16–19. Read via local offline OCR (Apple Vision); some tables are garbled, so only qualitative content is used |

Each archive was extracted into its own empty scratch directory. Nothing in the archives was executed.

## 1. Scherer (2010)

### 1.1 Position of the book

`VERIFIED-SOURCE` (pp. xiv–xvi, 26–28):
- Risk budgeting and optimisation are the same exercise when budgets are derived from a risk–return trade-off.
- Showing results as risk contributions is presentation with educational value.
- Budgets imposed without the return side over- or under-diversify.

`INFERENCE`: the thesis presupposes credible expected returns. Scherer's own appendix on estimation error (pp. 39–40) shows how weak sample means are, and that weakness is why the engine keeps risk-based methods. His critique of imposed budgets is read as a **condition** (justified only when μ is not credible), not as a verdict against PC-C2.

### 1.2 Risk contributions (MCTR, PCTR) — FITS (already established)

`VERIFIED-SOURCE`:
- **Definitions** (pp. 20–21):
  - The marginal contribution is the asset's beta to the portfolio times portfolio volatility.
  - Weighted marginal contributions add up to volatility.
  - Percentage contributions are weight × beta and add up to one.
  - At the unconstrained minimum-variance portfolio all marginal contributions are equal.
- **Concentration** of percentage contributions is not a defect in itself; diversification is not a goal in its own right (pp. 4–5, 21).
- **Factor contributions** (pp. 42–43).
- **Funding** (pp. 352–358): every decomposition assumes how a position is funded (cash, benchmark or explicit trades). A trade-level covariance matrix decomposes risk by decision. Many decompositions fit the same active weights, so the chosen one must mirror the decision process.

**Engine** (`VERIFIED-SOURCE`, repository):
- EQ-RS-1 (same Euler identity);
- EQ-DIAG-6 (CRO);
- ADR-0012 (marginal risk contribution in scoring);
- S4_PLAN §J (candidate risk-contribution view);
- PC-C2 and PC-D3 (contributions as the objective);
- the S412-D4 funding-report lens for the Total Portfolio Approach.

**Adds** (`INFERENCE`): see SCH-1 and SCH-4.
- Distinguish contributions **as objective** (PC-C2, PC-D3) from contributions **as diagnostic** (every candidate, the CRO).
- A diagnostic is only interpretable with five declarations: risk measure, basis (absolute or active against the anchor), funding convention, aggregation level (instrument, asset class, factor, currency) and units (ADR-0027 D5).
- Marginal figures are local (also Roncalli, §2).

### 1.3 Implied returns (reverse optimisation) — FITS as a diagnostic

`VERIFIED-SOURCE`:
- **The identity** (p. 22): if a portfolio is optimal, each asset's implied excess return equals the portfolio's Sharpe ratio times its marginal contribution. This is portfolio mathematics; it is an equilibrium statement only for the market portfolio.
- **Uses** (pp. 23–26): compare implied with forecast returns to find over- or under-spent risk; the "portfolio factory", where one set of implied returns is used for every client with that client's own constraints.
- **Caution** (pp. 24–25, 134–135): implied views of constrained portfolios are distorted. Long-only caps negative views.
- **Distortion by constraint** (pp. 382–385): the constraint multipliers decompose it.
- **Black–Litterman** as a Bayesian special case, with factor and alpha views (pp. 179–189), and a prior allowing deviations from the CAPM (pp. 184–185).
- **Under utility and scenario optimisation** (pp. 283–286), implied returns depend on risk aversion and skew.
- **Implied manager alphas** (p. 311) and implied market moves per trade (p. 357).

**Engine:**
- EQ-H-2a (reverse optimisation);
- EQ-BL-1 (equilibrium returns);
- PC-B2 and CMA-3;
- the belief-versus-construction role boundary (`S4_MVO_FAMILY.md` l. 166).

**Adds** (`INFERENCE`; SCH-2): an implied-return diagnostic for every candidate and for the investor's current portfolio, compared with S9's CMAs, with three rules:
1. constraint distortion is handled or labelled;
2. only relative values are meaningful unless the scale is pinned;
3. implied returns reach μ only through a governed CMA (CMA-3), otherwise the reasoning is circular.

### 1.4 VaR, CVaR and lower partial moments — FITS, with firm limits

`VERIFIED-SOURCE`:
- **Under normality** (pp. 26–28), marginal and component VaR are fixed multiples of the volatility contributions, so VaR budgeting adds no information.
- **Problems with VaR budgeting:** standalone VaRs don't add up; they ignore correlation; budgets chosen without the return side are inefficient; VaR ignores losses beyond the quantile.
- **As an optimisation objective** (pp. 293–297), VaR is non-subadditive (it can favour concentration) and non-convex.
- **CVaR** is coherent and solvable as a linear program, but its solutions concentrate and it depends on scenario quality.
- **Gaming:** risk measures can be gamed, VaR for instance by writing out-of-the-money puts (p. 15).
- **Lower partial moments:**
  - the threshold is the investor's goal (p. 86);
  - estimation error is much larger than for variance (pp. 92–96);
  - they matter only under persistent skew (pp. 97–100).
- **Time scaling:** square-root-of-time scaling fails under autocorrelation (pp. 338–339).

**Engine:**
- the ANG CRO reports VaR (`S4_ANG_BASELINE.md` l. 109);
- EQ-DIAG-2;
- PC-D1, PC-D3 and PC-B5;
- COV-24, with BCP-5.

**Adds** (`INFERENCE`; SCH-3): VaR as a **reported** metric only, always paired with ES. Method, horizon, confidence level and NOK basis are declared. VaR is never a PC objective or the unit of a risk budget.

### 1.5 Other sections

| Section (printed pages) | Engine link | Verdict · argument (`INFERENCE`) |
|---|---|---|
| Two-fund separation as a consistency test (pp. 2–3) | EQ-SPLIT-1, S47-D6 | **FITS.** Supports the existing separation of the risky mix from the cash split |
| Ranks and sorts as implicit diagonal-covariance optimisation; centroids from rank order (pp. 8–9) | S9d mapping from scores to μ; ADR-0012 | **PARTIAL.** A research lead |
| Mean–variance as an approximation to utility; gaming of risk measures (pp. 14–15) | RQ-02; PC objectives | **FITS** as a principle |
| Horizon effects; growth-optimal (log-utility) portfolio is aggressive (pp. 16–18) | D.1 candidate "Growth-optimal / Kelly" | **FITS.** Supports the recorded caution |
| Positive-definiteness repair; random-matrix limits, with the largest correlations underestimated (pp. 29–32) | S4.13 COV-13/14; RQ-14 | **FITS.** Covered; adds a caution for long-only risk |
| The inverse covariance matrix explains error maximisation (pp. 32–33) | EQ-MVO-5 | **FITS** (explanatory) |
| Outside wealth; human capital and the life cycle (pp. 33–39, 64–66) | RQ-57 (DEFERRED) | **DEFERRED** (SCH-13) |
| Universe defined by correlation clusters (pp. 51–55) | S5; PM-5; PC-C3 | **PARTIAL** |
| Unsmoothing illiquid returns (pp. 55–58) | COV-22 | **FITS.** Covered; the book gives a method |
| Correlations in unusual times (pp. 58–61) | S10 stress | **FITS** (a CRO stress diagnostic) |
| Factor-model types; the author prefers time-series risk models (pp. 61–63, 100–101) | S10 factor model | **PARTIAL.** Input to S10 |
| Simultaneous vs two-step asset–currency optimisation (pp. 66–71) | RQ-07 | **FITS** (SCH-6) |
| Resampling critique (ch. 4, pp. 113–142; ch. 7, pp. 209–222); robust mean–variance as shrinkage, and norm constraints (ch. 5, pp. 143–164) | PC-B4, PC-B3; D.1 "norm-constrained MVO" | **FITS** as critique (SCH-9) |
| Series of different lengths: combined-sample estimation (pp. 192–197) | S6 "ragged histories" (`S4_RISK_DEPENDENCIES.md` l. 284) | **FITS** (SCH-5) |
| Transaction costs, turnover, minimum lots, multiple accounts, rebalancing, trade scheduling (ch. 8, pp. 223–262) | S13a/b/e; RQ-18, RQ-44 | **FITS** (SCH-7). Trade scheduling is low for retail sizes |
| Scenario optimisation, CVaR (ch. 10, pp. 281–306) | PC-D1; S10 scenarios | **FITS** |
| Core–satellite active-risk budgeting (ch. 11, pp. 307–336) | Tilts relative to the anchor; security sleeve | **PARTIAL.** Manager selection is out of scope |
| Tracking error; dual benchmarks (pp. 337–352) | S4.10; D.1 "benchmark-relative MVO / minimum tracking error" | **FITS** |
| Trading bands set jointly within one tracking-error budget (pp. 358–360) | S13c; ADR-0026 §5 interim limits | **FITS** (SCH-8) |
| Cost of each constraint from its multiplier (ch. 13, pp. 382–385) | S4.16; S14 | **PARTIAL** (SCH-10). The 120/20 mechanics do not fit |
| Portfolio distance (squared tracking error) and a test of difference (pp. 124–127) | S4.16 duplicate detection; S4.14 OD-7 | **FITS** (SCH-11) |
| Long-horizon choice under predictability (ch. 15, pp. 417–438) | P-STRAT; RQ-11 | **PARTIAL / DEFERRED** |
| Options and CPPI (ch. 9); fee incentives (ch. 14); asset-manager business risk (ch. 16) | — | **DOES NOT FIT** (SCH-14) |

### 1.6 Assessment (`INFERENCE`)

- **Strengths:** decision-theoretically rigorous, sceptical of fashionable heuristics, and most results are derivable.
- **Limits:**
  - dated 2010, with small or simulated examples and an institutional perspective;
  - "robust optimisation adds nothing" is shown only for mean uncertainty in his setup.

## 2. Roncalli (2013)

**Position** (`VERIFIED-SOURCE`, pp. i–vi, 299–300):
- Markowitz's failures in 2008 came mostly from the inputs.
- Risk parity is a heuristic that deliberately drops the return dimension.
- Choosing the universe and the budgets remains the investor's job.
- Risk parity is risk management, not a performance engine.

| Section (printed pages) | Engine link | Verdict · argument (`INFERENCE`) |
|---|---|---|
| Black–Litterman implied premia from a current allocation; δ from a target Sharpe ratio; τ from a tracking-error target (pp. 22–26) | PC-B2, CMA-3 | **FITS** (RON-11) |
| Covariance estimators: Hayashi–Yoshida for asynchronous prices, GARCH, factor models (pp. 27–40) | COV-23 | **FITS.** Another option for COV-23 (RON-7) |
| Expected returns by horizon; fair value from growth and inflation; error-correction models (pp. 40–44) | S4.15; CMA-4 | **PARTIAL.** Lead (RON-12) |
| Regularisation; the optimiser loads on the smallest-eigenvalue directions; weight bounds act as covariance shrinkage (Jagannathan–Ma) (pp. 44–70) | S4.13; EQ-MVO-5 | **FITS.** Context, no change (RON-8) |
| Coherent risk measures and the Euler principle (Euler needs a degree-1 measure: volatility, not variance); contributions are local (pp. 72–84) | EQ-RS-1, EQ-DIAG-6 | **FITS** (RON-1) |
| VaR and ES contributions (Gaussian, Cornish–Fisher, historical); estimator noise; kernel smoothing (pp. 84–98) | EQ-DIAG-2; PC-D3; COV-24 | **FITS** (RON-2). Consistent with BCP-5 |
| Risk-budgeting portfolios: convex formulation, existence and uniqueness (pp. 97–110); zero budgets (pp. 110–113); optimality (pp. 113–116); stability (pp. 116–119) | PC-C2; D.1 "general risk budgeting" | **FITS** (RON-3, RON-4) |
| ERC; diversification and concentration measures conflict (pp. 119–130) | PC-C2; CRO | **FITS** (RON-6) |
| Risk budgeting vs weight budgeting (pp. 130–135) | CRO; report | **FITS** (explanatory) |
| Risk factors instead of assets; duplication and "polico" invariance (pp. 135–148) | S5 (RQ-07); S10; S4.25 | **FITS** (RON-5) |
| Empirics of risk-based indexation: concentration, estimator sensitivity, factor tilts (ch. 3, pp. 151–190) | C-family; S7 | **FITS** as caution |
| Bonds (ch. 4); commodities and hedge funds (ch. 5), except sizing (pp. 254–257) | Bond ETFs only; PC-A3/A5 | **PARTIAL / low.** The sizing passage bridges to Tharp |
| Multi-asset: balanced by weight ≠ balanced by risk; implied premia of funds; leverage and the bond-rally dependence of risk parity; strategic allocation by risk budgets; economic-factor decomposition; active risk parity (ch. 6, pp. 269–297) | S14; PC-C2; P-STRAT; anchors | **FITS**, with caveats (RON-9, RON-10) |
| Appendices: algorithms, copulas, dynamic optimisation; exercises (pp. 301–376) | PC-C2 verification (Spinu in hand) | **Low** |

**Assessment** (`INFERENCE`):
- Chapter 2 is rigorous and the most useful single source for the CRO and the C-family.
- The empirical chapters cover a falling-yield period (to 2012).
- Risk parity's return case relies on leverage, which retail accounts typically do not use.
- The author writes as a practitioner-advocate.

## 3. Tharp, *Trade Your Way to Financial Freedom*

| Chapter (printed pages) | Engine link | Verdict · argument (`INFERENCE`) |
|---|---|---|
| 2, judgmental biases (pp. 17–44) | UX and agent guardrails | **PARTIAL.** A checklist not graded by evidence (THA-4) |
| 3–4, objectives before system design (pp. 45–80) | S1 Policy Statement | **FITS.** Already established (THA-1) |
| 6, expectancy and R-multiples (pp. 130–164) | RQ-35; S13d; S16 | **PARTIAL.** Only for position-dependent rules with a defined exit (THA-2) |
| 9, stops (pp. 233–253) | RQ-35; S13 "stop-loss evidence" | **PARTIAL.** A candidate rule family; evidence must come from the literature (THA-3) |
| 11, cost and opportunity (pp. 270–279) | S13a | **FITS** as a principle |
| 12, position-sizing models (pp. 280–313) | S13d/e | **PARTIAL** (see §4) |
| 1, 5, 7, 8, 10 (holy grail, concepts, setups, entries, exits) | T-9 (indicators shown under their own names) | **DOES NOT FIT.** Anecdotal; invites data snooping (THA-5) |

**Assessment** (`INFERENCE`):
- A late-1990s popular trading book: anecdotal, backtests of single systems, tied to the author's commercial courses.
- Oriented to short-horizon leveraged trading.
- It assumes the stop caps the loss (gaps break that) and that trades are independent.

## 4. Tharp (2008), *Definitive Guide to Position Sizing*

| Chapter (printed pages) | Engine link | Verdict · argument (`INFERENCE`) |
|---|---|---|
| 2, R and expectancy as mean R per trade (pp. 11–22) | Tactical evaluation | **PARTIAL** |
| 3, "System Quality Number" (pp. 23–40) | S7; RQ-09 | **DOES NOT FIT** as a metric. It is in substance a t-statistic of mean R (TPS-3) |
| 4, sample representativeness; bootstrapped drawdowns; results by market type (pp. 41–56) | S7; S15; RQ-11 | **PARTIAL.** Bootstrapping trades ignores serial dependence; market types are classified after the fact (TPS-4) |
| 7, size = cash at risk ÷ risk per unit (pp. 93–98) | 13e | **FITS** for a tactical sleeve (TPS-1). Conflates asset allocation with position sizing |
| 8, core sizing models, incl. percent-volatility (pp. 99–112) | Analogues PC-A3, PC-A5 | **PARTIAL** |
| 9, aggregate open risk ("portfolio heat"); group control; stops on active weights for benchmarked managers (pp. 113–122) | ADR-0026 §5 interim limits; S13c | **PARTIAL** (TPS-2, TPS-6) |
| 11, the "optimal" size depends on the objective; maximising average ending wealth sits near ruin (pp. 135–148) | Policy Statement; RQ-02 | **FITS** in principle (TPS-5) |
| 14, ruin and drawdown tables (pp. 187–204) | Policy Statement drawdown tolerance | **PARTIAL.** The tables depend on hypothetical distributions |
| 15, against martingale sizing, Kelly and optimal f (pp. 205–219) | D.1 Kelly candidate | **FITS.** Supports the recorded caution (TPS-5) |
| 12–13, 16–19 (fixed ratio, "market's money", software, Q&A) | — | **DOES NOT FIT / low** |

## 5. Mapping to roles (`INFERENCE`)

| Role | Relevant findings |
|---|---|
| Policy Statement / investor | THA-1, TPS-5; lower-partial-moment threshold = the investor's goal (§1.4); who sets risk budgets stays open (D.1) |
| Macro and asset-class CMA agents (S9b) | SCH-2, RON-11, RON-12; implied returns reach μ only via CMA-3 |
| Risk role (S10; ADR-0027 D3) | SCH-5, SCH-6, RON-2, RON-7, RON-8; crisis correlations; unsmoothing |
| PC agents | RON-3, RON-4, RON-10, SCH-9; evidence for the six-question test on the D.1 candidates (no adoption) |
| Adversarial Diversifier (PC-E2) | SCH-11; the Euler split of its tracking variance (SCH-1). Scherer's error-maximisation analysis supports the recorded objection that PC-E2 partly maximises estimation error |
| CRO (S4.16) | SCH-1, SCH-2, SCH-3, SCH-10, RON-1, RON-2, RON-6 |
| Peer review / CIO | SCH-2 (implied-return consistency; warning against blending views implied by constrained sleeves) |
| Trader and execution (S13; ADR-0026 §5) | SCH-4, SCH-7, SCH-8, TPS-1, TPS-2, TPS-6; sizing stays inside the mandate (the Trader cannot change w*) |
| Report (S14) | SCH-1, SCH-2, SCH-3, SCH-10, RON-9; drawdown-recovery arithmetic (Tharp) |
| Evaluation (S7, S15, S16) | SCH-12, TPS-3, TPS-4, THA-2; factor-controlled evaluation (Roncalli ch. 3) |

## 6. Findings summary

| ID | Finding (`INFERENCE` unless stated) | Handling | Stage |
|---|---|---|---|
| SCH-1 | A risk-contribution diagnostic must declare measure, basis, funding, aggregation and units. Contributions as objective ≠ as diagnostic | Candidate requirement for the CRO diagnostic contract | S4.16, S4.20 |
| SCH-2 | Implied-return diagnostic for every candidate and for the current portfolio, against S9's CMAs; handle constraint distortion; relative scale only; μ only via CMA-3 | Candidate diagnostic | S4.15, S4.16, S14 |
| SCH-3 | VaR as a reported metric only, paired with ES; method, horizon, confidence and NOK basis declared; never an objective or budget unit; no square-root-of-time scaling under autocorrelation | Candidate rule | S4.16, S10 |
| SCH-4 | Funding-dependent and trade-level decomposition of the rebalancing list | Candidate report and trade-list content | S13, S14 |
| SCH-5 | Combined-sample estimation for series of different lengths (Stambaugh, via Scherer: `VERIFIED-SECONDARY`) | Method candidate for "ragged histories" | S6, S10 |
| SCH-6 | Simultaneous asset–currency optimisation for a NOK investor | Input to the currency policy | RQ-07 (S5), S10 |
| SCH-7 | Rebalancing at minimum cost within a tracking-error budget; minimum commissions as fixed costs; joint optimisation of accounts with a fairness rule | Candidate approaches | RQ-18, RQ-44 (S13a/b/e) |
| SCH-8 | Trading bands set jointly within one tracking-error budget, reflecting skill and risk | Candidate design for tactical ranges | S13c; ADR-0026 §5 |
| SCH-9 | The author's extended critique of resampled efficiency (chs. 4, 7) and of robust mean–variance as shrinkage (ch. 5) | Recorded as SECONDARY support; PC-B3/B4 records unchanged | S7; G4 audit |
| SCH-10 | Constraint cost from constraint multipliers | Candidate diagnostic | S4.16, S14 |
| SCH-11 | Portfolio distance (squared tracking error) and a test of difference with low power | Input to the duplicate-detection metric | S4.16 (S4.14 OD-7) |
| SCH-12 | Monte Carlo out-of-sample tests with a known truth; results depend on the chosen truth | Candidate complement to walk-forward | S7 |
| SCH-13 | Outside wealth and human capital change optimal risky holdings | Lead | RQ-57 (DEFERRED) |
| SCH-14 | Options and CPPI, fee incentives, asset-manager business risk | Out of scope | — |
| RON-1 | Euler needs a degree-1 risk measure (volatility, not variance); contributions are local | Reporting and wording rule | S4.16, S14 |
| RON-2 | ES contributions are much less noisy than VaR contributions | Candidate rule | S4.16, S10 |
| RON-3 | A risk-budgeting portfolio is the mean–variance portfolio for implied premia proportional to marginal risk; choosing budgets is choosing implied returns | Evidence for SCH-2 and the D.1 candidate | S4.16; D.1 |
| RON-4 | Zero budgets yield multiple solutions; budgets must be strictly positive | Constraint on any future specification | D.1 (if specified) |
| RON-5 | Asset-level risk budgets fail duplication and "polico" invariance; overlapping ETFs; factor risk parity may have no long-only solution | Input to universe partition, risk model and Portfolio Map | S5 (RQ-07), S10, S4.25 |
| RON-6 | Diversification and concentration measures conflict; report several | Candidate rule | S4.16 |
| RON-7 | Hayashi–Yoshida estimator for asynchronous prices | Option for COV-23 | S10 |
| RON-8 | Weight bounds act as covariance shrinkage; the optimiser loads on the smallest-eigenvalue directions | Context; no change | — |
| RON-9 | Balanced by weight ≠ balanced by risk; implied premia of funds | Report content | S14 |
| RON-10 | Risk parity's return case relies on leverage; evidence is from a falling-yield period | Evaluation context | S7 |
| RON-11 | Black–Litterman calibration: δ from a target Sharpe ratio, τ from a tracking-error target | Calibration lead | S4.15 (CMA-3); PC-B2 |
| RON-12 | Fair-value expected returns from growth and inflation | CMA lead | S4.15 |
| THA-1 | Objectives before system design | Consistent with S1; no action | — |
| THA-2 | Expectancy and R-multiples, only for position-dependent tactical rules with a defined exit | Evaluation lead | RQ-35, S13d, S16 |
| THA-3 | Stop rules as a candidate family; evidence must come from the literature | Lead | RQ-35; S13 |
| THA-4 | Checklist of judgmental biases | Low-weight lead | S8 UX |
| THA-5 | Trading lore: holy grail, concepts, setups, entries | Out of scope | — |
| TPS-1 | Fixed-fractional sizing (cash risk ÷ unit risk) | Candidate for a tactical sleeve | S13e |
| TPS-2 | An aggregate open-risk cap, expressed in CRO risk units rather than stop distances | Input to interim limits | S13; ADR-0026 §5 |
| TPS-3 | The "System Quality Number" is in substance a t-statistic | Use standard statistics and multiple-testing control | S7 (RQ-09) |
| TPS-4 | Bootstrapped drawdown distribution of trade outcomes (ignores serial dependence) | Lead | S7, S15 |
| TPS-5 | The "optimal" size depends on the objective; Kelly and optimal f rejected | Supports the D.1 Kelly caution | — |
| TPS-6 | Stops on active weights for benchmarked portfolios | Lead for tactical tilts around the anchor | S13c |

**Owner decisions raised:** none.

## 7. Reviewer's limits (`INFERENCE`)

- **Novelty.** Scherer and Roncalli match the engine largely because it already contains their core methods (EQ-RS-1, Black–Litterman, CVaR, ERC). Their contribution is conventions, cautions and diagnostics, not new methods.
- **Disagreement between the books.** Scherer (derived budgets) and Roncalli (risk parity as a reasonable heuristic) disagree. This is recorded as a condition on how credible μ is. Nothing here resolves it; S7 judges methods.
- **Coverage** is stated in §0. The OCR of the 2008 Tharp book garbles tables, so no table figure is used.
- **Age.** All four books predate parts of the engine's literature and the 2022 bond sell-off.

## 8. Addendum 2026-11-15: Scherer ch. 2 §2.1–2.3 and §4.4 in depth

**Basis:** owner request 2026-11-15, asking for the relevance of the cluster analysis and distance measures, the correlation problem, the autocorrelation filter, the betas that capture true exposure, and correlations in down periods. Printed pages, as in §1. The checks below are scratch checks, not tests of record.

| Topic (printed pages) | What the book says (`VERIFIED-SOURCE`) | Check and assessment (`INFERENCE`) |
|---|---|---|
| Correlation problem (pp. 51–52) | A weight's sensitivity to its expected return is λ / (σ₁²(1 − ρ²)), so highly correlated assets give extreme weights. The remedy: define the universe as groups with high correlation within and low correlation between | The formula is exact (×5.3 at ρ = 0.9 and ×50 at ρ = 0.99, against ρ = 0). Near-duplicate instruments (same index, hedged and unhedged classes) need grouping, or their CMA differences treated as noise. EPO is the engine's in-optimiser counterpart |
| Cluster analysis (pp. 52–55; note 5, p. 72) | Hierarchical, average-linkage clustering on 1 − ρ; partitioning methods may give better clusters; groupings can hinge on marginal distance differences | Note 5's claim that 1 − ρ satisfies the triangle inequality is wrong: three series at 0°, 60° and 120° give 1.5 > 1.0, and 34.5% of random 3 × 3 correlation matrices violate it. The engine's HRP distance √(½(1 − ρ)) is a metric. Clusters need a bootstrap stability check. Single linkage (HRP V0; the "connected components" option of OD-7) chains, and average or complete linkage avoids this |
| Distance between portfolios (§4.4, pp. 124–127) | Euclidean weight distance; statistical distance; Michaud's tracking-error distance with a resampled critical value; low power | Weight distance and risk distance answer different questions. Tracking-error distance matches PC-E2's centroid objective. The tests must never be used to claim that proposals differ |
| Autocorrelation filter (pp. 54–56; note 10, p. 72) | Stale prices create positive autocorrelation, understating volatility and correlation. Filter r*ₜ = (rₜ − a₁rₜ₋₁)/(1 − a₁), with a₁ from an AR(1) model; the mean is unchanged | The filter recovers the true variance under AR(1) smoothing. Note 10's variance factor (1 + a²)/(1 − a)² is wrong; the correct factor is (1 + a)/(1 − a) (5.0 vs 3.0 at a = 0.5). Smoothing and genuine trending look alike, so the filter applies only where prices are stale. COV-22 covers appraisal-based assets only; Scherer's reasoning extends to thinly traded stocks and funds priced from stale quotes |
| Betas capturing true exposure (pp. 56–57; note 12, p. 72) | Regress on current and lagged market returns and add the betas, or regress the unsmoothed series; plain betas understate exposure | The book cites Scholes & Williams (1977), but the summed-lag regression is Dimson's (1979). With half the value stale, the plain beta is 0.50, lags 0–2 sum to 0.88 and the unsmoothed beta is 1.00 (true 1.0). This affects the S412-D4 funding report, PC-D4, risk contributions and implied returns (EQ-RS-1), residual momentum (S48-D6) and Oslo–US closing-time differences (COV-23). Corrections belong inside the authoritative risk object (ADR-0027 D3) |
| Down-period correlations (pp. 58–61; notes 13–16, pp. 72–73) | Correlations rise in crises. "Unusual" months are those far from the mean in Mahalanobis distance (Chow et al. 1999), with separate correlations and volatilities and a preference-weighted stress blend (eq. 2.9). Adding assets reclassifies months; a core-asset downside definition is an alternative | Under one normal distribution with ρ = 0.3, the Mahalanobis split leaves correlation at 0.30 in both groups, while a core-asset split (worst 10%) shows 0.13. So the core-asset measure is biased by selection and needs a normal-implied benchmark. Unusual months include rallies; real-time use needs expanding windows; samples are small; eq. 2.9 is a stress blend, not a probability model; the sign of the stock–bond correlation changes by regime |

| ID | Finding | Handling | Stage |
|---|---|---|---|
| SCH-15 | Weight sensitivity explodes with correlation; group near-duplicates before return-optimised PCs | Candidate universe rule and diagnostic | S5, S4.16, S9b |
| SCH-16 | Average-linkage clustering as a universe and sleeve diagnostic, with a bootstrap stability check | Candidate diagnostic | S5, S4.25 |
| SCH-17 | 1 − ρ is not a metric (the book's note 5 is wrong); the engine's HRP distance is a metric | Recorded; no change | — |
| SCH-18 | Single-linkage chaining in OD-7's "connected components"; average or complete linkage as an alternative | Input to OD-7 | S4.16 |
| SCH-19 | Portfolio distance: weight, tracking-error or statistical; low-power tests | Input to I-3 duplicate detection and to a rebalancing no-trade test | S4.16, S13 |
| SCH-20 | The unsmoothing filter is valid; note 10's formula is wrong; candidate widening of COV-22 to stale-priced instruments on a diagnostic trigger | Candidate | S6, S10 |
| SCH-21 | Stale-price betas: lag-sum (Dimson; the book cites Scholes–Williams) or the unsmoothed regression, inside the authoritative risk object | Candidate estimator options | S10, S4.16 |
| SCH-22 | Crisis correlations: Mahalanobis split (no selection bias under normality) vs core-asset downside (biased; needs a benchmark); point-in-time; eq. 2.9 as a stress blend | Candidate CRO diagnostic and stress input | S10, S4.16, S9a |

No change is proposed to the accepted S4.13 inventory. COV-22's scope and the lead-lag option are decided at S10. Scratch evidence: `sch2_checks.py` and its output, in the 2026-11-15 session scratchpad (not persistent).

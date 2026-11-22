# S4 record — news as evidence: two papers and the owner's news sources (2026-11-15)

**Document status:** DRAFT (review record; nothing adopted) · **Basis:**
- owner requests 2026-11-15: read "Factor Zoo Meets the News Library" and "Business News and Business Cycles", identify where they are useful in the engine, and assess whether the research and analysis agents should review news and look for signals;
- owner statement 2026-11-15: the agents can use the Financial Times, Dagens Næringsliv (DN), Finansavisen, E24 and Yahoo Finance, for firm-level and macro news;
- review rules: every upload gets FITS / PARTIAL / DOES NOT FIT (S4 plan §E); source authority per S4 plan §E.1; claim labels per 02 §A as extended by ADR-0028.

**Status effect:** none. No signal, method, data source, decision or open question changes. The findings are routed to the stage where they would be considered (§5).

**Labels:** a statement of what a paper says is `VERIFIED-SOURCE`, scoped to that paper and page. Mappings to the engine and assessments are `INFERENCE`. Statements about a news source's terms are `OPEN` unless a repository record already settles them.

**Copyright:** content is paraphrased and cited by page. Local copies stay outside the repository.

## 0. Identity and reading coverage

| Source | Copy in hand (md5 of PDF) | Authority class | Coverage |
|---|---|---|---|
| Didisheim, Kelly, Pourmohammadi & Tian, "Factor Zoo Meets the News Library", working paper of 3 November 2026 | Owner upload (zip), 97 PDF pages, `6d18799e8d1f`; printed page = PDF page − 1 | Working paper, not peer-reviewed; methodological evidence candidate. One author is also at AQR (disclosed) | Main text read in full (pp. 1–50); appendices A–E, H and N read; the rest skimmed |
| Bybee, Kelly, Manela & Xiu (2024), "Business News and Business Cycles", *Journal of Finance* 79(5): 3105–3145 | Owner upload (zip), 44 PDF pages, `ddab971303af`; cited by journal page; open access (CC BY) | Peer-reviewed; methodological literature. One author is also at AQR (disclosed) | Read in full (pp. 3105–3145); the Internet Appendix is not in hand |

Each archive was extracted into its own empty scratch directory. Nothing in the archives was executed.

## 1. Didisheim et al. (2026): firm-level news factors — PARTIAL

### 1.1 What it does (`VERIFIED-SOURCE`)

- **Data and embedding.** Reuters articles tagged to single US stocks, 1996–2025. Each article is embedded by a 4-billion-parameter language model whose training text ends in November 2015. Evaluation starts in January 2016 (pp. 2, 8–9).
- **Topics.** A sparse autoencoder trained only on pre-2016 embeddings compresses each 4,096-number embedding into 256 sparse features. An LLM labels each feature from its 20 strongest pre-2016 headlines. Firm-specific and unclear features are dropped, leaving 228 economic topics in 13 themes (pp. 10–20, 24).
- **Signals.** A firm's exposure to a topic is its six-month average, z-scored and stripped of size and industry. Each topic becomes a long–short factor. The factors are combined by ridge-regularised maximum-Sharpe regression (pp. 11–12).
- **Results.**
  - The combined news portfolio reaches an out-of-sample Sharpe ratio of 2.35 with equal weights and 1.83 with value weights, against 1.54 and 1.12 for the 132 characteristic factors.
  - Turnover is lower.
  - News factors price the characteristic factors better than the reverse.
  - Most of momentum's return variation is explained by news about earnings, analysts and guidance (pp. 4–5, 29–40).
- **Macro links.** Some topics move with macro series: oil drilling with oil prices and inflation; investment banking with intermediary capital risk (pp. 27–28).
- **Market reactions.** Continuation predominates: 90 of 228 topics show significant continuation and 13 show reversal at 60 days. Earnings, guidance and analyst news drift; legal and healthcare news reverse. The authors state that the tests are not adjusted for multiple comparisons (pp. 41–50).

### 1.2 Assessment (`INFERENCE`)

- **Strengths:**
  - leakage control: model cutoff before evaluation, components trained before evaluation, labels from in-sample headlines, a frozen pipeline;
  - measured interpretability;
  - each article can carry several topics with different weights.
- **Weaknesses:**
  - Design choices were made with the evaluation period in view: the width and penalty grid is shown with out-of-sample Sharpe ratios (p. 13), and the news window and adjustment set were chosen from tables over the same months (pp. 58–60).
  - Evidence is gross, long–short, US-only and about ten years long; trading costs appear in one table at 10 bp (p. 60).
  - It needs a licensed feed, a point-in-time model and an LLM labelling service.
  - Transfer to Oslo or to Norwegian text is untested.

## 2. Bybee et al. (2024): macro news attention — FITS (as methodological reference)

### 2.1 What it does (`VERIFIED-SOURCE`)

- **Data and model.** Full text of about 800,000 Wall Street Journal articles, 1984–2017 (pp. 3105, 3112).
  - A latent Dirichlet allocation (LDA) topic model with 180 topics, chosen by Bayes factor and cross-validation (pp. 3113–3114).
  - Each article's share of each topic gives monthly news-attention series.
  - Topics cluster into a hierarchy of broader themes (pp. 3115–3118).
- **Matching economic data** (pp. 3121–3126). Lasso regressions with exactly five topics, and p-values adjusted for the model search, match news attention to:
  - industrial production, employment, market returns and volatility;
  - IPO and LBO volume, bankruptcies, European CDS spreads;
  - industry volatility.
  - For example, news attention explains about a quarter of the variation in monthly market returns, against 2–9% for numerical benchmarks.
- **Forecasting the economy** (pp. 3128–3136).
  - In a macroeconomic VAR, attention to a "recession" topic predicts lower output and employment beyond stock prices, rates, uncertainty indices and sentiment.
  - The result holds with an online, backward-looking version of the topic model (oLDA), and in a sample extended to 1890 using front-page abstracts.
  - A cross-validated group-lasso selects the recession topic.
- **Narrative retrieval** (pp. 3137–3140). For a model forecast, code identifies the articles most representative of the topic driving it, so a reader can see the narrative behind a forecast change.
- **Market timing** (pp. 3141–3145). With oLDA attention and an expanding-window lasso trained on the first half of the sample:
  - the out-of-sample timing strategy over 174 test months has a Sharpe ratio of 1.04, against 0.71 for buy-and-hold;
  - its alpha is about 2.9% a year (t ≈ 3.1);
  - positions are proportional to the forecast.
- **Norwegian news.** The paper cites applications of topic models to Norwegian news data (Larsen & Thorsrud 2019; Thorsrud 2020) (p. 3110); not read.

### 2.2 Assessment (`INFERENCE`)

- **Strengths:**
  - peer-reviewed and open access;
  - explicit look-ahead control (oLDA);
  - inference adjusted for model selection;
  - a fixed small number of regressors to limit data mining;
  - narrative retrieval that ties numbers to readable articles.
- **Limits:**
  - one US newspaper;
  - the WSJ changes as a product over time (the authors homogenise sections);
  - market-timing evidence is known to be fragile;
  - the timing strategy implies leverage and shorting that retail accounts do not use;
  - topic choice (K = 180) used the full sample.

## 3. The owner's news sources

### 3.1 Two different uses (`INFERENCE`)

1. **Live reading as context.** An agent reads current articles to interpret and challenge deterministic evidence, and to explain a recommendation.
   - This fits R8 (interpret, compare, challenge; in writing, logged) and the ANG baseline: the asset-class agents use web search for sentiment and flows (`S4_ANG_BASELINE.md` l. 106, 207).
2. **Systematic news measures.** Topic exposures (§1) or topic attention (§2) are computed by code over an archive.
   - This needs a dated, bulk archive and the right to mine it.
   - It is a Method Library route under ADR-0012 and a data contract under RQ-08 (`S4_TAXONOMY.md` IN.TEXT: macro and news text, with leakage controls; S6 lead category D-H).

Agents never turn news into numbers themselves (R8; ADR-0012). An "agent-discovered" news signal has no admission route until E-3 is decided (HANDOFF §6 item 14; S4.21/G4).

### 3.2 Per source

| Source | Coverage | Live reading by agents | Systematic measures | Basis |
|---|---|---|---|---|
| Financial Times | Global macro, markets, European and large-cap firms; English | **FITS**, subject to the subscription's terms for automated reading (`OPEN`) | `OPEN` (terms not checked) | — |
| Dagens Næringsliv | Norwegian macro, Oslo-listed firms; Norwegian | **FITS**, subject to the terms (`OPEN`) | **DOES NOT FIT** without a licence: DN's terms bar text and data mining | research side session of 2026-10-29/30 (hand-over note outside the repository; not yet in a committed record) |
| Finansavisen | Norwegian markets and Oslo firms; Norwegian | **FITS**, subject to the terms (`OPEN`). Its model portfolios are not a signal source | `OPEN` (terms not checked) | Model portfolios: the same research side session (question Q2) |
| E24 | Norwegian business news; Norwegian | **FITS**, subject to the terms (`OPEN`) | `OPEN` (terms not checked) | — |
| Yahoo Finance | Mostly US firms; syndicated wires, press releases and aggregation; English | **PARTIAL**: aggregator content of mixed quality; the original source is cited | **DOES NOT FIT**: personal use only, and no Yahoo data in the engine | S6 lead l. 84; HANDOFF §10.9 (no Yahoo/yfinance) |

The three Norwegian sources add the Oslo and Norwegian-macro coverage that US-based research corpora lack. They are the natural candidates for a Norwegian analogue of §2. Their terms decide whether that is possible.

### 3.3 Conditions for agents' news reading (candidates; `INFERENCE`; not adopted)

| # | Condition | Link |
|---|---|---|
| N-1 | Every article used is cited by source, URL, publication time, retrieval time and a content hash | DR-1 as-of gate; R8 |
| N-2 | Live mode only. Historical replays of news-reading agents carry no evidential weight | `S4_LIT_LOOKAHEAD_2026-10-07.md` §2.3–2.4; DR-9 |
| N-3 | Article text is untrusted data, never instructions to the agent | Security requirement for S8 (candidate) |
| N-4 | Agents may interpret, compare and challenge; they never convert news into scores, weights or expected returns | R8; ADR-0012 |
| N-5 | Reporting and opinion are labelled apart. A columnist's view is not evidence of an event | R8 (challenge in writing) |
| N-6 | Full article text is stored or redistributed only as far as the terms allow; otherwise a citation, link and short excerpt | S6 (terms per source); CB-19 |
| N-7 | In a distributed engine, each user reads through their own access. Credentials stay with the user | DR-7 (per-user credentials in the local layer); CB-19 |
| N-8 | Agents reading the same articles make correlated errors, so this is measured, not assumed away | RQ-56 |

## 4. Where the papers are useful

| Engine part | Use | Fit | Stage |
|---|---|---|---|
| S6 text data contract (RQ-08; IN.TEXT; D-H) | Leakage-control templates: a frozen point-in-time encoder (§1) and sequential topic estimation (§2, oLDA); the clean-window rule | FITS | S6 |
| Macro agent; regimes (RQ-11); CMA-2 regime-conditional | News-attention series such as "recession" attention as candidate regime evidence, computed by code and cited by agents | PARTIAL | S9a, S9b |
| Signal families (RQ-28; S9c) | Text-derived firm characteristics for single stocks (the security sleeve), not ETFs | PARTIAL | S4.15 → S9c |
| Agent evidence (R8; S4.16, S4.20) | Code computes exposures or attention; code retrieves the most representative articles; agents read and cite them. This matches the DN market-move explainer pattern (the same research side session) | FITS | S4.16, S4.20 |
| Monitoring (S16) | Event flags for holdings: credit, litigation, guidance withdrawal, labour | PARTIAL | S16 |
| Tactical layer (RQ-35; S13c/d) | Post-news continuation (§1); news-based market timing (§2) as candidates only | PARTIAL | S13 |
| Evaluation (S7; RQ-09) | Model-selection-adjusted inference (§2) as a positive model; design choices informed by the evaluation period (§1) as a negative example | FITS | S7 |
| Report and UX (S14; S8) | Holdings' news themes and narrative retrieval behind forecasts, as display only (T-2) | PARTIAL | S8, S14 |

## 5. Findings summary

| ID | Finding (`INFERENCE` unless stated) | Handling | Stage |
|---|---|---|---|
| NWS-1 | Leakage-control template: model cutoff before evaluation; components and labels trained only before; frozen pipeline | Template for the text data contract | S6 (RQ-08) |
| NWS-2 | Text-derived firm topic exposures as a candidate signal family for single stocks; evidence is US-only, gross and long–short | Candidate; admission via ADR-0025 or E-3 | S4.15 → S9c (RQ-28) |
| NWS-3 | Design choices (width, penalty, news window) were made with the evaluation period in view | Specification-search caution | S7 (RQ-09) |
| NWS-4 | Deterministic exposures plus retrieved articles as agent evidence; the LLM names features and never computes signals | Candidate evidence pattern | S4.16, S4.20 |
| NWS-5 | Exposure jumps as event flags on holdings | Candidate | S16 |
| NWS-6 | Continuation after earnings, guidance and analyst news; reversal after legal and healthcare news; tests unadjusted | Candidate event-rule family | RQ-35 (S13d) |
| NWS-7 | Requires a licensed feed, a point-in-time model and LLM labelling | Licensing and infrastructure | S6; CB-19 |
| BKM-1 | Topic attention matches a wide range of macro, financing and volatility series, with model-selection-adjusted inference | Macro evidence lead | S9a |
| BKM-2 | "Recession" attention adds information on future output and employment beyond standard indicators; robust to oLDA and to a 1890–2017 sample | Regime-evidence candidate | RQ-11 (S9a); CMA-2 (S9b) |
| BKM-3 | oLDA as a sequential, look-ahead-free topic estimate that keeps topic identity over time | Template | S6 (RQ-08) |
| BKM-4 | News-based market timing: Sharpe 1.04 vs 0.71 over 174 months (US); relies on leverage and shorting | Candidate only; S7 pre-registration | S13c; S9b |
| BKM-5 | Narrative retrieval: code selects the articles behind a forecast change; agents read and cite | Candidate evidence and report pattern | S4.16, S14 |
| BKM-6 | Norwegian topic-model applications cited (Larsen & Thorsrud 2019; Thorsrud 2020) | Lead (not read) | S9a |
| SRC-1 | Live reading as context ≠ systematic measures; agents never convert news into numbers | Boundary | S4.16; S9 |
| SRC-2 | FT, DN, Finansavisen and E24 fit for live reading subject to their terms. Yahoo is PARTIAL for reading and DOES NOT FIT as data. Systematic mining of DN needs a licence | Source verdicts; terms `OPEN` | S6 |
| SRC-3 | Conditions N-1 … N-8 for agents' news reading | Candidate requirements | S8, S4.20 |

**Owner decisions raised:** none. Verifying each source's terms for automated reading and text mining is an S6 task (RQ-08).

## 6. Reviewer's limits (`INFERENCE`)

- The terms of the FT, Finansavisen and E24 were not read. DN's position rests on the 2026-10-30 side-session record.
- The Internet Appendix of Bybee et al. was not available.
- Both papers share an author with each other and with the engine's look-ahead literature (Kelly et al. 2026). That is a reason to look for independent replication, not a defect.

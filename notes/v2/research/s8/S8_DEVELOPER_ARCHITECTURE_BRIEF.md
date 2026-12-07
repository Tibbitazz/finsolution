# Developer Architecture Brief (S8a)

**Document status:** DRAFT · *[2026-12-06]* content approved by the owner; **not yet circulated**: it goes to the developer together with the S8 UX lead, after the owner's review of that lead (owner decision, 2026-12-06; HANDOFF §6 items 1 and 23). **Basis:** S4_PLAN §H–§I; ADR-0022; HANDOFF §10 (the developer guide). **Repository state described:** `main` = `fb43852` (G3 plus the small corrections of PR #5); `stage/s04-method-library` as of `72e46a8` (2026-12-06).

**What this brief is.** It is the first document the developer receives at S8a. It states what the engine must be, which rules are fixed, what is decided and what is not, and what the owner expects from S8a up to gate G8a. **It prescribes no technology stack**: the stack is the developer's proposal and the owner's decision at G8a (ADR-0022 §3). Where the brief summarises, the documents it cites govern (01 §2). Everything that is not an `ACCEPTED` ADR or a `STABLE` document is design input, never a build instruction.

---

## 1. What you are building

- **A personal, agentic investment engine** that runs locally on a server with a browser interface (00 §1–§2). It is governed by an interactive Policy Statement. It takes an investor from preferences and research evidence through data and signals, risk, portfolio construction and multi-agent deliberation to a target portfolio. From there it goes to implementation decisions, a pre-trade investment-case report, monitoring, rebalancing and controlled improvement.
- **Users.** Several local users with private profiles (ADR-0014). Initially tax-resident in Norway; brokers Nordnet and eToro, neither preferred (ADR-0007); one or more accounts with continuous capital. Pension products and wealth tax are out of scope (ADR-0020, ADR-0021; `10_SCOPE_EXCLUSIONS.md`).
- **Precision.** The specification is meant to be precise enough that you make no undocumented financial or methodological assumption. When it is not, raise a spec question (§12); never fill the gap in code.

---

## 2. Principles

These come from S4_PLAN §I and the accepted ADRs. They do not depend on any stack.

1. **ANG is the investment-process baseline** (ADR-0023). The pipeline is: Policy Statement → macro → asset-class/CMA agents → risk → **parallel portfolio-construction (PC) proposals** → CRO → peer review, vote and revision → CIO → investment-case report → investor approval → rebalancing determination → Trader → execution (ADR-0026).
2. **Code computes, agents interpret, humans approve** (05 §2; ADR-0004). Every number used in a calculation is computed deterministically in code. Agents read structured, deterministic outputs and interpret them within bounds. The investor approves.
3. **Methods are modular, and PC methods run in parallel.** Each PC method is a separately registered, separately invoked module. The system must be able to run `PC_i → Method_i → Portfolio_i` for every i, independently.
4. **The Method Library grows only through governed additions** (ADR-0024, ADR-0025, ADR-0030). Admission (a primary source, clear mathematics, deterministic implementability, verified reproduction, explicit inputs, a role, an accepted contract) is separate from evaluation (S7). A backtest is never admission evidence.
5. **CRO, deliberation and CIO are later layers.** They are never collapsed into the optimiser. Role ≠ runtime; Method ≠ Agent (ADR-0023).
6. **Contracts arrive progressively.** S4 delivers them sync point by sync point (§8). Unresolved methodology stays behind typed interfaces or stubs, never as fake investment logic (ADR-0022 §4).
7. **Both agent mode and deterministic-only mode work.** The agent layer is the baseline architecture. Deterministic-only mode is the control and the privacy fallback, and the whole pipeline must run in it (05 R2; S4_PLAN B-18).
8. **Roles are composable:** Macro, CMA/asset class, covariance/risk, PC, CRO, review/deliberation, CIO, Researcher and Meta/learning. Each is a separable unit with its own mandate (ADR-0026), so roles can be added, removed or re-assigned to other models without restructuring the pipeline.

---

## 3. Rules every component obeys

### 3.1 The eight rules of `05_DETERMINISTIC_VS_AGENT.md`

| Rule | Content |
|---|---|
| R1 | No LLM-produced number enters a calculation. The one exception is a logged, bounded choice among code-computed candidates |
| R2 | Every agent decision point has a deterministic fallback, and the whole pipeline runs in deterministic-only mode |
| R3 | Hard constraints are deterministic predicates, checked after every agent step |
| R4 | The Policy Statement, compliance, approvals, eligibility and registries are read-only to agents |
| R5 | Agents see only the deliberable method set |
| R6 | Beliefs ⊥ preferences |
| R7 | Every agent output is archived with its inputs and model identifiers |
| R8 | Every number in agent narrative cites a deterministic descriptor |

### 3.2 Implementation invariants (`research/s4/S4_GITHUB_IMPL_REVIEW.md` §10)

I-1 numbers pass by reference · I-2 typed failure records, no silent fallback · I-3 duplicate detection by portfolio distance · I-4 one declared CMA basis · I-5 one Sharpe definition per use · I-6 missing returns are never filled · I-7 invariance fixtures (e.g. permutation) · I-8 revisions only within contract authority · I-9 in-sample labels.

### 3.3 What not to build or decide in code (HANDOFF §10.9)

- No investment method, parameter, threshold, benchmark, anchor or index is chosen in code.
- No LLM edits weights or produces numbers that enter calculations (R1; ADR-0024 §2).
- No automatic retirement of methods or agents (ADR-0027 D2, proposed).
- No execution authority beyond the investor's grants. Grant dimensions 6–8 (staging, submitting, unattended execution) are schema capabilities only until the S13 safeguards exist (ADR-0017).
- No personal data, credentials or real profiles in the repository, fixtures, logs or run manifests (ADR-0014; DR-7).
- No backtest result is used to admit a method (ADR-0025). Runtime backtest diagnostics are labelled in-sample (ADR-0027 D4, proposed).
- No silent fallback to another method under a method's name (I-2).
- No colour, layout or sort order is passed to agents or used in analysis. There is one Score Table artefact for both the interface and the agents (`S4_SCORING_PEER_METHODS.md` §9.4, T-1 … T-9).
- No data source whose licence does not fit (for example Yahoo/yfinance; `research/s6/S6_LEAD_DATA_SOURCES_2026-10-08.md`).
- Third-party code is never executed without isolation. Reusable pieces are ported and verified (`S4_GITHUB_IMPL_REVIEW.md` §10–§11).

The full list of cross-cutting rules is in HANDOFF §10.8.

---

## 4. Layers, roles and the decision chain

### 4.1 Layers (05 §2; ADR-0004)

| Layer | Code | Agent | Human |
|---|---|---|---|
| 0 Governance (Policy Statement) · 0b Registries | Validation, feasibility, storage, staleness | Drafts and explains; never sets values | Writes, approves |
| 1 Data · 2 Universe · 2b Method Library and Feasibility Engine | All | Text extraction only, flagged | Preferences, thresholds |
| 3 Beliefs · 4 Risk · 5 Portfolio construction | All estimates and optimisers | Bounded judgement where admitted; narrative | — |
| 6 Deliberation · 7 Decision and investment case | Metrics, tallies, ensembles, compliance | Critique, vote, bounded selection, report narrative | Approves |
| 8 Implementation · 9 Monitoring · 10 Learning | Costs, taxes, FX, sizing, trade lists, checks, forecast evaluation | Explanation; implementation discretion within a mandate | Executes (until the S13 safeguards); approves changes |

### 4.2 Roles and authority

- **Roster v0** is in `research/s4/S4_ACCOUNTABILITY.md` §2. Each role has an Agent Mandate with the fields of ADR-0026 §3 (purpose, owned decisions, evidence rights, controls, runtime realisation, cost responsibility and others).
- **Decision Records** (ADR-0026) are the append-only trail of the decision chain.
- **Authority grants** (ADR-0017) have eight dimensions. The investor is the "board": the CIO recommends, the investor approves.
- **Not in roster v0:** a standalone Technical Agent (ADR-0026 §8.7); persona agents named after real investors (owner decision of 2026-12-04, `S4_ACCOUNTABILITY.md` §2).
- **Implementation roles never change the target.** No field lets an implementation role change w\*, the rebalancing rule, the window or the limits (ADR-0026 §5).

---

## 5. Core objects and stores

- **Six kinds, each with its own registry** (`research/s4/S4_TAXONOMY.md` §1, §14; SYNC-2):
  - Method (the Method Library; dual contracts, machine- and agent-readable);
  - Artefact (a content-addressed store);
  - Role (mandates, skill versions, memory states);
  - Control (Policy Statement items, limits, benchmarks; effective-dated);
  - Record (append-only: Decision, Forecast, Outcome, Change Proposal);
  - Input (point-in-time snapshots).
- **Configuration** (S1, S2; ADR-0014 … ADR-0017):
  - immutable, content-addressed objects with `id@version`;
  - typed values with unit, basis and period;
  - the Declared Policy Statement is never modified, and the Effective one is derived by the resolution algorithm, with conflict records;
  - a dependency graph with input-version cache keys;
  - schema evolution by appending versions.
- **Facts** (ADR-0019; S3; `facts/`, registry v1):
  - bitemporal, point-in-time facts;
  - two status axes;
  - admissibility layers legal ∩ wrapper ∩ broker ∩ methodological ∩ user;
  - unknown ≠ unsupported: unknown eligibility is never shown as ineligible;
  - a staleness re-check policy.
- **Reproducibility** (04):
  - every run writes a manifest: data snapshot, facts snapshot, Policy Statement version, specification and code commits, Method Library version, eligibility hash, LLM provider, model, version, parameters and prompt hashes, seeds, environment lockfile;
  - the manifest's hash is the run ID;
  - the deterministic layer is bit-identical on one environment, and the agentic layer is archived and replayable.

---

## 6. Interface items for S8a (registered, interface only, not accepted)

These are requirements Track A has registered for the platform. They are **not accepted decisions**: G8a decides how, and whether, each is adopted. Design for them, and comment on each in your feedback.

| ID | Requirement | Source |
|---|---|---|
| DR-1 | An as-of gate on all agent tool and data access, with a look-ahead test | `S4_INPUTS_2026-10-07.md` §8; `S4_LIT_LOOKAHEAD_2026-10-07.md` |
| DR-2 | Learning capture from the first slice: Forecast and Outcome Records, and versioned agent memory in the run manifest | `S4_INPUTS_2026-10-07.md` §8 |
| DR-3 | A repeat-run and seeded-fault harness (RQ-55) | idem |
| DR-4 | An "R8 lint": every number in agent narrative resolves to a descriptor ID, or is flagged | idem |
| DR-5 | A mode stamp on every artefact: live, replay or historical-contaminated | idem |
| DR-6 | Multi-provider model support; skills and context versioned independently of the model; a model assigned per role | idem |
| DR-7 | Permanent instrument identifiers (ISIN/FIGI, with vendor symbology mapped); user-supplied vendor credentials, held only in the local layer and never in the repository, logs or manifests; a licence class and provenance stamp per datum; no sharing across users | idem; `research/s6/S6_LEAD_DATA_SOURCES_2026-10-08.md` §6 |
| DR-8 | The account's price class and currency-account flags drive the cost model; conversion flows are modelled | `S4_INPUTS_2026-10-07.md` §8 |
| DR-9 | Model provenance on every agent output and Forecast Record: provider, exact model version, declared training cutoff, fine-tune date, and a clean-window flag per target date | `S4_LIT_LOOKAHEAD_2026-10-07.md` §3 |
| DR-10 | A contamination-diagnostic capability: log-probabilities where the provider offers them, otherwise repeated sampling, labelled approximate | idem |
| DR-11 | Interface reference: the OpenBB Workspace shell (dashboards of widgets, apps, an AI copilot and agents on the same data, a connect-your-own-backend model via a local API and MCP), with Investwiser as UX inspiration for the Market, Find Investments and Analysis pages. Adapted, never copied; no OpenBB branding | `S4_INPUTS_2026-10-07.md` §8; owner decisions OB-2 (2026-10-15, amended 2026-10-25) |

**Later design input, also for S8a** (owner decisions or research leads recorded on the stage branch; none is a build instruction):

- **Agent-requested analyses** run through a registered deterministic tool with a request log (ADR-0027 D4 point 4, proposed; ESC-5 on RQ-34). Agent-supplied evidence is flagged and unverified.
- **Model tier and token budget per role:** the smallest tier that passes the role's known-answer test (ESC-6 on RQ-10). Assessor and assessed use different LLM families where feasible (ESC-3 on RQ-56).
- **Agent runtime requirements, framework-agnostic** (ANG review R-6 on RQ-10):
  - a fixed sequence with barriers; checkpoint and resume; approval interrupts;
  - fail-closed schemas; outputs passed by reference;
  - local storage; telemetry off;
  - all retrieved text and tool output treated as untrusted data;
  - the chosen model recorded in the run manifest.
- **Agent archives are personal data** whenever they hold Policy Statement or portfolio content (R-7 on RQ-40). They are never sent to a hosted service without consent.
- **Stale approvals:** a decision approved under an older Policy Statement version, or a revoked grant, is suspended and re-run (R-8 on RQ-53).
- **Lane runs in other users' installations** are authorised by the owner. Build this into the authority and multi-user design (HANDOFF §6 item 36).
- **AI-assisted development** (a proposal, not decided; HANDOFF §6 item 37). If you build with AI agents:
  - tests are built from the specifications and primary sources;
  - judge ≠ author;
  - provenance and licence checks; pinned dependencies;
  - no repository content or personal data goes to external services beyond an agreed policy.

  The owner decides at G8a.

---

## 7. Data and interface

- **Data access** (owner decision OB-1): OpenBB ODP v5 may be wrapped behind your own data-access adapters (Apache-2.0, pinned; never the AGPL v4 or earlier). Each provider's licence governs (DR-7; CB-19). Installing or running it needs the owner's permission, item by item.
- **Data-source lead:** `research/s6/S6_LEAD_DATA_SOURCES_2026-10-08.md` (DRAFT). S6 defines the data contracts. Until then, design adapters behind interfaces.
- **UI:** DR-11 above. The S8 UX lead (`research/s8/S8_LEAD_UX_MARKET_FIND_ANALYSIS_2026-10-25.md`, DRAFT) is the page-level lead. *It goes out with this brief after the owner's review (HANDOFF §6 item 23).* It overrides nothing in the score-table rules T-1 … T-9.
- **Accounts:** one target portfolio at portfolio level, placed across accounts by asset location (07 §2; S13a). Feasibility across accounts is a transportation check (EQ-FEAS-1). ASK eligibility comes from the registry (`no.wrapper.ask.eligible_holdings@2`).
- **Universe:** build for the decided universe (RQ-07). Markets are Policy Statement options and registry jurisdiction support (ADR-0019 §10), not code paths. The Nordic extension is deferred (RQ-58).
- **Development data:** synthetic only (ADR-0022 §4; the S1–S3 fixtures).

---

## 8. What Track A delivers, and when (the sync map)

| Sync | After | You receive | You can then | State (2026-12-06) |
|---|---|---|---|---|
| SYNC-1 | S4.1, S4.2, S4.2b | The ANG pipeline, agent roles, authority boundaries, the adaptation map; the Agent Mandate concept, downstream extensions and services, Decision Records (interfaces) | Shape module boundaries and orchestration so the roles stay separable | Delivered. S4.2 and ADR-0027 await the owner's review *[2026-12-07]* **Corrected: open.** The owner's reviews of S4.1 and S4.2 are done; S4.2b is a draft, its review outstanding; ADR-0027 is at r5, still PROPOSED, not accepted; its formal acceptance review is at G4 |
| SYNC-2 | S4.3 | Six kinds, the type catalogue, relations, identity rules | Design registry types and plugin categories | Delivered |
| SYNC-3 | S4.9, S4.10 | Signal → belief → PC relationships; anchor and benchmark objects | Model data flows and the anchor and benchmark entities | Delivered 2026-10-18 |
| SYNC-4 | S4.16 – S4.18 | The PC → CRO → deliberation → CIO information flow and metadata | Design evidence-packet storage, review records, run structure | Pending |
| SYNC-5 | S4.20 | Typed Method Contracts, schema and reference implementations as oracles; the machine-readable mandate schema; descriptor and trace-key fields | Build the real Method Registry and method host | Pending |
| SYNC-6 | G4 | The accepted Method Library baseline v1 | Integrate the baseline methods behind contracts | Pending |

**The oracles.** The scripts in `research/s4/verification/` reproduce each source's published examples and assert invariants on synthetic data. They are reference implementations for testing production code (04 §3), not production code (ADR-0024 §8). Each prints a line starting with `PASS`. Environment used: Python 3.9.6, numpy 2.0.2, scipy 1.13.1, pandas 2.3.3. `s414_adversarial_diversifier.py` refuses optimised Python, takes about 2¼ minutes and compares outputs by sha256; its tolerance in a second environment (your CI) is still open (HANDOFF §6 item 40).

---

## 9. Developer-readiness matrix (proposed for G8a)

ADR-0022 requires a developer-readiness matrix in the S8 plan. This is a **proposal** for discussion at S8a. G8a fixes the final version.

| Component | Readiness | Build against |
|---|---|---|
| Policy Statement editor; Declared → Effective resolution; conflict records | **READY** | S1 specification and fixtures; S2 configuration machinery; ADR-0014 … ADR-0016 |
| Registries and point-in-time facts; staleness | **READY** | ADR-0019; S3 architecture; `facts/` v1 |
| Feasibility Engine and exclusion report | **READY** | 06; ADR-0019 admissibility layers; S3 fixtures |
| Run manifest and replay | **READY** | 04 |
| Local user layer, privacy boundary, multi-profile storage | **READY** (personal-data flows to hosted services open: RQ-39, RQ-40) | ADR-0014 |
| Authority grants | **READY** (dimensions 6–8 schema-only until S13) | ADR-0017 |
| Deterministic-only path to a report, with a stub method | **READY** | 05; a stub behind an interface |
| Learning capture, mode stamp, as-of gate, model provenance (DR-2, DR-5, DR-1, DR-9) | **INTERFACE ONLY** (registered, decided at G8a) | `S4_INPUTS_2026-10-07.md` §8; `S4_LIT_LOOKAHEAD_2026-10-07.md` §3 |
| Roles, mandates, Decision Records, orchestration | **INTERFACE ONLY** (ADR-0023 … ADR-0026 accepted on the stage branch; merged at G4) | SYNC-1; `S4_ACCOUNTABILITY.md` |
| Registry types and plugin categories | **INTERFACE ONLY** | SYNC-2; `S4_TAXONOMY.md` |
| Method Registry and method host | **INTERFACE ONLY** until SYNC-5 | S4.20 |
| Method Library methods | **INTERFACE ONLY** until G4; the oracles are available now | `research/s4/`; `verification/` |
| Evidence packets, descriptors, Score Table | **INTERFACE ONLY** until SYNC-4/5 | RQ-34; T-1 … T-9 |
| Research lane records | **INTERFACE ONLY** | ADR-0024 §1; ADR-0030 |
| LLM provider abstraction; per-role models; agent runtime | **INTERFACE ONLY** | DR-6; ESC-3, ESC-6; R-6; RQ-10 |
| Data adapters | **INTERFACE ONLY** until S6 | OB-1; S6 lead; DR-7 |
| UI shell and pages | **INTERFACE ONLY** (the UX lead awaits review) | DR-11; S8 UX lead |
| Universe and instrument contracts | **NOT READY** (S5, S6 → G5, G6) | — |
| Evaluation harness | **NOT READY** (S7 → G7) | — |
| Belief, risk, construction and aggregation modules | **NOT READY** (S9 – S12) | — |
| Cost, tax, FX, rebalancing, tactical and execution modules | **NOT READY** (S13) | — |
| Investment-case report and approval content | **NOT READY** (S14; RQ-20) | — |
| Validation, monitoring, learning permissions | **NOT READY** (S15 – S17) | — |

**Core framework vs method modules** (also required by ADR-0022). The proposed boundary:
- **The core framework** is everything in the READY rows, plus the registries, the orchestration and the method host.
- **Method modules** are the methods, signals, estimators and roles' bounded choices, registered through contracts.
- The core never imports a method by name.

---

## 10. What S8a asks of you

1. **Read** in the order of §13.
2. **Feedback** on this brief and on DR-1 … DR-11:
   - ambiguities;
   - impossible or conflicting contracts;
   - missing data types;
   - security, privacy and performance constraints;
   - anything that would force a methodological choice into code.
3. **Two or three architecture alternatives,** each covering:
   - **deployment:** a local server with a browser UI; multi-profile local storage; the privacy boundary for hosted LLMs;
   - **core artefacts:** the content-addressed store with `id@version`; the bitemporal facts store; an orchestration model that keeps roles separable and PC methods parallel;
   - **the LLM provider abstraction:** pinned models, assigned per role, with a provenance stamp;
   - **the run manifest and replay;**
   - **the test strategy:** a bit-identical deterministic layer; synthetic fixtures only; the oracles as references;
   - **the stack,** and any reuse of legacy R code (RQ-10).
4. **G8a** (owner, with you) fixes:
   - the architecture, with a stack ADR;
   - data boundaries;
   - the core/module boundary;
   - the readiness matrix;
   - change control.

---

## 11. After G8a: the foundation slice

The first slice is method-agnostic and needs nothing from G4 (08 S18; HANDOFF §10.5).

| Component | Built from | Done when |
|---|---|---|
| Policy Statement editor | S1 fields; S2 schema, validation, Declared → Effective resolution, conflict records | The S1/S2 synthetic fixtures resolve to their expected Effective values and conflict records |
| Registries | ADR-0019; `facts/` v1; point-in-time queries; staleness re-check | Facts are queryable as of a date; unknown ≠ unsupported; a stale fact is flagged |
| Feasibility Engine with exclusion report | 06; ADR-0019 admissibility layers | The S3 fixtures give the expected exclusions, with reasons |
| One deterministic path to a report | 05 deterministic-only mode, with a stub method behind an interface | A run produces a report end to end with no agent |
| Run manifest and replay | 04 | A rerun on the same environment is bit-identical |
| Local user layer and authority | ADR-0014; ADR-0017 | No personal data or keys in the repository, logs or manifests |
| Learning capture, mode stamp, as-of gate | DR-2, DR-5, DR-1 (as adopted at G8a) | Records are written; every output carries its mode; look-ahead access fails the test |

After that, integration follows the sync map (§8) and then the gates: G5/G6 universe and data; G7 evaluation harness; G9 – G12 belief, risk, construction and aggregation; G13 implementation; G14 report and approval interface; S15 – S17 validation, monitoring and learning; S18 the final handoff.

---

## 12. Change control and spec questions

- **Spec questions.** If a build step needs a choice that no accepted decision covers, raise a spec question. Never decide methodology in code (ADR-0022 §3–§5).
- **Findings.** Your findings return through the process fixed at G8a: ambiguities, impossible contracts, missing data types, security or performance constraints, schema changes. Material changes go through an ADR, a schema change or a gate.
- **Your decisions.** Implementation details that do not alter accepted semantics are yours (ADR-0022 §5).
- **Authority.** Track B decides how contracts are represented, registered, invoked, stored, isolated and tested. It never decides which investment methods are accepted (ADR-0022 §3).

---

## 13. Reading path and handover set

**Reading path** (HANDOFF §10.3):
1. `README.md` → `00_CHARTER.md` → `01_SOURCE_OF_TRUTH_AND_WORKFLOW.md` → `02_EVIDENCE_AND_STATUS.md`.
2. `04_REPRODUCIBILITY.md` and `05_DETERMINISTIC_VS_AGENT.md`.
3. `06_MODEL_ELIGIBILITY_GOVERNANCE.md` and `07_POLICY_STATEMENT_GOVERNANCE.md`.
4. `08_ROADMAP.md` and `10_SCOPE_EXCLUSIONS.md`.
5. The platform ADRs: 0004, 0006, 0014, 0015, 0016, 0017, 0019, 0022, then 0023 – 0026 (stage branch).
6. The STABLE S1 – S3 specifications and `facts/`.
7. For the investment process (stage branch):
   - `S4_ANG_BASELINE.md`;
   - `S4_ANG_ADAPTATION.md` §5 (SYNC-1 summary);
   - `S4_TAXONOMY.md` §1 and §14 (SYNC-2);
   - `S4_SIGNAL_PC_COMPATIBILITY.md` and `S4_ANCHOR_BENCHMARK.md` (SYNC-3);
   - `S4_ACCOUNTABILITY.md`;
   - `S4_GITHUB_IMPL_REVIEW.md` §10;
   - `S4_EQUATION_REGISTER.md` and `verification/README.md`;
   - `S4_SCORING_PEER_METHODS.md` §9, `S4_SCORING_RENSHAW_ANG.md`, `S4_RISK_DEPENDENCIES.md`;
   - `S4_AGENTIC_PC.md`;
   - the S8 UX lead.

**What you receive:**
- read access to `main` and to the pushed stage branch;
- this brief;
- HANDOFF §10 (the developer guide);
- the S8 UX lead, after the owner's review.

**What stays outside:**
- personal data and keys (ADR-0014; DR-7);
- the owner's UI concept prototype;
- the ANG sandbox;
- the legacy `SPECIFICATION.md`, `MATHEMATICAL_APPENDIX.md` and `ENGINE_V1/`, which are never built from (ADR-0001; 09).

---

## Appendix: label key

| Prefix | Meaning | Where |
|---|---|---|
| R1 – R8 | Rules for deterministic vs agent work | 05 |
| I-1 – I-9 | Implementation invariants | `S4_GITHUB_IMPL_REVIEW.md` §10 |
| T-1 – T-9 | Score-table rules | `S4_SCORING_PEER_METHODS.md` §9.4 |
| DR-n | Developer requirements registered for S8 (interface only) | §6 |
| SYNC-n | Track A → Track B delivery points | §8; S4_PLAN §H |
| RQ-n | Open research questions | `research/OPEN_QUESTIONS.md` |
| CB-n | Cross-boundary items | `research/OPEN_QUESTIONS.md` |
| ESC-n, OB-n, R-n (ANG review) | Owner decisions and research leads recorded on the stage branch | `research/OPEN_QUESTIONS.md`; S6 lead |
| ADR-nnnn | Architecture decision records | `decisions/` |

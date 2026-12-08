# S4.17 Deliberation requirements (`S4_DELIBERATION_REQUIREMENTS.md`, draft 2026-12-07, corrected 2026-12-08)

**Document status:** DRAFT · **Step status: S4.17 DONE 2026-12-08** (the owner's approval of the substantive draft, 2026-12-08, with corrections (1)–(5) incorporated, and of the package for application, 2026-12-08, with qualifications (a)–(c) incorporated; the package applied on the owner's authorisation and verified after application; §16): the step's metadata-specification scope is complete · **Governance status of this document:** DRAFT; at G4 **registered for S12, not approved** (PLAN l. 564, criterion 10) · DONE does not establish adoption of ANG's registered deliberation mechanics or of any numerical value, a final voting methodology, production readiness, formal approval at G4, acceptance of ADR-0027 (which stays PROPOSED), implementation of deliberation or implementation authority, model routing, empirical validation, or tests of record; S4.2b, S4.15b and S414-OD-7 stay open · Nothing here is admitted, implemented or authorised for production.
**Basis:**
- S4_PLAN §G, S4.17 row (PLAN l. 472);
- owner decisions S417-D1 and S417-D2, and routing confirmations C-1 and C-2 (2026-12-07; §16);
- the owner's approval of the scope assessment, with five clarifications (2026-12-07; §16);
- the owner's approval of the substantive draft, with five corrections (2026-12-08; §16);
- the owner's approval of the package for application, with three drafting qualifications (2026-12-08; §16);
- the hand-forwards listed in Annex A;
- sources at `7b916b0`.

**Feeds:** S4.18, S4.20, S7, S8 (SYNC-4), S12, S14, S16, S17.
**Computation:** none (PLAN l. 472). Verification is documentary (§15).

**Conventions.**
- Claim labels follow 02 §A and ADR-0028.
- "Role", "instance", "artefact" and "record" are used in the sense of S4_TAXONOMY.
- An **assessment point** is the moment a role invocation produces an assessment artefact: a review, a ballot, CRO commentary, a revision, or the CIO's choice.
- Line numbers are at `7b916b0`, relative to `notes/v2/`.
- File abbreviations:
  - ACC `research/s4/S4_ACCOUNTABILITY.md`;
  - ADAPT `research/s4/S4_ANG_ADAPTATION.md`;
  - AGENTIC `research/s4/S4_AGENTIC_PC.md`;
  - BASE `research/s4/S4_ANG_BASELINE.md`;
  - CRO `research/s4/S4_CRO_CONTRACT.md`;
  - GHR `research/s4/S4_GITHUB_IMPL_REVIEW.md`;
  - INPUTS `research/s4/S4_INPUTS_2026-10-07.md`;
  - ISSUES `research/s4/ANG_ISSUES_REGISTER.md`;
  - NEWS `research/s4/S4_NEWS_LITERATURE_2026-11-15.md`;
  - OQ `research/OPEN_QUESTIONS.md`;
  - PLAN `research/s4/S4_PLAN.md`;
  - S8B `research/s8/S8_DEVELOPER_ARCHITECTURE_BRIEF.md`;
  - SCORE `research/s4/S4_SCORING_PEER_METHODS.md`;
  - SIGPC `research/s4/S4_SIGNAL_PC_COMPATIBILITY.md`;
  - SRCINV `research/s4/S4_0_SOURCE_INVENTORY.md`;
  - TAX `research/s4/S4_TAXONOMY.md`;
  - UPSTREAM `research/s4/S4_UPSTREAM_INVENTORY.md`;
  - UXL `research/s8/S8_LEAD_UX_MARKET_FIND_ANALYSIS_2026-10-25.md`;
  - 04, 05, 06: the governance documents; ADR-nnnn: the decision records; HANDOFF: `HANDOFF.md`.

---

## 0. Status, scope and authority

### 0.1 What the document is

- It specifies the metadata that deliberation records must carry so that reviewers, the CIO, S12 and the learning layer can use them. The records are the proposal, CRO, review, vote, revision, dissent and evidence-use records.
- It registers ANG's review, vote and revision protocol under the roster identifiers DEL-1 … DEL-6 (S417-D1).
- It states the correlated-error support that the S4.17 row names: M3, M4 and M8 (RQ-56).
- It specifies records, fields and their status cases. It adopts no mechanism and selects no value.

**It is not:**
- the deliberation engine or its orchestration (S8);
- voting points, weights, aggregation formulas, normalisations, thresholds, shortlist sizes or the reviewer-assignment algorithm (S12);
- the CIO's decision method or ensemble inventory (S4.18, S12);
- field types, names or codes (S4.20);
- storage design (S8, SYNC-4).

### 0.2 Four layers kept apart (S417-D1)

| Layer | Here? | Where |
|---|---|---|
| 1. Registering the source protocol (ANG's mechanics, with their sources) | Yes | §11 |
| 2. Defining the required metadata | Yes | §2–§10 |
| 3. Adopting a particular deliberation mechanism | No | S12 (B-12, PLAN l. 209; ADR-0023 l. 73–79) |
| 4. Selecting its numerical values | No | S12; S7 for calibration |

### 0.3 Authority classes (S416-D1)

This document uses S416-D1's classes (CRO l. 27–31), as S4.16 did. No new class is created. Two further labels mark material that is not a requirement.

| Label | Meaning |
|---|---|
| **Acc** | Established by an accepted ADR, a STABLE governing provision, an accepted step record or **an owner decision outside ADR-0027**. Where the source is an owner decision, it is named (for example "Acc, owner decision ESC-3"), so owner decisions stay visible |
| **OD** | An owner-decided provision recorded in ADR-0027 (for example D4.4, ESC-5). It guides Track A specification and confers no implementation authority (CRO l. 34) |
| **Ctg** | Rests only on a PROPOSED provision of ADR-0027, marked `[contingent: ADR-0027 Dx.y]`; reconciled at ADR-0027's G4 formal acceptance review |
| **Lead** | A research lead or candidate, not adopted (for example ANG review R-1 and R-2; N-1 … N-8; M-mechanisms) |
| **Draft** | A DRAFT document used as context only (for example S4_ACCOUNTABILITY) |

- A requirement with an independent accepted source takes that source's authority (CRO l. 33).
- The scope assessment's "OD" for owner decisions outside ADR-0027 appears here as Acc, with the decision named. The authority of those decisions is unchanged; the relabelling only aligns the two S4 contracts on one scheme. The owner approved this alignment on 2026-12-08.
- `INFERENCE` marks a reading derived from cited provisions; it is a drafting reading, not a decision.

### 0.4 Binding rules every deliberation record obeys

| Rule | Source | Class |
|---|---|---|
| No LLM-produced number enters a calculation except as a bounded choice among code-computed candidates, logged with its rationale | 05 l. 9 (R1) | Acc |
| Hard constraints are deterministic predicates checked in code; agents cannot waive them | 05 l. 11 (R3) | Acc |
| The Policy Statement, compliance logic, eligibility results and facts registries are read-only to agents | 05 l. 12 (R4) | Acc |
| Agents see only the deliberable set; they may read exclusion reports but cannot reinstate excluded methods | 05 l. 13 (R5); 06 l. 17 | Acc |
| Beliefs ⊥ preferences: no agent adjusts a market estimate to fit preferences | 05 l. 14 (R6) | Acc |
| Every agent output is archived with its inputs and model identifiers | 05 l. 15 (R7) | Acc |
| Quantitative characterisations cite deterministic descriptors; agents interpret, compare and challenge in writing and logged, and never compute, alter or re-normalise descriptors | 05 l. 51 (R8); ADR-0026 §8.6 (l. 169) | Acc |
| Each consumer records which evidence it used and for what purpose | ADR-0026 §8.3 (l. 166) | Acc |
| No decision authority follows from an indicator's existence or predictiveness | ADR-0026 §8.5 (l. 168) | Acc |
| Every decision and non-decision produces a Decision Record | ADR-0026 §9.1 (l. 179) | Acc |
| No container categories | ADR-0026 §9.4 (l. 182) | Acc |
| The stages stay distinct: proposal → CRO diagnostics → peer assessment → revision → CIO; the peer vote is not a portfolio-weighting algorithm | ADR-0023 l. 54–57; PLAN l. 569 | Acc |
| An LLM never edits portfolio weights; parameters are never tuned to win peer approval; every revised run records its reason, trigger and before/after inputs | ADR-0024 l. 26–28 | Acc |
| The CRO is neutral and has no vote; diagnostics are computed in code and the CRO comments on them | CRO l. 41 (B-11; 05 R3) | Acc |
| An attractive backtest never makes a method admissible | ADR-0025 l. 41 | Acc |

### 0.5 Boundaries

| Stage | Owns |
|---|---|
| **S4.17** (this document) | Required metadata and status cases; protocol registration (DEL-1 … DEL-6); correlated-error record support |
| **S4.18** | CIO inventory; the CIO's input set and Decision Record fields (R-4(f), HANDOFF l. 420) |
| **S4.20** | Field types, names, codes and vocabularies; ID binding (with S8, 04 §1) |
| **S8** (SYNC-4) | Storage of review records and evidence packets; run structure; barrier mechanism; model-family taxonomy; the ESC-3 feasibility rule and provider routing (with S12) |
| **S12** | Mechanics and values of DEL-1 … DEL-6; the CIO method; consequences of duplicate groups; dissent triggers; whether a revised proposal is voted on again; a sealed first-view ballot |
| **S14** | Presentation of dissent and disagreements |
| **S7, S16, S17** | Pre-registration (including the R-1 layer order); measurement and monitoring (R-2); evaluation of review and vote quality |

---

## 1. Objects and flow

### 1.1 Flow

The order of roles is adopted (ADR-0023 l. 61). The ordering within strategy review is ANG's (BASE l. 123–127): CRO reports first, then reviews released simultaneously, then the vote, then blend and shortlist, then revision. It is registered as the S12 baseline (§11).

```
eligibility → deliberable set (A.ELIGIBILITY_RESULT)                     05 R5; ADR-0025
PC proposals, round 0 (A.PROPOSAL)                                       research candidates excluded
CRO: A.CRO_REPORT + A.CARD per proposal; CRO commentary                  S4.16
DEL-1 assignment ─ run manifest (seed, rule) + pair list (A-4), fixed at assignment
DEL-2 peer review (A.REVIEW) ─ barrier ─ simultaneous release            M3
DEL-3 ballot (A.BALLOT) → tally (A.TALLY)
DEL-4 vote–metric blend → composite ranking (A.TALLY)                    A.REGIME by ID
DEL-5 shortlist diversity rule → shortlist (A.TALLY)
DEL-6 revision (A.PROPOSAL, supersedes) → CRO re-run on revised versions
CIO input set: proposal versions, cards, reviews, ballots, tally,        S4.18 / S12
  dissent and open objections, PC-E2 contrast report (ESC-2)
```

### 1.2 Object map: every record has an existing S4.3 type

| Record | S4.3 type | Producer | Consumers | Class |
|---|---|---|---|---|
| Proposal, any round | A.PROPOSAL (TAX l. 89) | PC role via M.PC | CRO; reviewers; CIO | Acc |
| Research candidate | A.RESEARCH_CANDIDATE (TAX l. 90) | Researcher role | Research review only | Acc |
| Eligibility result | A.ELIGIBILITY_RESULT (TAX l. 99) | M.ELIGIBILITY | Run manifest; deliberation | Acc |
| CRO report and card | A.CRO_REPORT, A.CARD (TAX l. 91–92) | M.DIAGNOSTIC | Reviewers; CIO | Acc (S4.16) |
| CRO commentary | Agent-written text component of A.CRO_REPORT (TAX l. 91, l. 101) | CRO role | Reviewers; CIO | `INFERENCE`: ANG's report carries the CRO's commentary (BASE l. 109). Representation approved by the owner 2026-12-08, provided the commentary stays distinguishable from the deterministic fields (§5.3). No new type |
| Evidence packet | A.EVIDENCE_PACKET (TAX l. 87) | Deterministic assembly | One role invocation | Acc |
| Assignment | Run manifest (04 l. 20, the peer-review pairing seed) plus the pair list (A-4), fixed when assignment is made. Each pair resolves to one A.REVIEW or one non-decision Decision Record (§5.1) | M.DELIBERATION (DEL-1) | Reviewers; S12; learning | `INFERENCE`; no new type. Representation details S4.20 / S8 |
| Review | A.REVIEW (TAX l. 93) | Peer reviewer role | Revision; vote; CIO | Acc |
| Ballot | A.BALLOT (TAX l. 94) | Peer reviewer role | M.DELIBERATION | Acc |
| Tally, composite ranking, shortlist, dissent reports | A.TALLY (TAX l. 95) | M.DELIBERATION (DEL-3 … DEL-5) | Revision; CIO; memo | Acc |
| Evidence-use log | REC.EVIDENCE_USE (TAX l. 151) | Each consumer | Audit; learning | Acc |
| Challenge to a descriptor | REC.CHALLENGE (TAX l. 152) | Any agent | Audit; S14 | Acc |
| Decision Record | REC.DECISION (TAX l. 143) | Role or authority | Trace chain | Acc |
| Run manifest | REC.RUN_MANIFEST (TAX l. 144) | Run | All | Acc |
| Evaluation of review, vote or CIO choice quality | REC.EVALUATION (TAX l. 147) | M.EVALUATION | S7, S17 | Acc (type); content Ctg (D1) |

**No new decision object and no new type is introduced.** Two existing gaps in the type vocabulary are typing questions for S4.20:
- REC.DECISION's subtype list (TAX l. 143) has no deliberation-specific subtype;
- the assignment has no artefact of its own. Its pair list stays reconstructable without a completed review (§5.1).

Neither requires a new object (§13).

---

## 2. Identity, lifecycle and trace keys

### 2.1 Header fields carried by every deliberation record

Values, types and encodings: S4.20 and S8. "Status cases" uses CRO §4.1's four result kinds (CRO l. 155–168): valid, unavailable (with reason and destination), undefined, inapplicable. None of the last three is encoded as zero or filled by a substitute.

| # | Field | Meaning | Producer → consumers | Source · class | Status cases · downstream owner |
|---|---|---|---|---|---|
| H-1 | Record identity | Artefact: content hash + run ID. Record: record ID, append-only | Producer → all | TAX l. 210, l. 213 · Acc | Always valid · encoding S4.20 |
| H-2 | Run identity and kind | Run ID (manifest hash); run kind (backtest, live recommendation, what-if, evaluation) | Run → all | 04 l. 7–8 · Acc | Always valid |
| H-3 | Mode stamp | Live, replay or historical-contaminated | Run → all | S8B l. 128 (DR-5, a registered platform requirement, not accepted) · Draft | Unavailable until G8a decides DR-5 (→ S8) |
| H-4 | Problem ID | Universe × horizon × risk object | Run → all | CRO l. 90 · OD (D3.1) | Always valid |
| H-5 | Protocol component and version | DEL-n and its version under which the record was produced | Run → all | S417-D1 · Acc (owner decision S417-D1) | Inapplicable for records outside DEL-1 … DEL-6 |
| H-6 | Producer identity | Role; the active mandate version; instance; model provenance for agent producers (provider, exact model version, declared training cutoff, fine-tune date, clean-window flag); for deterministic producers, method ID and version and code commit | Producer → all | ADR-0026 l. 64; TAX l. 101, l. 115; S8B l. 132 (DR-9); 04 l. 16, l. 19 · Acc (provenance on text artefacts); DR-9 fields Draft | Mandate version unavailable until mandates exist (→ S4.18 / S4.20, S4.2b) |
| H-7 | Enablement profile ID | Which agent decision points ran as agents and which at their fallback (§9.4) | Run → all | 05 l. 10 (R2); ANG review R-1 · Acc (R2); profile Lead support | Always valid once defined by the run |
| H-8 | Trace keys | Keys placing the record in `CIO decision → proposals → methods/evidence (with consumer use) → data/fact snapshot → Effective PS → Declared PS` | Producer → trace chain | ADR-0026 l. 180 · Acc | Always valid |
| H-9 | Lane | Production deliberation or research lane | Producer → all | ADR-0024 l. 14–16 · Acc | Always valid |
| H-10 | Record class and standing | Class: governed decision, governed non-decision, or deterministic artefact (not a role decision). Standing: actual (a live recommendation run) or counterfactual research or evaluation output (§2.3) | Producer → all | ADR-0026 l. 61, l. 179; 04 l. 7 · Acc | Always valid · encoding S4.20 |
| H-11 | Exposure reference | For agent-produced assessment records: the four exposure layers (§9.1) | Run → S12, S16 | M3 (INPUTS l. 217); ANG review R-2 · Lead support | Inapplicable for deterministic records |
| H-12 | Resource-use reference | The observed resource consumption attributable to the role invocation or computation that produced the record (for example model calls, tokens and compute), carried or referenced, and attributed to the role and instance (H-6) or to the run (H-2). Kept apart from its monetary cost, a conversion S8 defines, and from investment implementation costs (transaction costs, taxes, FX; layer 8, 05 l. 31), which are not deliberation resource use. A deterministic computation consumes resources although it uses no LLM tokens: its consumption is recorded, never assumed to be zero. Cost responsibility is a mandate field (ADR-0026 l. 58). No cost estimate, pricing convention or resource budget is set here | Run → audit; S17 | ADR-0026 l. 58, l. 182 · Acc (mapping required); measurement, attribution, storage and monetary conversion S8 | Unavailable until S8 specifies the capture, and wherever the information was not captured (→ S8): recorded as unavailable, never as zero and never filled by an estimate |

### 2.2 Proposal fields

| # | Field | Meaning | Source · class | Status cases · downstream owner |
|---|---|---|---|---|
| P-1 | Method, contract and configuration | Method ID; Method Contract version; configuration hash (method ID + contract version + bindings + parameter values) | TAX l. 208–209 · Acc | Valid |
| P-2 | Round and supersession | Round index (0 = original); `supersedes` the predecessor; the full supersession chain | TAX l. 89, l. 180; CRO l. 106 · Acc | `supersedes` inapplicable at round 0 |
| P-3 | Revision category | ADR-0024 §2 category for each change made in a revision (§7) | ADR-0024 l. 17–28; TAX l. 89 · Acc | Inapplicable at round 0 · codes S4.20 |
| P-4 | Funnel and evaluation status | DELIBERABLE in the run, by eligibility result ID; empirical-evaluation status (`UNEVALUATED` or `EVALUATED (protocol vN)`) shown alongside; "not production-validated" label | 04 l. 18; ADR-0025 l. 38, l. 44–45; TAX l. 99 · Acc | A PROVISIONAL method is not deliberable (ADR-0025 l. 43) and produces no deliberation record. Evaluation status `UNEVALUATED` until S7 |
| P-5 | Candidate kind | Deliberable PC proposal; declared composition; research candidate (excluded, §5.6) | SIGPC l. 212; ADR-0024 l. 14–15; CRO l. 82–83 · Acc | Vocabulary S4.20 |
| P-6 | Family | M.PC family attribute (A heuristic; B return-optimised; C risk-structured; D non-traditional; E agentic-context) | TAX l. 58 · Acc | Valid |
| P-7 | Outputs and basis | Risky mix w (1′w = 1, before the exposure rule) and final portfolio p (after it), with the exposure rule's ID; the basis label of every comparison | CRO l. 93; ADAPT l. 76 (S47-D6: candidates compared at equal risk) · Acc (owner decision S47-D6) | Valid |
| P-8 | Validity | Valid proposal, or a typed failure record with failure code; fields of a failed proposal are "unavailable" with that code, never imputed | GHR l. 233 (I-2); CRO l. 84 · Acc | §12 |
| P-9 | Group memberships | Memberships under the declared grouping rule; the rule's ID and version (§6.5) | CRO l. 410–411 · Acc (owner decision S416-D2) | Interim rule exact identity; reserved fields filled when S414-OD-7 specifies them |
| P-10 | Justification | Written justification, with citations (§4) | TAX l. 89, l. 101; BASE l. 108 · Acc | Unavailable when the PC role runs at fallback (R2): recorded as such, never filled |

### 2.3 Record classes: decisions, non-decisions and counterfactual outputs

ADR-0026 defines the Decision Record as an "Immutable record of a decision **or non-decision** by a role or authority", carrying trace keys, inputs consumed with their declared use, authority exercised, rationale and state (ADR-0026 l. 61). It requires one for "every decision and non-decision" (ADR-0026 l. 179). The requirement names no exemption by run kind.

Four questions are kept apart:

| Question | Governed by | Treatment |
|---|---|---|
| 1. Is the event a governed decision or non-decision? | ADR-0026 l. 61, l. 179 | A role's output within its authority is a decision by that role. A protocol step that called for a role's output and received none is a non-decision. When a role's registered deterministic fallback operates (05 l. 10, R2), the output stays attributable to that role's assigned function and governed decision point and is the role's decision or non-decision, because an instance may be deterministic code (ADR-0026 l. 59; `INFERENCE`). Attribution is recorded as set out at the end of this section. A deterministic method's computation (assignment, ballot validation, tally, blend, shortlist, the M2 comparator path) is an artefact with its own records, not a role decision |
| 2. Is the output an actual investment recommendation or a counterfactual research or evaluation output? | The run kind (04 l. 7), carried as the record's standing (H-10) | Below |
| 3. Which record subtype and representation apply? | S4.20 (ADR-0026 l. 65) | REC.DECISION subtypes for deliberation, and how a counterfactual standing is marked, are S4.20's |
| 4. How is the record stored? | S8 (ADR-0026 l. 65) | Storage and retention are S8's |

**The answer to question 1 does not depend on question 2.** A run being counterfactual does not by itself exempt a decision or non-decision made within it from ADR-0026 l. 179. Questions 3 and 4 decide how a required Decision Record is typed and stored, not whether it exists.

| Class | What it covers in deliberation | Record |
|---|---|---|
| **Actual governed decision** | A role's output within its authority in a live recommendation run (04 l. 7): a review, a ballot, CRO commentary, a revision, the CIO's choice. None of these except the CIO's choice is an investment decision. The approved investment decision is the CIO's recommendation approved by the investor (ADR-0026 l. 187–188) | A Decision Record (ADR-0026 l. 179) referencing the artefact. `INFERENCE`: reviews, ballots, commentary and revisions are treated as role decisions, as S4.16 treats each CRO report (CRO l. 109). The peer reviewer's mandate values (F4) stay with S4.18 / S4.20 and S4.2b |
| **Actual governed non-decision** | A protocol step in a live recommendation run that called for a role's output and received none: a review or ballot not submitted, a selected proposal not revised, absent commentary, a proposal failing to compute, the CIO declining to recommend a change | A Decision Record with the non-decision state and its reason (ADR-0026 l. 179; CRO l. 109, "including a no-report outcome"). **The absence of a transaction or of an output does not remove the requirement** |
| **Counterfactual research or evaluation output** | Outputs of backtest, what-if and evaluation runs (04 l. 7), including the ANG review R-1 rungs run for evaluation (§9.4); shadow and replay tests (REC.TEST, TAX l. 150); and the deterministic comparator path where a live run also computes it (M2, a candidate; INPUTS l. 216) | Artefacts and records under their own run identity, run kind and enablement profile (H-2, H-7), evaluated through REC.EVALUATION (TAX l. 147). **Never represented as an actual approved investment decision.** A role's decision or non-decision within such a run falls under question 1 like any other; its Decision Record carries the counterfactual standing (H-10) |

- **Replays.** 04 defines replay mode for the agentic layer: every agent output is archived, and replay mode "re-runs everything downstream deterministically from archived agent outputs" (04 l. 33; 05 l. 15). Within that defined operation the recorded agent outputs are reused, not obtained anew: a replay reconstructs the recorded decisions and non-decisions and does not silently regenerate or replace a historical agent judgement, and its records reference the original ones (`INFERENCE`). The deterministic downstream computation is re-run, so the restriction does not limit deterministic reproduction.
- **Runs that generate new decisions are not replays.** A run that obtains new agent outputs or makes new decisions on recorded inputs, such as a counterfactual or evaluation run, is a separately identified run under its own run kind, mode stamp and enablement profile (04 l. 7; H-2, H-3, H-7). It falls under question 1 and stays subject to the existing run-kind, mode, evaluation and governance requirements. S4.17 adds no run classification and no evaluation mechanism.
- **Narrow downstream question (S4.20, with S8 for storage):** how a Decision Record made within a counterfactual run is typed and marked so that it cannot be read as an approved decision. This decides representation, not whether the record exists.
- No new record type and no research methodology is introduced.

Research-oriented peer review (ADR-0024 l. 14) is neither production deliberation nor a counterfactual output. Its records carry the research-lane label (H-9) and are governed by the research lane (ADR-0024 l. 10–16; TAX l. 231).

**Attribution when a fallback operates.** Six attributes are recorded apart, so that they stay available for evaluation, resource attribution (H-12) and learning:

| Attribute | Recorded in | When the role's deterministic fallback operates |
|---|---|---|
| Accountable role or function | H-6 (role, mandate version) | The role whose decision point it is |
| Actual computational producer | H-6 (instance) | The deterministic code that ran |
| Agent or fallback operation | The decision point's state in the enablement profile (N-a, H-7); distinct from the mode stamp (H-3) | Deterministic fallback |
| Method and computational provenance | H-6; P-1; E-1, E-2 (§5.5); the run (H-2) | Method ID and version, configuration, code commit and run reference |
| Applicable Decision Record | Question 1 (ADR-0026 l. 179) | The role's Decision Record, as for an agent output |
| Actual LLM involvement | H-6 model provenance; the run manifest's LLM layer (04 l. 19) | None; the LLM-specific fields are inapplicable (§5.5) |

- A deterministically generated output is never represented as an LLM judgement. A field that only an agent fills, such as the written justification (P-10), is recorded as unavailable at the fallback, never filled.
- Attribution to the accountable role does not establish intellectual or computational authorship.
- The R2 fallback architecture (05 l. 10) and ADR-0026's recording obligations are unchanged. No new role, fallback mechanism or governance category is introduced.

### 2.4 Lifecycle

- **Artefacts:** `VALID → STALE → SUPERSEDED` (TAX l. 227).
- **Records:** immutable. A correction is a new record referencing the original (TAX l. 213).
- **Revision:** a revision is a new A.PROPOSAL; the original stays referenced (TAX l. 210).
- Nothing is deleted while a record references it (TAX l. 210).

---

## 3. The reviewer packet

The packet is the A.EVIDENCE_PACKET delivered to one reviewer invocation: items, horizon and admitted uses (TAX l. 87). It is assembled deterministically. The packet schema is RQ-34's (OQ l. 44; S8, S12). The S4.17 row lists eight items a reviewer needs (PLAN l. 472). Each maps to existing fields; none is newly computed here. The Method Contract's agent-readable part (ADR-0024 l. 41) is referenced by method ID and contract version.

| # | Item | Fields in the packet | Source · class | Status cases |
|---|---|---|---|---|
| R-a | Objective | The contract's objective and economic intuition; the proposal's justification (P-10) | ADR-0024 l. 41; TAX l. 89 · Acc | Justification unavailable at fallback (P-10) |
| R-b | Assumptions | The contract's assumptions, expected-return dependence and risk-model dependence | ADR-0024 l. 41 · Acc | Valid once the contract exists (S4.20) |
| R-c | Inputs | The contract's inputs used and inputs deliberately not used; every consumed object ID on the card (μₑ and Σ by ID, A.RISK ID and version, Effective PS version, data and fact snapshot IDs); the configuration hash (P-1) | ADR-0024 l. 41; CRO l. 88–95, l. 105–107 · Acc | Binding failure is a failure record (CRO l. 122) |
| R-d | Risks | The card's standard risk metrics and family lines; the contract's known failure modes; interim-risk-limit fields where present | CRO §6, §12, §13; ADR-0024 l. 41 · Acc (S4.16) | Per CRO §17.2 (each U with its destination) |
| R-e | Sensitivity | κ(Σ) and the problem-portfolio fields; the risk-model sensitivity line and the materiality flag, **informational only**; the contract's known sensitivities | CRO §7; CRO l. 58 (S416-D6) · Acc (S416-D6); sensitivity line OD (D3.5) | Sensitivity line U → S10 (CRO §17.2); materiality flag U → S7 after S12 |
| R-f | CMA use | μₑ identity by ID; the implicit expected-return belief; the SCH-2 diagnostic; the transfer coefficient; the contract's expected-return dependence | CRO §8 · OD (D3.9) for μₑ's identity; otherwise Acc (S4.16) | Per CRO §17.2 |
| R-g | PS compliance | Hard-constraint check results, which are binding and not re-decided by reviewers; soft-target misses with the 07 §3 owner response | CRO §5; 05 l. 11 · Acc | Per CRO §5 |
| R-h | Differences | Pairwise distances, nearest neighbour, distance to base (compositions), exact-identity flags, group memberships with the grouping rule's ID and version; the contract's valid comparison dimensions and invalid comparisons | CRO §9.1–§9.2; ADR-0024 l. 41 · Acc (S416-D2, D3) | Incomparable pair: no valid distance (CRO l. 406) |
| — | Lifecycle and status | Proposal version and supersession chain; funnel and evaluation status; candidate kind; family; the basis of w and p (P-2, P-4 … P-7) | §2.2 · Acc | — |

**Notes:**
- The scoring composite is not part of the card or the packet's evidence fields. It is a separate S12 object (CRO l. 76; ISSUES l. 42, ANG-24).
- The PC-E2 contrast report is specified as CIO input (ESC-2; CRO l. 486–499). Whether reviewers also receive it is S12's.
- Agent-readable summaries state source findings as the sources phrase them (ISSUES l. 63, ANG-45). The packet carries the contract text by version and adds nothing.
- The packet records its own ID on every review and ballot it supports, so that "presented" can be distinguished from "available" (§9.1).

---

## 4. Evidence citation and consumer use

### 4.1 What a deliberation record may cite

| Kind | Identity in a citation | Source · class |
|---|---|---|
| **Descriptor**, including every card value | Descriptor ID; its R8 fields (value or status, method ID and version, comparison universe, timestamps, provenance, staleness); its horizon and admitted interpretations per consumer role | 05 l. 51; CRO l. 113–116; ADR-0026 l. 163–165 · Acc |
| **Artefact** (proposal, CRO report, review, ballot, tally, A.REGIME, A.CMA, A.RISK, eligibility result) or **record** (Decision Record, challenge) | Artefact or record ID (H-1) | TAX l. 181, l. 210 · Acc |
| **Agent-requested analysis result** | Enters the packet as descriptors with its request log; cited by descriptor ID and request ID; the request count per agent and run is shown with the results | ADR-0027 D4.4 (l. 100–103) · OD (ESC-5); OQ l. 44 (ESC-5 point 2) |
| **Retrieved external item** | The S417-D2 fields (§4.2) | Acc (owner decisions S417-D2, ESC-5) |
| **Method Contract text** | Method ID, contract version, section | ADR-0024 l. 39–41 · Acc |
| **Policy Statement clause** | Effective PS version and clause ID | CRO l. 94; 05 l. 12 · Acc |

**A number in a deliberation text resolves to a descriptor ID, or it is flagged.** The "R8 lint" is DR-4 (S8B l. 127), a registered platform requirement. Its mechanism is S8's. The citation obligation itself is 05 R8 (Acc).

### 4.2 Retrieved external items (S417-D2)

**Governing sources:**
- **ESC-5 point 1** (owner decision, 2026-12-02; OQ l. 44; Acc). An agent may retrieve and present new information during a run (web, reports, news) as **flagged, unverified evidence**, with its source and retrieval time. It may inform the narrative and bounded choices, never a computed input. In replay the as-of gate applies.
- **ESC-5 point 3.** The durable path: the agent proposes a source or fact → verification (03; RQ-08) → registry → ingestion in code → a descriptor that later runs can cite.
- **S417-D2** fixes the citation fields. They take the identity and timing part of candidate condition N-1 (NEWS l. 117).

| # | Field | Meaning | Status cases |
|---|---|---|---|
| X-1 | Source | The publisher or originating service as identified at retrieval | Valid; unavailable with reason |
| X-2 | Locator | The address or identifier used to retrieve the item | Valid |
| X-3 | Publication time | The time the source states the item was published | **Unavailable when the source states none, or it cannot be established**: recorded as such |
| X-4 | Retrieval time | When the agent's tool retrieved it | Valid |
| X-5 | Content hash | Hash of the content as retrieved (normalisation: S8) | Valid |
| X-6 | As-of check result | The result of the applicable as-of check against the assessment point's as-of time: passed; failed; not establishable (with reason) | "Not establishable" whenever X-3 is unavailable or the historical identity of the content cannot be established |
| X-7 | Verification flag | Unverified, unless the item reached the registry through ESC-5's durable path, in which case it is cited as a descriptor (§4.1), not as a retrieved item | ESC-5 (Acc) |

X-1 … X-6 are S417-D2's fields. X-7 is ESC-5's existing verification flag: ESC-5 sends its schema fields ("verification flag, retrieval time, request ID") to S8 and S12 (OQ l. 44). No field is added beyond these.

**Three questions kept apart:**
1. **Temporal availability** (X-3, X-6): could the item have been known at the as-of time?
2. **Source reliability:** is the content factually reliable? The fields do not assess it. The item stays flagged unverified (X-7). **No reliability-scoring method is introduced.**
3. **Permitted consumer use:** may this role use it, and how? This is governed by the role's mandate (F6, ACC l. 21; values S4.18 / S4.20, S4.2b), by ESC-5 (narrative and bounded choices only) and by the declared use (§4.3).

**Passing an as-of check establishes neither factual reliability nor authority to use the content.** A current retrieval time alone does not establish that the content existed in the same form at an earlier evaluation date. Where publication time or historical content identity cannot be established, the limitation is recorded, and the item is not treated as point-in-time verified.

**Boundaries:**
- A retrieved item is contextual material, distinct from an authoritative numerical evidence descriptor.
- It never becomes a number in a calculation (05 R1, R8; NEWS l. 99, l. 156).
- No text-to-signal capability, no new data provider, no source acquisition, no unrestricted web access for every role, and no change to existing evidence rights is introduced.
- The as-of gate's mechanism is DR-1 (S8B l. 124; S8).
- What is kept apart for downstream stages:
  - storage of retrieved text as its terms allow (N-6, NEWS l. 122; 05 R7 archives inputs, so where text cannot be stored the citation and hash remain and replay fidelity is limited, which is recorded);
  - credentials (N-7);
  - untrusted-content handling (N-3, NEWS l. 119);
  - licensing.

  These go to S6 / S8. The evidential weight of replays (N-2) goes to S7 / S17; correlated reading (N-8) to RQ-56.
- NWS-4 (NEWS l. 146; the S416-D8 row-15 lead, CRO l. 639) stays a lead. Only its citation form is specified here.

### 4.3 Consumer-use records (ADR-0026 §8.3)

S4.17 carries the consumer obligation for the deliberation consumers (CRO l. 116): peer reviewers, the CRO's commentary, the PC role in revision, and the CIO as consumer of deliberation records. Each consumer writes REC.EVIDENCE_USE entries (TAX l. 151):

| # | Field | Meaning |
|---|---|---|
| U-1 | Consumer | Role, instance, invocation (H-6) |
| U-2 | Supported record | The review, ballot, commentary, revision or CIO choice the use supports |
| U-3 | Cited item | Per §4.1 |
| U-4 | Declared use | One category below |
| U-5 | Admitted interpretation relied on | For descriptors: the admitted interpretation for this role (ADR-0026 l. 163–165). A declared use outside the descriptor's admitted interpretations is not a permitted use. Detection and handling: S8, S12 |

**Declared-use categories** (aligned with CRO §0.4's four consequence categories, CRO l. 57–63; codes S4.20):
1. **Binding-result reference.** The consumer cites a hard-constraint result. It cannot alter or waive it (05 R3).
2. **Deliberative.** Card or artefact evidence informs a review, ballot, commentary, revision or CIO judgement (CRO l. 61).
3. **Informational.** The sensitivity line, the materiality flag and D8(f) content. They never ground an eligibility, selection, weighting, estimator or approval claim (CRO l. 58–59, S416-D5 and S416-D6). Deliberation creates no consequence path for them.
4. **Contextual.** Retrieved external items: flagged, unverified, never a computed input (§4.2).
5. **Challenge.** A challenge to a descriptor's applicability, written as REC.CHALLENGE (§8). The descriptor is unchanged.

The same evidence may be consumed by several roles. That is legitimate when logged and is not automatically duplication (ADR-0026 l. 167).

### 4.4 Backtest statistics: evaluation basis and authority

| Provision | Source · class |
|---|---|
| Each backtest statistic declares its actual evaluation basis under the S7 protocol (for example in-sample on the estimation window, or out-of-sample). No protocol, window or basis is chosen here | CRO l. 198 · Acc (S4.16) |
| In-sample statistics are labelled in-sample in every report | GHR l. 240 (I-9); CRO l. 46, l. 198 · Acc |
| An out-of-sample result is not labelled in-sample merely because it uses historical observations | CRO l. 198 · Acc (S4.16, C-2) |
| Shown with sampling uncertainty | `[contingent: ADR-0027 D4.1]` (CRO l. 200) · Ctg |
| ADR-0027 D4 point 1's "labelled in-sample" is read as applying to statistics that are in-sample (`INFERENCE`). Reconciled at ADR-0027's G4 formal acceptance review; ADR-0027 is not amended | CRO l. 199, l. 640 · reading approved by the owner 2026-12-07 |
| "An attractive backtest never makes a method admissible." Empirical evaluation is a separate axis. It informs CIO weighting and selection evidence, and is not a precondition for admission or deliberation | ADR-0025 l. 38–41 · Acc |
| Runtime backtest statistics are never evidence for methodological admission and never a Method-Library selection criterion: this wording is D4.2's own | ADR-0027 l. 98 · `[contingent: ADR-0027 D4.2]` |

**Applied to deliberation:**
- A reviewer may cite a backtest statistic as deliberative evidence, with its basis label and, where available, its uncertainty.
- Deliberation decides no admission, eligibility or Method-Library question. It operates on the deliberable set (05 R5), so no deliberation record is admission evidence.
- Nothing here extends ADR-0025's boundary into a prohibition on other uses of evaluation evidence. ADR-0025 itself assigns evaluation evidence a role in CIO weighting and selection (ADR-0025 l. 39, l. 42).
- Backtest statistics are U → S7 for every family (CRO §17.2). Agent-requested analyses are not card fields (CRO l. 697).

### 4.5 Uses no deliberation record may make

- Compute, alter or re-normalise evidence (ADR-0026 l. 169; 05 R8).
- Pass an LLM-produced number into a calculation (05 R1).
- Claim authority from an indicator (ADR-0026 l. 168).
- Ground an eligibility or selection claim on an informational output (S416-D6).
- Treat D8(f)'s stationary-point grouping as proposal grouping (S416-D5; §6.5).
- Turn a retrieved item into a number (§4.2).
- Reinstate an excluded method (05 R5).
- Adjust a belief to a preference (05 R6), or alter the Policy Statement (05 R4).

---

## 5. Peer-assessment records

### 5.1 Assignment record (DEL-1)

- **Adopted:** intra- and inter-category review (ADR-0023 l. 67).
- **Not adopted:** random assignment and the two-reviewer design (ADR-0023 l. 78). The algorithm, its balance and its treatment of category E are S12's (ISSUES l. 54, ANG-36).

| # | Field | Meaning | Source · class | Status cases · owner |
|---|---|---|---|---|
| A-1 | Rule and version | DEL-1 component version; the assignment rule's ID | S417-D1 · Acc (owner decision) | Rule content S12 |
| A-2 | Seed | Every random seed used | 04 l. 20 · Acc | Inapplicable for a non-random rule |
| A-3 | Population | The deliberable proposals of the problem and run, by ID; research candidates and failures excluded with reasons | 05 l. 13; CRO l. 82–84 · Acc | Valid |
| A-4 | Pairs | For each pair: reviewer (role, instance), assessed proposal (ID, version, author role and instance) | TAX l. 93 · Acc | Valid |
| A-5 | Category relation | Intra- or inter-category, by the M.PC family attribute (P-6) | ADR-0023 l. 67; TAX l. 58 · Acc | Valid |
| A-6 | Self relation | Whether the reviewer is the assessed proposal's author role or instance (§5.4) | `INFERENCE` from ADR-0023 l. 30–33 (role ≠ runtime) | Valid |
| A-7 | Group relation | Whether reviewer-side and assessed proposals share a group under the declared rule, as visible at assignment (§6.5) | CRO l. 410 · Acc (S416-D2) | No exclusion follows automatically |
| A-8 | Feasibility and declared exceptions | Whether each required relation was feasible in this deliberable set; each exception, with its reason | ADAPT l. 84 (B-12: "forced pairs declared"); GHR l. 194 · Acc (B-12); feasibility report Draft | Permitted exceptions S12 |
| A-9 | ESC-3 fields | Per pair (§5.5) | Acc (owner decision ESC-3) | §5.5 |

**Representation.** The pair list (A-4) is fixed when assignment is made and recorded against the run, by reference from the run manifest (04 l. 20). It is not derived from completed reviews. Each assigned pair resolves to exactly one A.REVIEW, or to one non-decision Decision Record carrying the same reviewer, assessed proposal and version (V-9). An assigned pair therefore stays reconstructable when no review is submitted. Whether the pair list is carried in the manifest itself or in a record the manifest references is S4.20's and S8's. No new assignment artefact is introduced.

**C-1 (ANG-36; owner confirmation 2026-12-07).** The forced Researcher ↔ Adversarial Diversifier pairing does not arise under the current production roster and eligibility conditions:
- PC-E1's outputs are research candidates, excluded from production deliberation (ADR-0024 l. 14–15; CRO l. 83; AGENTIC l. 278).
- At `7b916b0`, PC-E2 is not admissible until k is set (CRO l. 499). Production category E therefore has no deliberable member at present.
- If PC-E2 is admitted and is the only deliberable category-E proposal, an intra-category peer assessment of it is unavailable. A-8 records the category relation, the applicability and the declared exception.
- **Feasibility is determined by each run's actual deliberable set**, including future admitted configurations and compositions. This document does not state that PC-E2 can never receive an intra-category review.
- The assignment algorithm, the treatment of category E and the permitted exceptions are S12's.
- Research-oriented review involving PC-E1 stays in the research lane (§5.6).

### 5.2 Review record (DEL-2; A.REVIEW)

| # | Field | Meaning | Source · class | Status cases · owner |
|---|---|---|---|---|
| V-1 | Header | H-1 … H-12; the assignment reference (A-4) | §2.1 | — |
| V-2 | Assessed version | The proposal ID and version reviewed, and the CRO report and card IDs read | TAX l. 89, l. 91–92 · Acc | Valid |
| V-3 | Packet | The A.EVIDENCE_PACKET ID (§3) | TAX l. 87 · Acc | Valid |
| V-4 | Verdict fields | The structured assessment | TAX l. 93 ("structured fields plus text") · Acc (type) | Structure S12 |
| V-5 | Objections | Each with ID, type, claim, grounding and status (below; lifecycle §8.2) | 05 l. 51 · Acc (grounding); typing `INFERENCE` | Codes S4.20 |
| V-6 | Citations and consumer use | Per §4; REC.EVIDENCE_USE entries | ADR-0026 l. 166 · Acc | Valid |
| V-7 | ESC-3 fields | §5.5 | Acc (owner decision ESC-3) | §5.5 |
| V-8 | Release state | Written before or after release of others' reviews (§9.2) | BASE l. 125; INPUTS l. 217 (M3) · Acc (ANG order registered); M3 Lead | Barrier mechanism S12, S8 |
| V-9 | Decision Record | Governed decision or non-decision (§2.3). When no review is submitted, the non-decision record carries the assigned pair: reviewer, assessed proposal and version (A-4) | ADR-0026 l. 179 · Acc | Non-decision when no review is submitted |

**Objection types** (`INFERENCE`; drafting from accepted provisions; codes S4.20):

| Type | What it asserts | Grounding required | How it can be resolved |
|---|---|---|---|
| **Factual** | What the evidence shows or what the proposal did (an input ID, a constraint result, a computation) | Cites the descriptor or artefact (05 R8) | By evidence; a revision under category 1 or 4 where an implementation or input error is shown (ADR-0024 l. 18, l. 21) |
| **Methodological** | Suitability, assumptions, sensitivity or failure modes of the method or its configuration | Cites the contract text or card evidence | A revision under categories 2, 3, 5 or 6 where the contract allows (ADR-0024 l. 19–23). A different method is a different method ID through the research lane (TAX l. 192), never an in-run change |
| **Preference application** | How existing investor preferences or constraints are interpreted or applied in the proposal; for example, that a proposal does not adequately account for an existing turnover preference | Cites the Effective Policy Statement clause | By evidence or explanation, or by an authorised revision within the existing Method Contract and ADR-0024 §2, within parameter authority (ADR-0024 l. 17–23, l. 29–34). The preference itself is not changed: the Policy Statement is read-only to agents (05 R4), a user-authorised parameter is not changed by the PC agent (ADR-0024 l. 32), hard constraints stay binding code checks (05 R3), and no market estimate is adjusted to fit a preference (05 R6) |
| **Preference change** | That the investor's preferences or constraints should change | Cites the Policy Statement clause | Only through the applicable Policy Statement governance and approval (07; 05 R4). Never resolved by agents in the run; recorded and routed |

- The reviewer assigns the type. The author may contest it in its response, and the contest is recorded.
- Untyped objections are recorded as untyped, not dropped.
- No revision category is added and no revision permission is widened (ADR-0024 §2).

### 5.3 CRO commentary

- **Neutrality.** The CRO scores risk and comments; it does not vote and sets no weights (CRO l. 41; ACC l. 55, a DRAFT stub consistent with it).
- **Timing.** The commentary is produced before peer review (BASE l. 124).
- **Record.** It is the agent-written component of A.CRO_REPORT (§1.2; representation approved by the owner 2026-12-08). It stays distinguishable from the report's deterministic diagnostic fields, which M.DIAGNOSTIC produces. It carries its own authorship and provenance (H-6: the CRO role and instance, with model provenance), H-1 … H-12, its citations (§4) and its own consumer-use entries (§4.3).
- **ESC-3** applies to it against the proposers (§5.5).
- **Revised proposals** receive their own A.CRO_REPORT and A.CARD (CRO l. 82: candidates "including revisions"; GHR l. 200).
- **No new role is introduced.**

### 5.4 Self-relations: what governs each case

ESC-3 concerns **model-family separation** between assessor and assessed, where feasible. No general prohibition on self-assessment is derived from it, and none is adopted here.

| Case | Governing source | Status | What is recorded |
|---|---|---|---|
| **Peer assessment of one's own proposal** | ANG: each agent reviews two *peers* (BASE l. 110). The third-party code assigned a single-member family's agent to review itself; the DRAFT implementation review proposes "no self" as a fix (GHR l. 194) | ANG registered baseline mechanics, not adopted: assignment and the two-reviewer design are research objects (ADR-0023 l. 78) → **S12** (ANG-36) | A-6 self relation; A-8 exceptions |
| **Self-voting** | ANG's modified Borda excludes the voter's own proposal (BASE l. 86, l. 111; ISSUES l. 19); the DRAFT review notes a "self-vote guard" (GHR l. 196) | ANG registered baseline mechanics, not adopted: exact voting mechanics are research objects (ADR-0023 l. 77) → **S12** (ANG-01) | B-6 ballot-rule exclusions with reason; B-4 author relation |
| **Internal self-checking** (a role checking its own output before submission) | No restriction in the governing records. Deterministic gates (schema, hard constraints, by-reference numbers) are code checks (05 R3; GHR l. 195, l. 232) | Not an assessment of another role | No assessment record; gate results are recorded by the gate |
| **Reconsidering one's own proposal during revision** | ADR-0024 §2: the author may revise within categories 1–6, including responding to CRO and peer criticism (ADR-0024 l. 20) | Acc | §7 revision fields |
| **Model-family separation** | ESC-3 (OQ l. 65) | Acc (owner decision ESC-3) | §5.5 |

Related but distinct:
- **M4 "judge ≠ author"** (INPUTS l. 218) is the candidate mitigation that ESC-3 generalises (OQ l. 65).
- **L-6 "judge ≠ author"** (ADR-0027 l. 49) concerns learning changes (Ctg). It is not a deliberation rule.

### 5.5 Assessor independence metadata (ESC-3)

ESC-3 (owner decision 2026-12-02; OQ l. 65): "A role that assesses others uses a different LLM family from the roles it assesses, where feasible: the CRO's commentary and the CIO against the proposers, and peer reviewers against the proposals they review."

| # | Field | Meaning | Status cases |
|---|---|---|---|
| E-1 | Assessor identity and provenance | Assessor role and instance (H-6). For an LLM instance, its model provenance. For an assessment produced through an authorised deterministic fallback (N-a), the fallback's method ID and version, configuration and code commit, and the run reference (H-2) | Valid. Only the LLM-specific provenance fields are inapplicable at a deterministic fallback |
| E-2 | Assessed producer identity and provenance | The assessed proposal's ID and version (P-1, P-2) and its producer: role and instance (H-6). For an LLM author, its model provenance. For a deterministic producer (the PC role at its R2 fallback), the method ID and version, configuration hash (P-1), code commit and run reference (H-2) | Producer identity, proposal identity, method and computational provenance, and the run and configuration references are always valid. Only the LLM-specific provenance fields are inapplicable where the assessed output had no LLM author |
| E-3 | Model-family labels | One label for each side that has an LLM author, under the S8 family taxonomy | **Unavailable until S8 defines the taxonomy**, with that reason and destination. Inapplicable for a side with no LLM author |
| E-4 | Same-family indicator | Same; different; unavailable (with reason); inapplicable (a side has no LLM author) | **Neither "unavailable" nor "inapplicable" is read as "different".** An unavailable comparison (labels not yet established) differs from an inapplicable one (no LLM author on one side). Neither establishes model-family independence |
| E-5 | Exception and reason | Where the families coincide: the applicable exception under the feasibility rule, and its reason | Feasibility rule S8, S12 |

- ESC-3's requirement is unchanged: where both sides have LLM authors, model-family separation applies where feasible.
- No provider is selected, and no routing is implemented.
- Heterogeneity stays a tested option (M5), and error correlation is measured (M6). Separation is not assumed to remove correlation (OQ l. 65).

### 5.6 Research-oriented peer review

- A research candidate may take part in research-oriented peer review. It receives no production CIO allocation (ADR-0024 l. 14–15).
- Research-lane review records carry the research-lane label (H-9). They never enter DEL-3 … DEL-5 inputs, the PC-E2 centroid (AGENTIC l. 278) or the CIO input set.
- Their governance is the research lane's (ADR-0024 l. 10–16; ADR-0030, TAX l. 231).

---

## 6. Ballot, tally, blend and shortlist records

### 6.1 Ballot (DEL-3; A.BALLOT)

ANG's ballot form (top five, a bottom flag, justifications; TAX l. 94; BASE l. 111) is registered and not adopted (ADR-0023 l. 77).

| # | Field | Meaning | Source · class | Status cases · owner |
|---|---|---|---|---|
| B-1 | Header and rule | H-1 … H-12; the ballot rule's ID and version | S417-D1 · Acc | Rule S12 |
| B-2 | Balloted set | The proposal IDs **and versions** the voter could rank | `INFERENCE` from BASE l. 111–114 and ISSUES l. 26 (ANG-08: revised and unrevised candidates reach the CIO) | Whether revised proposals are re-balloted: S12 |
| B-3 | Entries | The ranks or flags in the rule's representation, each referencing an exact proposal version, each with its justification and citations (§4) | TAX l. 94 · Acc (type); representation S12 | — |
| B-4 | Author and group relations | For each entry: whether the voter authored the proposal; the group memberships visible to the voter at ballot time, with the grouping rule's ID and version | CRO l. 410–411 · Acc (S416-D2) | §6.5 |
| B-5 | Validation | Valid, or invalid with the validation failure (M.DELIBERATION includes ballot validation, TAX l. 60) | TAX l. 60 · Acc | Validation rules S12 |
| B-6 | Exclusions applied | Any entry the rule excluded or disallowed, with the reason under that rule | Clarification 4 · Acc (owner) | No exclusion is established here |
| B-7 | ESC-3 and exposure | §5.5 per ranked proposal; H-11 | — | — |
| B-8 | Decision Record | Governed decision, or non-decision when no ballot is cast | ADR-0026 l. 179 · Acc | — |

**Dependency (S417-D1).** A different ballot representation may need a different tally. B-1 and T-1 therefore record compatible versions (§11.3).

### 6.2 Tally (DEL-3; A.TALLY)

| # | Field | Meaning | Source · class |
|---|---|---|---|
| T-1 | Rule and version | The tally rule; the compatible ballot-rule version | S417-D1 · Acc |
| T-2 | Inputs | The set hash of valid ballots; the invalid ballots and non-decisions, with reasons | §6.1 · Acc |
| T-3 | Totals | Per proposal version, in the rule's representation; tie status | TAX l. 95 · Acc (type); rule S12 |
| T-4 | Admitted use | **Not a weighting rule.** Input to DEL-4 / DEL-5 and to the CIO input set; never a portfolio weight | ADR-0023 l. 57; ACC l. 56 · Acc |

### 6.3 Vote–metric blend (DEL-4; A.TALLY)

| # | Field | Meaning | Source · class | Owner |
|---|---|---|---|---|
| L-a | Rule and version | The blend rule; its normalisation method ID | S417-D1; PLAN l. 440 (EQ-DEL-2) · Acc | S12 |
| L-b | Vote input | The tally ID (T-1 … T-3) | §6.2 | — |
| L-c | Metric input | The scoring composite's ID. It is a separate S12 object, not the card | CRO l. 76; ISSUES l. 42 (ANG-24) · Acc | Composite S12 |
| L-d | Regime input | The A.REGIME artefact's ID and version, where the rule is regime-dependent | UPSTREAM l. 266 · Acc | Weight table S12 (ISSUES l. 27, ANG-09) |
| L-e | Parameters | Each parameter's declared value source and its ADR-0024 §3 authority class | ADR-0024 l. 29–34 · Acc | Values not adopted (ADR-0023 l. 74); classes assigned with the mechanic, S12 |
| L-f | Output | The composite ranking per proposal version | TAX l. 95 · Acc | — |

### 6.4 Shortlist (DEL-5; A.TALLY)

| # | Field | Meaning | Source · class | Owner |
|---|---|---|---|---|
| S-a | Rule and version | The shortlist diversity rule | S417-D1; PLAN l. 441 (EQ-DEL-3) · Acc | S12 |
| S-b | Inputs | The composite ranking (L-f); family attributes from the Method Contracts; group memberships with the grouping rule's ID and version | GHR l. 198 (families from contracts; distance-based duplicate detection, I-3) · Draft (fix); I-3 Acc (GHR l. 234) | S12 |
| S-c | Output | The ordered shortlist; each substitution the rule made, with its reason; a feasibility status (for example, fewer families than the rule requires) | TAX l. 95 · Acc | Size and threshold not adopted (ADR-0023 l. 68; ADAPT l. 84) |

### 6.5 Duplicate groups in deliberation (S416-D2)

**Recorded:**
- the grouping rule's ID and version (CRO l. 411);
- the relevant group memberships (P-9);
- the memberships visible at each assessment point (A-7, B-4);
- the applicable assignment or ballot rule (A-1, B-1);
- any actual exclusion, with its reason under that rule (A-8, B-6).

**Not established:**
- No same-group exclusion follows automatically. The consequences of grouping for review, voting and ensemble construction are S12's (SIGPC l. 213; CRO l. 420).
- Exact identity is the interim rule, the same for the reviewer-facing flag and PC-E2's centroid; the two stay linked (CRO l. 410; AGENTIC l. 281).
- Economic grouping (algorithm, representative, weighting, metric, τ and its class) is S414-OD-7's (CRO l. 621).
- D8(f)'s numerical stationary-point grouping is separate from proposal grouping, and it does not determine PC-E2's weights (CRO l. 59; S416-D5). It appears in deliberation only as card content, with an informational declared use.
- No duplicate-grouping mechanism or deliberation consequence is selected here.

### 6.6 Dissent reports

A.TALLY's content includes dissent reports (TAX l. 95). ANG triggers them for bottom-voted methods, without a specified rule, content or consumer (ISSUES l. 50, ANG-32). Triggers and consumer → S12. Their content draws on §8's records.

---

## 7. Revision records (DEL-6)

ADR-0024 §2 settles what a revision may do (Acc; ANG-20, resolved by ADR-0024, ISSUES l. 38). ANG's selection of the top five to revise is registered, not adopted (§11).

| # | Field | Meaning | Source · class | Status cases · owner |
|---|---|---|---|---|
| D-a | Selection rule | The revision-selection rule's ID and version, and its input (for example the shortlist ID) | S417-D1 · Acc | Rule S12 |
| D-b | Outcome per selected proposal | Revised (a new A.PROPOSAL); not revised (non-decision with reason); failed (typed failure record) | ADR-0026 l. 179; GHR l. 233 · Acc | Valid |
| D-c | Supersession | `supersedes` the predecessor ID; round index | TAX l. 89, l. 180 · Acc | — |
| D-d | Category | ADR-0024 §2 category (1–6) for each change | ADR-0024 l. 17–23 · Acc | Codes S4.20 |
| D-e | Reason and trigger | The reason; the trigger review IDs and, for category 3, the CRO report IDs | ADR-0024 l. 28 · Acc | — |
| D-f | Before and after inputs | The input IDs and parameter values before and after, for every re-run | ADR-0024 l. 28 · Acc | — |
| D-g | Parameter authority | For category 6, the parameter's ADR-0024 §3 class showing that the PC agent may change it; a change outside authority is rejected | ADR-0024 l. 23, l. 29–34; GHR l. 239 (I-8) · Acc | — |
| D-h | Weight provenance | The weights come only from re-running the method in code. Whether the weight vector changed, tested on the recorded weights | ADR-0024 l. 26; CRO l. 396 · Acc | Text-only revisions (categories 2 and 3) leave weights identical |
| D-i | Objection responses | For each objection addressed to the proposal: accepted and addressed (with the ADR-0024 §2 category), explained, rebutted with reason, or routed. A preference-application objection is answered like any other, within existing authority. A preference-change objection is recorded and routed to Policy Statement governance, not resolved in the run (§5.2) | §5.2 · `INFERENCE` | — |
| D-j | CRO re-run | The revised version's A.CRO_REPORT and A.CARD IDs | CRO l. 82 · Acc | — |

**Linked constraints:**
- **PC-E2's centroid** uses valid round-0 proposals only. Revisions do not move c (AGENTIC l. 274; HANDOFF l. 1207). PC-E2's proposal records the centroid's set hash (AGENTIC l. 280).
- **The CIO input set** presents revised and unrevised candidates, with the version of each stated (ISSUES l. 26, ANG-08; ADAPT l. 142). The CIO's use is S4.18 / S12's.
- **Re-voting.** Whether a revised proposal is balloted again is S12's. B-2 makes either choice recordable.

---

## 8. Disagreement and dissent records

### 8.1 Kinds of disagreement and where each is recorded

UXL l. 498 lists three kinds of open disagreement: between scores, between agents, and between an agent and a deterministic signal. P6 routes sleeve-review disagreements into these records (ACC l. 77–79). Each kind reuses an existing object, so no new decision object is created.

| Kind | Record | Source · class |
|---|---|---|
| Agent against agent: objections | A.REVIEW objections (V-5), with lifecycle §8.2 | TAX l. 93 · Acc |
| Agent against agent: votes | A.BALLOT bottom flags or negative entries, with justifications (B-3) | TAX l. 94 · Acc (type) |
| CRO against proposal | CRO commentary (§5.3) | CRO l. 41 · Acc |
| Agent against deterministic evidence | REC.CHALLENGE, attached to the descriptor or cell; the descriptor is unchanged | TAX l. 152; ADR-0012 l. 48–53; SCORE l. 320 (T-4) · Acc |
| Sleeve-review disagreements (P6) | Structured notes as REC.CHALLENGE against Score Table cells, together with the sleeve review's Decision Record in the S4.16 evidence slot | ACC l. 77–79 (P6) · Acc (owner decision P6); slot CRO l. 118 |
| Between scores | The deterministic disagreement view of the score table. Referenced, not specified here | SCORE l. 322 (T-6) · Acc (type of view) |

### 8.2 Objection lifecycle and preservation

- **States:** open; answered in revision (D-i); rebutted; withdrawn by the reviewer; routed (a preference change, §5.2); unresolved at CIO input. State changes are new records (TAX l. 213).
- Four things are kept apart:

| | What it is | Treatment here | Owner |
|---|---|---|---|
| **Expressed disagreement** | Objections, dissent and challenges that a role has expressed and recorded: V-5 objections; B-3 bottom flags or negative entries with justifications; CRO commentary; REC.CHALLENGE | **All are preserved, with no threshold.** They are contents of immutable records (TAX l. 213), and the outputs containing them carry Decision Records (§2.3) | Established here |
| **Implicit difference** | Differences between assessments, proposals or numerical signals that no role has expressed as an objection, such as divergent ranks, scores or weights | Not recorded as disagreements. They stay derivable from the underlying records (B-3, T-3, P-7, card values) | — |
| **Identified disagreement** | A difference identified under an applicable comparison rule | Recorded with the rule's ID and version where such a rule exists. The score table's disagreement view is one existing case (SCORE l. 322, T-6) | Comparison rules and materiality thresholds: S12 (with the dissent triggers, ISSUES l. 50, ANG-32). The R-2 monitors stay a research lead (§9.5) |
| **Surfaced disagreement** | A disagreement chosen for presentation to the CIO or the investor | The dissent report or the CIO input set references it | Triggers S12 (ANG-32); presentation S14 (M8, INPUTS l. 222; ADAPT l. 85) |

- The Decision Record obligation (ADR-0026 l. 179) records each role's decisions and non-decisions. It does not by itself detect every implicit disagreement.
- No disagreement indicator, materiality rule or monitoring method is adopted. A difference between records is descriptive; it is not evidence of causal influence (§9.5).
- **Visibility:** expressed objections that stay open or unresolved remain retrievable by ID at CIO input, so none is lost. Which are surfaced, and how, is S12's and S14's.
- **Original and revised versions are both preserved.** An objection against round 0 stays attached to round 0, and its resolution references the revision.

---

## 9. Correlated-error support (M3, M4, M8; ANG review R-1, R-2)

The mechanisms M1 … M8 are candidates (INPUTS l. 211–222). The S4.17 row brings M3, M4 and M8 into scope as requirements to address (PLAN l. 472). S4.17 specifies the **records** they need; the mechanisms stay at their stages.

### 9.1 Four exposure layers (M3; R-2)

| Layer | Meaning | Reused record | Source · class |
|---|---|---|---|
| **Permitted** | What the role may access | The role's mandate (F6) and the packet's admitted uses | ACC l. 21 (Draft; values S4.18 / S4.20); TAX l. 87 · Acc |
| **Available** | What had been released to the role at the assessment point | The release record (§9.2): the artefact IDs released before the invocation | BASE l. 125 · registered ANG order |
| **Presented or retrieved** | What the invocation actually received or fetched | The A.EVIDENCE_PACKET ID; the agent's tool-call log (agent-requested analyses, retrieved items) | TAX l. 87; ADR-0027 l. 101 (OD) |
| **Recorded as used** | What the consumer declared it used, and for what | REC.EVIDENCE_USE (§4.3) | ADR-0026 l. 166 · Acc |

**Availability does not establish consumption, and recorded consumption does not establish causal influence.** The layers support descriptive comparisons only (§9.5).

### 9.2 Barrier and release records (M3)

- Each release event records its time, the artefact set released and the recipients. Reviews written before a release carry release state "before" (V-8).
- ANG releases reviews simultaneously after all are written (BASE l. 125). The DRAFT implementation review rates the count gate, schema gate and atomic release pattern "ADOPT (S12; mitigation M3, RQ-56)" (GHR l. 195): in its vocabulary, a pattern that may be ported after verification.
- The barrier mechanism is S12's and S8's. The record is specified here.

### 9.3 M4 and ESC-3

The fields are in §5.5. M4's mechanism, the model assignment per role, is S8's (S8B l. 129, DR-6; S8B l. 139).

### 9.4 Enablement profile (ANG review R-1: the decision-formation ladder)

**R-1** (OQ l. 26; Lead):
- D0 is the simple control; D1 is all-deterministic (= P1); D2 adds the CMA judge; D3 adds the PC agents' parameter choices; D4 adds the CIO's choice without peer review, vote or revision; D5 is the full process (= P2).
- Adjacent differences are conditional and order-dependent, not causal (ADR-0026 l. 205, M-4).
- Prospective only. The layer order is pre-registered at S7, and the ladder is "designed at S4.17".

**Record support** (no rung, configuration or order is adopted):

| # | Field | Meaning | Source · class |
|---|---|---|---|
| N-a | Profile | For each agent decision point in the run, its state: agent, deterministic fallback, or not run. ID and version | 05 l. 10 (R2) · Acc |
| N-b | Stamp | The profile ID on the run manifest and on every artefact of the run (H-7) | 04 l. 7–20 · Acc |
| N-c | Distinctness | The profile is distinct from the mode stamp (live, replay or contaminated; DR-5) and from the run kind (04 l. 7) | `INFERENCE` |
| N-d | Record class and standing | The profile decides neither. Whether a role output is a governed decision or non-decision follows ADR-0026 (§2.3, question 1); whether it is actual or counterfactual follows the run kind (04 l. 7; question 2). A ladder rung run for evaluation is a what-if or evaluation run: its outputs are counterfactual and evaluated through REC.EVALUATION, and a role deciding within it records its decisions and non-decisions with the counterfactual standing (H-10). A live run in deterministic-only or privacy mode (ADR-0023 l. 34–36) is a production run with every point at its fallback; the role decisions and non-decisions realised there by deterministic instances are actual and recorded under ADR-0026 §9.1, attributed to the role, with the producer, the fallback operation and the absence of LLM involvement recorded apart (§2.3) | 04 l. 7; ADR-0023 l. 34–36; ADR-0026 l. 59, l. 61, l. 179; TAX l. 147 · Acc; deterministic realisation `INFERENCE` |

- Whether the intermediate rungs D2–D4 are computed, and their order, are S7's.
- Which decision points exist is fixed by the roles' mandates and contracts (S4.18 / S4.20); the profile lists them as they are defined.

### 9.5 Groupthink and sycophancy monitors (ANG review R-2)

**R-2** (OQ l. 65; Lead): "Designed at S4.17, measured from S12, monitored at S16." S4.17 records what each monitor would need. **No indicator, threshold, intervention rule or evaluation method is adopted.**

| Monitor | Records it needs (all defined above) |
|---|---|
| (1) Dispersion of agent-influenced outputs against the deterministic-only path in the same run | Proposal supersession (D-c); the enablement profile (N-a); the deterministic path's artefacts, by run ID, where the run computes that path (M2, INPUTS l. 216; candidate, S8 / S12) |
| (2) Vote-bias matrix across runs | Voter role and instance (B-1); entries by proposal version (B-3); the card ranks referenced on the ballot's packet (V-3) |
| (3) Reversal after exposure against the independent first view | Exposure layers (§9.1); release state (V-8); the existing pre/post pairs: a reviewer's review against the same reviewer's later ballot, and round 0 against revision |

- These records support **descriptive comparisons** of reviews, ballots and revisions. A change between artefacts is not evidence of causal peer influence or of groupthink.
- **A sealed first-view ballot** would add a protocol step; it stays an S12 option.

### 9.6 M8: visible dissent

Records are in §8. Triggers go to S12 and presentation to S14 (ADAPT l. 85).

---

## 10. Learning hooks (criterion 24)

- Learning covers review and vote quality, CIO ensemble choices and CRO flags (ADR-0027 l. 32–37; ADAPT l. 102, B-40). Learning objects are captured from the first run (ADR-0027 l. 39; S8B l. 125, DR-2). `[contingent: ADR-0027 D1.1]`
- REC.EVALUATION is the type for "review and vote quality, CIO choice quality" (TAX l. 147; Acc as a type).
- **Records required from the first applicable run**, all defined above:
  - ballots by proposal version (B-3);
  - typed objections with grounding (V-5);
  - revision records (§7);
  - the enablement profile (N-a);
  - model provenance with the declared training cutoff on every agent record (H-6). L-7's clean window needs it: ADR-0027 l. 50, Ctg.
- Per-role evaluation (L-5, ADR-0027 l. 48) needs the role and instance on every record (H-6).
- ANG-37 (learning × correlated errors; ISSUES l. 55) stays with S8 and S17. L-4's guardrail on error correlation and proposal dispersion (ADR-0027 l. 47) can draw on the records here: proposal versions (§2.2), role and instance with model provenance (H-6), and the enablement profile (N-a).
- Evaluation methods, horizons and metrics are S7's and S17's. None is adopted here.

---

## 11. Protocol registration (S417-D1)

### 11.1 The components

| ID | Component | ANG mechanics registered (not adopted) | Equation | Realised by | Source |
|---|---|---|---|---|---|
| DEL-1 | Reviewer assignment | Each agent reviews two peers, one intra- and one inter-category; randomised with a recorded seed; 42 reviews. The lecture's "each candidate receives two" implies a balanced 2-in/2-out design | — | M.DELIBERATION (deterministic) | BASE l. 110; ISSUES l. 54 |
| DEL-2 | Peer review | LLM review of the two assigned peers, after the CRO reports; all reviews released simultaneously | — | Peer reviewer role | BASE l. 110, l. 124–125 |
| DEL-3 | Ballot and tally | Modified Borda: top five scored 5…1, a bottom flag −2, excluding the voter's own proposal. Lecture schema `{top_5[], bottom_1, top_1_justification, bottom_1_justification}`. Tie-breaking and ballot validation unspecified; Exhibit 4's "vote for two proposals" differs (ANG-01) | EQ-DEL-1 | Peer reviewer role (ballot); M.DELIBERATION (validation, tally) | BASE l. 111; ISSUES l. 19; PLAN l. 439 |
| DEL-4 | Vote–metric blend | Normalised vote and metric score blended with a regime-dependent weight (late-cycle 40/60; min–max normalisation inferred) | EQ-DEL-2 | M.DELIBERATION | BASE l. 112; ISSUES l. 27; PLAN l. 440 |
| DEL-5 | Shortlist diversity rule | The top five must span at least 3 of 5 families | EQ-DEL-3 | M.DELIBERATION | BASE l. 112; PLAN l. 441 |
| DEL-6 | Revision | The top five revise; they may revise their structured output | — | PC role, under ADR-0024 §2 | BASE l. 113 |

**Status of each layer:**
- **ADR-0024 §2 revision rules are adopted** (Acc), so DEL-6's constraints are binding. ANG's *selection* of who revises is registered only (ADAPT l. 84: "U (structure) / A (revision)").
- **Not adopted** (ADR-0023 l. 73–79): the points, the bottom flag, the 40/60 weights, the shortlist size and diversity threshold, random assignment and the two-reviewer design. These are research objects for S12 (ADAPT l. 84; ISSUES l. 19, l. 27, l. 54).
- **Method IDs.** The deterministic parts (assignment, ballot validation, tally, blend, diversity rule) are M.DELIBERATION (TAX l. 60). No DELIB- method ID (TAX l. 208) is assigned here; S4.16 likewise assigned no DIAG- method IDs. When DELIB- IDs are assigned is an open operational specification question. One reading is that they are assigned when S12 specifies a mechanic as a method; it is an `INFERENCE`, not a governing rule.

### 11.2 Four layers, per component

For every DEL-n:
1. the ANG source protocol is registered (§11.1);
2. the metadata is defined (§5–§7);
3. the adopted mechanism is S12's;
4. the values are S12's, calibrated under S7.

### 11.3 Versioning, replacement and dependencies

Each component is separately identified and versioned, and the run manifest records the version of each used (H-5; 04 l. 17). Components are replaceable **subject to compatibility and dependency requirements**:

| Component | Depends on |
|---|---|
| DEL-1 | The deliberable set; family attributes; the grouping rule, if S12 uses it |
| DEL-2 | DEL-1's pairs; the reviewer packet (§3) |
| DEL-3 | DEL-2's reviews being available to voters (in ANG's order); **the tally depends on the ballot representation** |
| DEL-4 | DEL-3's output scale; the scoring composite (S12); A.REGIME |
| DEL-5 | DEL-4's ranking; family attributes; the grouping rule |
| DEL-6 | DEL-5's shortlist, or another selection rule; ADR-0024 §2 |

- A component is never replaced without establishing compatibility with the components that depend on it.
- The existing Method Contract (machine contract: inputs, outputs, units, parameters; ADR-0024 l. 40) and dependency architecture (S4.22's dependency graph; TAX l. 13) govern this. **No additional replacement-governance mechanism is introduced.**
- **Alternative protocols** (debate-and-aggregate, mixture-of-agents, learned team strategies; INPUTS l. 130) remain subject to RQ-16 (OQ l. 26) and to the applicable downstream admission and evaluation process. A learned team strategy must be frozen and versioned per run (INPUTS l. 130).

---

## 12. Population by candidate kind (criterion 18)

**Legend:**
- **P:** the interface provides an applicable representation for the required information, subject to the actual availability of its inputs and to the applicable protocol. Each field keeps the CRO contract's four result kinds: valid, unavailable, undefined, inapplicable (CRO l. 155–168). As in the CRO contract, the interface is established and the numerical architecture is not (CRO l. 654–655).
- P does **not** mean that:
  - every numerical field is currently computable;
  - every admitted proposal is reviewed or balloted;
  - every proposal is selected for revision;
  - every model-family comparison is available;
  - a deterministic fallback produces every assessment artefact.
- **P (S12):** participation depends on the S12 protocol: whether the candidate is assigned for review (DEL-1), on the balloted set (B-2) or selected for revision (D-a).
- **Card:** the reviewer packet's card fields follow CRO §17.2, with each U and its destination there.
- **U:** unavailable, with the reason and destination named in the cell or in §14.
- **I:** inapplicable.
- **X:** excluded, with the reason.
- **ESC-3 as A–D:** E-1 and E-2 valid; E-3 and E-4 unavailable until the S8 family taxonomy (U → S8); LLM-specific fields and E-3, E-4 inapplicable for a side with no LLM author.

A field marked U is not thereby adequately specified. Each U here has an established reason and destination.

| Candidate kind | Identity and lifecycle (§2) | Reviewer packet (§3) | Assessed in review (§5) | Ranked on ballots (§6) | Revision (§7) | Disagreement (§8) | ESC-3 (§5.5) |
|---|---|---|---|---|---|---|---|
| Deliberable PC proposals, families A–D (A1 … A5, B1 … B7, C1 … C5, D1 … D4), round 0 | P | P; card | P (S12) | P (S12) | P (S12) | P | As A–D |
| PC-E2 Adversarial Diversifier | P once admissible; **X at present**: not admissible until k is set (CRO l. 499; S414-OD-6) | P when admissible, including family E; card (production output needs k) | P (S12) when admissible. Intra-category review unavailable while it is the only deliberable category-E proposal (A-8; C-1) | P (S12) when admissible | P (S12) when admissible | P when admissible | As A–D, when admissible |
| Declared compositions (S49-D5) | P; candidate kind "composition" (P-5) | P; card; distance to base (CRO l. 407) | P (S12) | P (S12) | P (S12) | P | As A–D |
| Exact duplicates | P; group membership under exact identity (P-9) | P; card | P (S12); no automatic exclusion (§6.5) | P (S12); no automatic exclusion | P (S12) | P | As A–D |
| Revised proposals | P; supersession and category (P-2, P-3) | P; card from the CRO re-run (D-j) | Re-review: S12 | Re-ballot: S12 (B-2) | P (chain); a further round: S12 | P; objections attached by version | As A–D |
| Failed methods | P as a failure record and a non-decision (P-8; §2.3) | I: no proposal | X from assignment (A-3), with reason | X, with reason | I | P: the failure is visible | I |
| PROVISIONAL methods | X: not deliberable (ADR-0025 l. 43), with the eligibility-result reason | X | X | X | X | I | I |
| Research candidates (PC-E1 outputs; research-lane constructions) | X from production deliberation (ADR-0024 l. 14–15; CRO l. 83); P in research-lane records (§5.6) | X | X (production); P (research review) | X | X | P in the research lane | P in the research lane |
| Security-level (P-SEC) candidates | P | P; card, most fields U until RO-2 (→ S10) | P (S12) | P (S12) | P (S12) | P | As A–D |
| Option D objects (final ensemble; current holdings) | I: not proposals; CIO stage (S4.18) | I | I | I | I | I | I |
| Any candidate in a deterministic-only run (R2) | P | P; card | At fallback or not run (N-a). A fallback need not produce a review; the fallback rule is S12's | At fallback or not run (N-a), likewise | At fallback per N-a | P (records of what ran) | E-1 and E-2: identity and computational provenance valid. LLM-specific fields, E-3 and E-4: inapplicable where a side has no LLM author |

**Fallback.** The fallback rule for each deliberation decision point is S12's (05 R2 requires one per agent decision point). Its state is recorded per run (N-a).

---

## 13. No-container audit (criterion 21)

Each active decision type maps to mandate, role, method or evidence, authority, target, constraints, timing, data, rationale, cost and outcome (ADR-0026 l. 182; PLAN l. 582). In the table:
- "Mandate" values are S4.18 / S4.20, with S4.2b.
- "Cost" and "Outcome" are mapped field by field in the second table below.

| Decision type | Role or service; mandate | Method or evidence | Authority | Target acted on | Constraints | Timing | Data | Rationale | Record |
|---|---|---|---|---|---|---|---|---|---|
| Reviewer assignment | M.DELIBERATION (deterministic); protocol owner S12 | DEL-1 rule; seed | Protocol version (H-5) | The pairs | Deliberable set; A-5 … A-8 | After CRO reports | Run manifest | Rule ID (no discretion) | Run manifest; the pair list (A-4); per pair, A.REVIEW or a non-decision Decision Record (§5.1) |
| Peer review | Peer reviewer | Packet (§3); citations (§4) | Peer-reviewer mandate (Draft values) | One proposal version | R1, R4, R6, R8; ESC-3 | Before release (V-8) | Packet ID | Review text; typed objections | A.REVIEW + Decision Record |
| CRO commentary | CRO | Card and report | CRO mandate; no vote, no weights | One proposal version | R3, R8; ESC-3 | Before review | Card ID | Commentary | A.CRO_REPORT text + Decision Record |
| Ballot | Peer reviewer | Reviews; cards | Peer-reviewer mandate | The balloted set (B-2) | Ballot rule; validation | After release | Packet ID | Justifications | A.BALLOT + Decision Record |
| Tally, blend, shortlist | M.DELIBERATION (deterministic) | DEL-3 … DEL-5 rules; A.REGIME; scoring composite (S12) | Protocol version | Rankings and shortlist | Not a weighting rule (T-4) | After ballots | Inputs by ID | Rule IDs | A.TALLY |
| Revision selection | M.DELIBERATION, or the S12 rule | DEL-6 selection rule | Protocol version | Which proposals may revise | ADR-0024 §2 | After shortlist | Shortlist ID | Rule ID | A.TALLY / D-a |
| Revision or no revision | PC role | Reviews; CRO report; ADR-0024 §2 | PC-agent mandate; parameter authority | The proposal (new version) | Categories 1–6; I-8; no weight edits | After selection | Before and after inputs | Reason; trigger | A.PROPOSAL + Decision Record |
| Dissent surfacing | M.DELIBERATION (trigger S12) | §8 records | Protocol version | The dissent report | No consensus-only presentation (M8) | Before CIO input | Disagreement IDs | Trigger rule ID | A.TALLY dissent reports |
| Research-oriented review | Peer reviewer, in the research lane | Research packet | Research lane (ADR-0024 §1) | A research candidate | No production allocation | Research lane | — | Review text | A.REVIEW (research lane) |

**Cost and outcome** (ADR-0026 l. 182). The fields that carry each mapping:

| Decision type | Record class (§2.3) | Cost (resource use, H-12) | Outcome |
|---|---|---|---|
| Reviewer assignment | Deterministic artefact | H-12, attributed to the run (H-2) | The pair list (A-4); per pair, the A.REVIEW or the non-decision (V-9) |
| Peer review | Governed decision or non-decision | H-12, attributed to the reviewer's role and instance (H-6); cost responsibility in the mandate (ADR-0026 l. 58) | The Decision Record's state (V-9); the objection states (§8.2); later REC.EVALUATION of review quality (TAX l. 147; content Ctg) |
| CRO commentary | Governed decision or non-decision | H-12, attributed to the CRO's role and instance | The Decision Record's state; later REC.EVALUATION of CRO flags (ADR-0027 l. 32–37; Ctg) |
| Ballot | Governed decision or non-decision | H-12, attributed to the voter's role and instance | Validation (B-5); the Decision Record's state (B-8); later REC.EVALUATION of vote quality |
| Tally, blend, shortlist | Deterministic artefacts | H-12, attributed to the run | Totals (T-3); composite ranking (L-f); shortlist with substitutions and feasibility status (S-c) |
| Revision selection | Deterministic artefact under the selection rule | H-12, attributed to the run | The selection and its input (D-a) |
| Revision or no revision | Governed decision or non-decision | H-12, attributed to the PC role and instance | Outcome (D-b); weight provenance (D-h); the CRO re-run (D-j) |
| Dissent surfacing | Deterministic artefact (trigger S12) | H-12, attributed to the run | The dissent report in A.TALLY |
| Research-oriented review | Governed decision or non-decision in the research lane | H-12, attributed to the reviewer | The review record's state in the research lane |

- H-12 carries observed resource consumption, not its monetary cost and not investment implementation costs (§2.1). A deterministic artefact's consumption is recorded, not assumed to be zero.
- No cost estimate, pricing convention, resource budget or evaluation metric is set. H-12 stays unavailable, never zero, until S8 specifies measurement, attribution, storage and monetary conversion; evaluation content is S7's and S17's.

**Result:**
- Every deliberation decision type maps to existing roles, objects and records, including cost and outcome.
- Where a value is unset (mandate values, rules, the cost basis), the cell names the owning stage.
- **No container category** remains.
- **No new type** is proposed. The REC.DECISION subtype codes for deliberation records are S4.20's (§1.2).

---

## 14. Deferred decisions and dependencies

| Item | Destination | Record |
|---|---|---|
| Mechanics and values of DEL-1 … DEL-6: points, bottom flag, tie-breaking, ballot validation, normalisation, blend weight and regime table, shortlist size and diversity threshold, revision-selection rule, re-ballot after revision, re-review, reviewer count and assignment algorithm (including category E and permitted exceptions), fallback rules per decision point | S12 | ADR-0023 l. 73–79; ADAPT l. 84; ISSUES l. 19, l. 27, l. 54; S417-D1 |
| Sealed first-view ballot | S12 (option) | ANG review R-2; §9.5 |
| Scoring composite | S12 | CRO l. 76; ISSUES l. 42 |
| Consequences of duplicate groups for review, voting and ensembles | S12 | S416-D2; SIGPC l. 213 |
| Economic duplicate grouping | S414-OD-7 | CRO l. 621 |
| Dissent triggers and consumer | S12; presentation S14 | ISSUES l. 50; ADAPT l. 85 |
| ANG-12 source verification | S12 (C-2); unverified; Schoenegger et al. (2024) stays `VERIFIED-SECONDARY` (INPUTS l. 207); Du et al. (2023) MISSING — LOCATED (SRCINV l. 120); no acquisition | ISSUES l. 30 |
| Field types, names, codes and vocabularies: objection types, declared-use categories, candidate kinds, record states, REC.DECISION subtypes for deliberation, citation fields, ID binding | S4.20 (with S8, 04 §1) | ADR-0026 l. 65 |
| Storage of review records, evidence packets and release records; run structure; barrier mechanism; content-hash normalisation | S8 (SYNC-4) | PLAN l. 493 |
| Model-family taxonomy; ESC-3 feasibility rule; family assignment and provider routing; model assignment per role | S8, S12 | OQ l. 65; S8B l. 129, l. 139 |
| Mode stamp (DR-5), model provenance (DR-9), R8 lint (DR-4), as-of gate (DR-1), learning capture (DR-2) | S8 (G8a decides adoption) | S8B l. 120–132 |
| Retrieved-item terms, storage, licensing, credentials, untrusted-text handling (N-3, N-6, N-7) | S6, S8 | NEWS l. 119–123 |
| Evidential weight of news-reading replays (N-2); correlated reading (N-8) | S7, S17; RQ-56 | NEWS l. 118, l. 124 |
| Mandate values for the peer reviewer, CRO, CIO and PC roles (F4–F6, F14, F16) | S4.18 / S4.20, with S4.2b | ACC l. 19–31; CRO l. 634 |
| CIO input set, the CIO Decision Record, Decision Records as CIO context (R-4(f)) | S4.18, S12 | PLAN l. 473; HANDOFF l. 420 |
| R-1 rungs and layer order | S7 (pre-registration) | OQ l. 26 |
| R-2 monitors: measurement from S12, monitoring at S16 | S12, S16 | OQ l. 65 |
| Error-correlation measurement (M6); heterogeneity as a tested option (M5) | S7, S8 | INPUTS l. 219–220 |
| Evaluation of review and vote quality and of CIO choices; learning thresholds | S7, S17 | ADR-0027 l. 55 (Ctg) |
| S7 protocol for backtest statistics and their uncertainty | S7 | CRO l. 628 |
| Reading of ADR-0027 D4 point 1 | ADR-0027's G4 formal acceptance review | CRO l. 640 |
| Typing and marking of Decision Records made within counterfactual runs (representation, not existence) | S4.20; storage S8 | §2.3; ADR-0026 l. 65 |
| Measurement, attribution, storage and monetary conversion of the resource use carried by H-12 | S8 | ADR-0026 l. 182 |
| Timing of DELIB- method IDs | Open operational specification question (with S12 and S4.20) | §11.1 |

**Unchanged and outstanding:**
- S4.2b: DRAFT, review outstanding;
- S4.15b: DRAFT, review outstanding;
- ADR-0027: PROPOSED;
- S414-OD-7: unresolved;
- Q-1 … Q-4: separate and open (CRO l. 644);
- RQ-59: deferred (CRO l. 643).

**S4.2b dependency.** This document relies on the accepted ADR-0026 interface (§3, §8, §9) and on S4_ACCOUNTABILITY only as DRAFT context. Drafting found no dependency that the accepted requirements cannot satisfy: mandate *values* are deferred, and every field that needs them names that destination. S4.2b and S4.15b do not block S4.17.

---

## 15. Exit check, verification and hand-offs

### 15.1 Exit criterion: "Metadata schema complete" (operational reading approved 2026-12-07)

| Condition | Where established |
|---|---|
| Every required field has its meaning, producer, consumer, source, authority, applicability and status cases, and its downstream owner where values are unresolved | §2–§7, §9.4, §4.2–§4.3 (field tables) |
| All hand-forwards addressed to S4.17 have a disposition | Annex A (18 identified in the assessment; 3 more found while drafting) |
| Every candidate kind is populated or excluded with its reason | §12 |
| No-container and object-reuse compliance | §1.2, §13 |
| Learning-record capture from the first applicable run | §10 |
| Accepted requirements, owner decisions, contingent provisions and research leads kept apart | §0.3; the class on every field |
| A field marked unavailable carries an established reason and destination | §2–§7 status columns; §12; §14 |

The document stays DRAFT, registered for S12 at G4, not approved.

### 15.2 Documentary verification (no code is required by S4.17)

| Check | Content | Result |
|---|---|---|
| V-1 Citations | Every `ABBR l. n` citation resolves at `7b916b0` to a line containing the expected text | Checked at drafting with a working script kept outside the repository: 474 citations resolved at `7b916b0`, each against a recorded expected text; 0 failures. Negative controls (a wrong expected text, an uncovered citation, a line beyond the end of a file, an unresolvable abbreviation) were each detected. A mechanical check establishes the location and expected content of the cited text, not every interpretation |
| V-2 Coverage | Work-column items; hand-forwards; ANG-01, 08, 09, 12, 20, 24, 32, 36, 37; G4 criteria 10, 15, 18, 20, 21, 24 | Annex A (21 hand-forwards); Annex C |
| V-3 Population | §12 | All kinds populated or excluded with reasons |
| V-4 Object reuse and no container | §1.2, §13 | No new type; no container |
| V-5 Boundaries | No mechanism or value adopted from ADR-0023 l. 73–79; no agent-computed number; no consequence path from S416-D6 outputs; D8(f) separate from grouping; no provider chosen; no new role; no self-assessment prohibition derived; no reliability scoring | A text scan at drafting found no adoption; the ANG values appear only as registered (§11.1) |
| V-6 Repository invariants | At any later package rehearsal: the S4.13 checker's output byte-identical; the complete existing marker inventory unchanged, including the three placeholders; ADR-0027 unchanged and PROPOSED; no earlier reference script modified | Checked in the package rehearsal on a fresh copy at `7b916b0` and again after application; S4.17 is DONE only if both pass |

### 15.3 Hand-offs

| To | Item |
|---|---|
| S4.18 | The CIO input set (versions, open disagreements, dissent reports, enablement profile); the CIO Decision Record fields; ESC-3 fields for the CIO against the proposers |
| S4.20 | Types, names and codes for §2–§9; REC.DECISION subtypes for deliberation records; the retrieved-item citation fields; declared-use and objection-type vocabularies |
| S8 (SYNC-4) | Storage of reviews, ballots, packets and release records; run structure; the barrier; the family taxonomy and ESC-3 feasibility (with S12); the as-of gate; content-hash normalisation |
| S12 | DEL-1 … DEL-6 mechanics and values; consequences of duplicate groups; dissent triggers; re-ballot and re-review; sealed first-view ballot; ANG-12; the scoring composite |
| S14 | Presentation of dissent and disagreements (M8) |
| S7, S16, S17 | R-1 pre-registration; R-2 measurement and monitoring; evaluation of review and vote quality |

---

## 16. Owner decisions (2026-12-07 and 2026-12-08)

Each row states the decision's substance, and the sections cited carry the full specification; together they are sufficient to read the decisions. The drafting records kept outside the repository are provenance only. The owner's corrections of 2026-12-08 are numbered (1)–(5) here, to keep them apart from routing confirmations C-1 and C-2; the drafting qualifications of the package approval are lettered (a)–(c).

| ID | Decision | Carried in |
|---|---|---|
| Scope approval | The owner approved the scope and decision assessment: D-1 (a), D-2 (a), C-1, C-2, the operational exit reading, the outline and the documentary verification approach. Five clarifications are incorporated without a further decision round: Decision Records and counterfactual outputs; backtest evaluation basis and authority; ESC-3 and self-assessment; duplicate groups and exclusion rules; exposure sets and R-2 | §2.3; §4.4; §5.4–§5.5; §6.5; §9.1, §9.5; §15.1 |
| **S417-D1** | **DEL-1 … DEL-6** denote ANG's protocol components: reviewer assignment, peer review, ballot and tally, vote–metric blend, shortlist diversity rule, revision. ANG's mechanics are registered, and EQ-DEL-1 … 3 are mapped to DEL-3 … DEL-5. Registration and metadata are established; mechanism adoption and values are not. The components are separately identified, versioned and replaceable subject to compatibility and dependency requirements, under the existing Method Contract and dependency architecture. Alternative protocols stay subject to RQ-16 and downstream admission and evaluation. Closed | §0.2; §11 |
| **S417-D2** | **Retrieved external items** are cited by source, locator, publication time, retrieval time, content hash and the result of the applicable as-of check. Consumer use is recorded in REC.EVIDENCE_USE. Temporal availability, source reliability and permitted use are kept apart. A missing publication time or historical identity is recorded as a limitation. No text-to-signal capability, LLM numerical inputs, new providers, acquisition, unrestricted web access, change of evidence rights or reliability scoring. Storage, licensing, archival, security and untrusted-content handling stay with S6 / S8. Closed | §4.2 |
| **C-1** | ANG-36: the forced pairing cannot occur under the current roster and eligibility conditions. The category relation, applicability and declared exception are recorded. Feasibility follows the actual deliberable set and is not hard-coded. The assignment algorithm, category E and exceptions are S12's. Research-oriented review stays separate | §5.1 |
| **C-2** | ANG-12: the source verification is routed to S12. It is unverified, and the alternative source is `VERIFIED-SECONDARY`; no acquisition | §14 |
| Substantive approval | **The owner's approval of the substantive draft, 2026-12-08** (S417-D1 and S417-D2 not reopened; no further decision agenda). Approved: DEL-1 … DEL-6 and their compatibility requirements; the four layers; the retrieved-item citation architecture with ESC-5's verification flag and durable route; the reviewer packet; consumer-use records; the evaluation-basis and backtest-authority treatment; research-lane separation; the four exposure layers; the enablement profile; the duplicate-grouping boundaries; the correlated-error research-lead treatment; the downstream assignments; documentary verification; the dispositions of the three hand-forwards found while drafting. No separate evidence-challenger role is introduced. Corrections: **(1)** whether an event is a governed decision or non-decision (ADR-0026) is kept apart from its actual or counterfactual standing, its record subtype (S4.20) and its storage (S8), and a counterfactual run does not by itself exempt a decision from ADR-0026 l. 179; **(2)** preference-application objections are answered within existing authority, and preference-change objections go to Policy Statement governance; **(3)** a deterministic producer keeps its identity and computational provenance under ESC-3, only LLM-specific fields and model-family comparisons being inapplicable, and neither an unavailable nor an inapplicable comparison establishes independence; **(4)** expressed disagreement is preserved without threshold and kept apart from implicit differences, identification and surfacing; **(5)** the population legend is qualified, the no-container audit shows its cost and outcome fields, and an assigned pair stays reconstructable without a completed review. Approved drafting readings: the authority-label alignment; the CRO-commentary representation, with its own authorship and consumer-use records; the REC.DECISION subtype vocabulary with S4.20; the DELIB- method-ID timing kept as an operational question | §2.1 (H-10, H-12); §2.3; §5.1–§5.5; §7 (D-i); §8.2; §9.4 (N-d); §11.1; §12; §13 |
| Package approval | **The owner's approval of the package for application, 2026-12-08:** exactly the nine files of the package (this document and eight annotated files), with this document's traceability annexes, and step completion on successful post-application verification. Corrections (1)–(5) approved as implemented; S417-D1, S417-D2 and the routing confirmations not reopened; no further review round. Drafting qualifications: **(a)** H-12 is retained and carries observed resource consumption, kept apart from monetary cost and from investment implementation costs; a deterministic computation is not assumed to consume nothing; unavailable resource information stays unavailable, never zero; measurement, attribution, storage and monetary conversion are S8's; no estimate, pricing convention or budget is set; **(b)** when a role's registered deterministic fallback operates, the output stays attributable to the role's function and decision point, with the accountable role, the computational producer, agent or fallback operation, method and computational provenance, the applicable Decision Record and actual LLM involvement recorded apart; a deterministic output is never represented as an LLM judgement, and accountability does not establish authorship; **(c)** the replay reading was checked against 04 l. 33 and narrowed to 04's replay mode: recorded agent outputs are reused, not regenerated or replaced, and neither deterministic reproduction nor separately identified counterfactual and evaluation runs are restricted by it. No new role, fallback mechanism, run classification, evaluation mechanism or governance category | §2.1 (H-12); §2.3; §9.4 (N-d); §13; §14 |
| Closure | **S4.17 DONE 2026-12-08:** the package (this document, the tracker updates and the dated notes) applied on the owner's authorisation and verified after application. No earlier decision reopened. DONE is step completion only: this document stays DRAFT, registered for S12 at G4, not approved; ADR-0027 stays PROPOSED; it adopts no deliberation mechanics, voting methodology or model routing, and establishes no production readiness, implementation or empirical validation; S4.2b, S4.15b and S414-OD-7 stay open | Status line |

---

## Annex A. Hand-forwards addressed to S4.17

Rows 1–18 were identified in the scope assessment. Rows 19–21 were found while drafting, by a search for "S4.17" across `notes/v2` at `7b916b0`.

| # | Source | Item | Disposition |
|---|---|---|---|
| 1 | PLAN l. 472 | The Work column | §3 (eight items); §4 (consumer use); §11 (protocol); §9 (M3, M4, M8) |
| 2 | PLAN l. 209; ADAPT l. 84 | B-12 metadata requirements | §5–§7, §11 |
| 3 | ADAPT l. 83; ISSUES l. 42 | B-36: the card as the R8 evidence object; ANG-24 | §3, §4; the composite → S12 |
| 4 | ADAPT l. 85; ISSUES l. 50 | B-37 dissent; ANG-32 | §8; triggers → S12; presentation → S14 |
| 5 | ADAPT l. 137 | ANG-01, 09, 20, 32, 36 | §6.1 (01), §6.3 (09), §7 (20; settled by ADR-0024 §2), §8 (32), §5.1 (36); mechanics → S12 |
| 6 | ISSUES l. 30; ADAPT l. 143 | ANG-12 verification | C-2 → S12; unverified |
| 7 | TAX l. 60 | M.DELIBERATION | §11 (S417-D1) |
| 8 | HANDOFF l. 420; OQ l. 26 | ANG review R-1 | §9.4; §2.3 (record classes) |
| 9 | HANDOFF l. 420; OQ l. 65 | ANG review R-2 | §9.1, §9.5 (record support only) |
| 10 | OQ l. 65; S8B l. 139 | ESC-3 | §5.5; the rule → S8, S12 |
| 11 | CRO l. 116, l. 738 | Consumer obligation; the card | §4.3 |
| 12 | CRO l. 639, l. 738 | NWS-4 (S416-D8 row 15) | §4.2 (S417-D2); the lead stays a lead; types → S4.20 |
| 13 | UPSTREAM l. 266 | A.REGIME as a blend input | §6.3 (L-d) |
| 14 | ACC l. 79 (P6) | Sleeve-review disagreements | §8.1 |
| 15 | UXL l. 498 | Dissent and disagreements, three kinds | §8.1; presentation → S14 |
| 16 | HANDOFF l. 1104; BASE l. 330 | Forced Researcher ↔ AdvDiv pairing (ANG-36) | §5.1 (C-1) |
| 17 | SIGPC l. 213 | Duplicate flag before review and voting | §2.2 (P-9), §6.5; consequences → S12 |
| 18 | ADR-0027 l. 142 | Cards and diagnostics with in-sample labels and uncertainty | §4.4, under S4.16's evaluation-basis reading; uncertainty Ctg |
| 19 | OQ l. 44 (RQ-34) | ESC-5 point 1 (agent-retrieved information as flagged, unverified evidence); and ANG review R-20: "an 'evidence challenger' role was not recorded and can be raised again at S4.17" | ESC-5 governs §4.2 with S417-D2. **The evidence-challenger role is not raised** (confirmed by the owner, 2026-12-08). Challenges are open to every agent within its mandate through REC.CHALLENGE (05 R8; ADR-0012 l. 48–53; §8.1). No governing provision requires a new role, and none is introduced (ADR-0026 l. 171, the decomposition test) |
| 20 | ADAPT l. 76 | B-46 / S47-D6: candidates compared at equal risk; one engine-level exposure rule | §2.2 (P-7): w and p with the exposure rule's ID; every comparison declares its basis (§3, R-h) |
| 21 | ISSUES l. 63 | ANG-45: agent-readable summaries state DGU's finding as DGU phrase it | §3: the packet carries the contract text by version and adds nothing |

---

## Annex B. Citation index

Generated from this document at `7b916b0` by the working citation check (V-1), a drafting aid kept outside the repository; it is not a test of record. Every `ABBR l. n` citation in this document resolves to a listed line of the file at that commit, and each cited line is matched against a recorded expected text. Paths are relative to `notes/v2/`.

| Abbr. | File at `7b916b0` | Lines cited |
|---|---|---|
| 04 | `04_REPRODUCIBILITY.md` | 7, 7–8, 7–20, 16, 17, 18, 19, 20, 33 |
| 05 | `05_DETERMINISTIC_VS_AGENT.md` | 9, 10, 11, 12, 13, 14, 15, 31, 51 |
| 06 | `06_MODEL_ELIGIBILITY_GOVERNANCE.md` | 17 |
| ACC | `research/s4/S4_ACCOUNTABILITY.md` | 19–31, 21, 55, 56, 77–79, 79 |
| ADAPT | `research/s4/S4_ANG_ADAPTATION.md` | 76, 83, 84, 85, 102, 137, 142, 143 |
| AGENTIC | `research/s4/S4_AGENTIC_PC.md` | 274, 278, 280, 281 |
| BASE | `research/s4/S4_ANG_BASELINE.md` | 86, 108, 109, 110, 111, 111–114, 112, 113, 123–127, 124, 124–125, 125, 330 |
| CRO | `research/s4/S4_CRO_CONTRACT.md` | 27–31, 33, 34, 41, 46, 57–63, 58, 58–59, 59, 61, 76, 82, 82–83, 82–84, 83, 84, 88–95, 90, 93, 94, 105–107, 106, 109, 113–116, 116, 118, 122, 155–168, 198, 199, 200, 396, 406, 407, 410, 410–411, 411, 420, 486–499, 499, 621, 628, 634, 639, 640, 643, 644, 654–655, 697, 738 |
| GHR | `research/s4/S4_GITHUB_IMPL_REVIEW.md` | 194, 195, 196, 198, 200, 232, 233, 234, 239, 240 |
| HANDOFF | `HANDOFF.md` | 420, 1104, 1207 |
| INPUTS | `research/s4/S4_INPUTS_2026-10-07.md` | 130, 207, 211–222, 216, 217, 218, 219–220, 222 |
| ISSUES | `research/s4/ANG_ISSUES_REGISTER.md` | 19, 26, 27, 30, 38, 42, 50, 54, 55, 63 |
| NEWS | `research/s4/S4_NEWS_LITERATURE_2026-11-15.md` | 99, 117, 118, 119, 119–123, 122, 124, 146, 156 |
| OQ | `research/OPEN_QUESTIONS.md` | 26, 44, 65 |
| PLAN | `research/s4/S4_PLAN.md` | 209, 439, 440, 441, 472, 473, 493, 564, 569, 582 |
| S8B | `research/s8/S8_DEVELOPER_ARCHITECTURE_BRIEF.md` | 120–132, 124, 125, 127, 128, 129, 132, 139 |
| SCORE | `research/s4/S4_SCORING_PEER_METHODS.md` | 320, 322 |
| SIGPC | `research/s4/S4_SIGNAL_PC_COMPATIBILITY.md` | 212, 213 |
| SRCINV | `research/s4/S4_0_SOURCE_INVENTORY.md` | 120 |
| TAX | `research/s4/S4_TAXONOMY.md` | 13, 58, 60, 87, 89, 90, 91, 91–92, 93, 94, 95, 99, 101, 115, 143, 144, 147, 150, 151, 152, 180, 181, 192, 208, 208–209, 210, 213, 227, 231 |
| UPSTREAM | `research/s4/S4_UPSTREAM_INVENTORY.md` | 266 |
| UXL | `research/s8/S8_LEAD_UX_MARKET_FIND_ANALYSIS_2026-10-25.md` | 498 |
| ADR-0012 | `decisions/ADR-0012-signal-and-scoring-architecture.md` | 48–53 |
| ADR-0023 | `decisions/ADR-0023-ang-architectural-baseline.md` | 30–33, 34–36, 54–57, 57, 61, 67, 68, 73–79, 74, 77, 78 |
| ADR-0024 | `decisions/ADR-0024-s4-method-governance.md` | 10–16, 14, 14–15, 14–16, 17–23, 17–28, 18, 19–23, 20, 21, 23, 26, 26–28, 28, 29–34, 32, 39–41, 40, 41 |
| ADR-0025 | `decisions/ADR-0025-methodological-admission-vs-empirical-evaluation.md` | 38, 38–41, 39, 41, 42, 43, 44–45 |
| ADR-0026 | `decisions/ADR-0026-agent-mandates-and-implementation-authority.md` | 58, 59, 61, 64, 65, 163–165, 166, 167, 168, 169, 171, 179, 180, 182, 187–188, 205 |
| ADR-0027 | `decisions/ADR-0027-ang-adaptation-learning-risk-units.md` | 32–37, 39, 47, 48, 49, 50, 55, 98, 100–103, 101, 142 |

---

## Annex C. Traceability summary

The S4.17 Work column (PLAN l. 472) is traced in Annex A, row 1; the hand-forwards in Annex A.

### C.1 G4 criteria (S4_PLAN §K)

| Criterion | Sections |
|---|---|
| 10: deliberation metadata registered for S12, not approved | Status line; §15.1 |
| 15: proposal → CRO → peer assessment → revision → CIO separation; the peer vote is not a weighting rule | §0.4; §1.1; §6.2 (T-4) |
| 18: can every candidate populate the deliberation metadata? | §12 |
| 20: evidence semantics; the consumer log in the contract | §4.1–§4.3 |
| 21: no-container audit | §13; §1.2 |
| 24: learning readiness | §10 |

### C.2 ANG issues

| Issue | Sections |
|---|---|
| ANG-01 | §6.1; mechanics → S12 |
| ANG-08 | §6.1 (B-2); §7 (the CIO input set states versions) |
| ANG-09 | §6.3 |
| ANG-12 | §14 (C-2) |
| ANG-20 | §7 (settled by ADR-0024 §2) |
| ANG-24 | §3 notes (the composite is a separate S12 object) |
| ANG-32 | §8; triggers → S12 |
| ANG-36 | §5.1 (C-1) |
| ANG-37 | §10 (stays with S8 and S17) |
| ANG-45 | §3 notes |

### C.3 Owner decisions, clarifications and corrections

| Item | Sections |
|---|---|
| S417-D1 | §0.2; §11 |
| S417-D2 | §4.2; §4.3; §4.5 |
| C-1 (ANG-36); C-2 (ANG-12) | §5.1; §14 |
| Scope clarifications (2026-12-07): record classes; backtest evaluation basis; ESC-3 and self-assessment; duplicate groups; exposure layers | §2.3; §4.4; §5.4–§5.5; §6.5; §9.1, §9.5 |
| Corrections (1)–(5) (2026-12-08) | (1) §2.1 H-10, §2.3, §9.4 N-d; (2) §5.2, §7 D-i; (3) §5.5, §12; (4) §8.2; (5) §12, §13, §1.2, §5.1, §2.1 H-12 |
| Approved drafting readings (2026-12-08) | §0.3; §1.2 and §5.3 (CRO commentary); §1.2 (REC.DECISION subtypes → S4.20); §11.1 (DELIB- IDs) |
| Package approval: qualifications (a)–(c) (2026-12-08) | (a) §2.1 H-12, §13, §14; (b) §2.3, §9.4 N-d; (c) §2.3 |

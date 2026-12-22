# S4.18 CIO inventory (`S4_CIO_INVENTORY.md`, substantive draft 2026-12-16, corrected 2026-12-22)

**Document status:** DRAFT · **Step status: S4.18 DONE 2026-12-22** (the owner's approval of the substantive draft, 2026-12-22, with the corrections of its items 2–10 incorporated; the package prepared on the owner's authorisation of 2026-12-22, applied on the owner's authorisation of 2026-12-22 and verified after application; §14): the step's inventory scope is complete · **Governance status of this document:** DRAFT; at G4 **registered for S12, not approved** (PLAN l. 564, criterion 10); ENS-0 … ENS-7 and ANG's CIO score are registered for S12 (PLAN l. 254) · DONE does not establish adoption of any ensemble mechanism, CIO score, fallback rule, attribution methodology, implementation method or numerical value, production readiness, formal approval at G4, acceptance of ADR-0027 (which stays PROPOSED), implementation, empirical validation, or tests of record; the formal G4 clarification of ADR-0026 M-1 is outstanding (§12); S4.2b, S4.15b and S414-OD-7 stay open · Nothing here is admitted, implemented or authorised for production.

**Basis:**
- S4_PLAN §G, S4.18 row (PLAN l. 473), and the Option D note (PLAN l. 280);
- owner decisions S418-D1 and S418-D2 and the approval of the scope with O-1 … O-11 (2026-12-16; §14);
- the owner's approval of the substantive draft, with corrections, and the authorisation to prepare the application package (2026-12-22; §14);
- the owner's application authorisation (2026-12-22; §14);
- the S4.16 and S4.17 contracts (entry condition S4.16: DONE 2026-12-07);
- the hand-forwards in Annex A;
- sources at `5833c5e`.

**Feeds:** S12, S7, S8 (SYNC-4), S4.20, S4.23, S13, S14, S16, S17; the full S4.2b review; G4.

**Computation:** none (PLAN l. 473). Verification is documentary, with short derivations in Annex C.

**Conventions.**
- "Role", "instance", "artefact", "record", "method", "configuration", "parameter" and "variant" are used in the sense of S4_TAXONOMY.
- Claim labels follow 02 §A and ADR-0028. `INFERENCE` marks a reading of cited provisions, not a decision.
- Field identifiers H-, P-, V-, B-, T-, L-, U-, E- and N- are S4.17's (DEL). New here: CI- (CIO input), CP- (common provision), EC- (ensemble candidate), CD- (CIO decision record), AF- (approved-decision field), LS- (learning signal), IV- (invariant). They are section labels, not type or field names (S4.20).
- Line numbers are at `5833c5e`, relative to `notes/v2/`. Abbreviations:
  - ACC `research/s4/S4_ACCOUNTABILITY.md`; ADAPT `research/s4/S4_ANG_ADAPTATION.md`; AGENTIC `research/s4/S4_AGENTIC_PC.md`; BASE `research/s4/S4_ANG_BASELINE.md`;
  - CRO `research/s4/S4_CRO_CONTRACT.md`; DEL `research/s4/S4_DELIBERATION_REQUIREMENTS.md`; GHR `research/s4/S4_GITHUB_IMPL_REVIEW.md`; HEUR `research/s4/S4_HEURISTICS.md`; INPUTS `research/s4/S4_INPUTS_2026-10-07.md`; ISSUES `research/s4/ANG_ISSUES_REGISTER.md`;
  - LOOK `research/s4/S4_LIT_LOOKAHEAD_2026-10-07.md`; MVOF `research/s4/S4_MVO_FAMILY.md`; PLAN `research/s4/S4_PLAN.md`; REG `research/s4/S4_EQUATION_REGISTER.md`; SIGPC `research/s4/S4_SIGNAL_PC_COMPATIBILITY.md`; SRCINV `research/s4/S4_0_SOURCE_INVENTORY.md`; TAX `research/s4/S4_TAXONOMY.md`; UPSTREAM `research/s4/S4_UPSTREAM_INVENTORY.md`;
  - OQ `research/OPEN_QUESTIONS.md`; HANDOFF `HANDOFF.md`; S8B `research/s8/S8_DEVELOPER_ARCHITECTURE_BRIEF.md`; 04, 05, 07: the governance documents; ADR-nnnn: the decision records.

---

## 0. Status, scope and authority

### 0.1 What the document is

- It inventories ANG's seven ensembles and the single-method choice (ENS-0 … ENS-7): construction, inputs, dependencies, unresolved parameters, limitations and evaluation needs.
- It registers ANG's six-dimension CIO score as a separate component.
- It separates PC method evaluation, peer ranking and CIO combination.
- It states, per construction variant, whether ADR-0026 M-1's decomposition holds, and the attribution treatment the accepted ADR settles or, where it does not, the treatment inferred under the narrow reading (§5.4).
- It provides the CIO mandate stub, the CIO's input set, the CIO Decision Record fields and the approved-decision fields with their authority.

**It is not:**
- the CIO's decision method, the choice of any ensemble, or the value of any parameter (S12);
- the deterministic fallback rule for the CIO (S12, with S7);
- an evaluation protocol (S7), a rebalancing or implementation method (S13), or field types (S4.20);
- an amendment of ADR-0026 or ADR-0027, or the S4.2b review.

### 0.2 Statuses kept apart

| Status | Where it happens for an ensemble |
|---|---|
| Inventory completion | This document: S4.18 DONE on application and verification (status line) |
| Registration | REGISTERED FOR S12 (PLAN l. 254) |
| Specification | Here: the construction variants and their conditions. Types: S4.20. Implementation verification: S4.23 |
| Approval | The owner approves the inventory, not the mechanisms ("Registered, not approved") |
| Methodological adoption | S12 (PLAN l. 210; ADR-0023 l. 98) |
| Admission | ADR-0025's criteria, at G4 or a later gate (ADR-0025 l. 27–37) |
| Empirical evaluation | S7: `UNEVALUATED → EVALUATED (protocol vN)` (ADR-0025 l. 38) |
| Production enablement | An accepted ADR (ADR-0025 l. 45). "Production validated" only after S15 (ADR-0025 l. 44) |

**Already adopted, and not reopened here:** the architecture "CIO choice among single methods and ensembles with written rationale and invalidation conditions" (ADR-0023 l. 69). Open: which mechanisms are adopted, their values and the decision method.

### 0.3 Authority classes

The classes are those of S416-D1, as S4.17 used them (DEL l. 75–79): **Acc** (an accepted ADR, a STABLE provision, an accepted step record, or an owner decision outside ADR-0027); **OD** (an owner-decided provision of ADR-0027); **Ctg** (rests only on a PROPOSED provision, marked `[contingent: ADR-0027 Dx.y]`); **Lead**; **Draft**.

### 0.4 Binding rules

| Rule | Source | Class |
|---|---|---|
| No LLM-produced number enters a calculation unless it is a bounded choice among candidates computed in code, logged with its rationale | 05 l. 9 (R1) | Acc |
| Every agent decision point has a deterministic fallback rule | 05 l. 10 (R2) | Acc |
| Hard constraints are deterministic predicates, checked in code after every agent step; agents cannot waive them | 05 l. 11 (R3) | Acc |
| The Policy Statement, compliance logic, approval matrix and eligibility results are read-only to agents | 05 l. 12 (R4) | Acc |
| Agents see only the deliberable method set | 05 l. 13 (R5) | Acc |
| No agent adjusts a market estimate to fit preferences | 05 l. 14 (R6) | Acc |
| Agents interpret, compare and challenge descriptors, and never compute, alter or re-normalise them | 05 l. 51 (R8); ADR-0026 l. 169 | Acc |
| PC method evaluation, peer ranking and CIO combination are three separate things; the peer vote is not a portfolio-weighting algorithm | ADR-0023 l. 55–57 | Acc |
| An LLM never edits portfolio weights | ADR-0024 l. 26 | Acc |
| No production CIO allocation to a research candidate before admission | ADR-0024 l. 15 | Acc |
| ANG's Exhibit 7 rankings and Exhibit 8 weights are never priors, scores or defaults | ADR-0023 l. 85 | Acc |
| The approved portfolio decision, with its implementation parameters, needs the investor's approval | ADR-0026 l. 187–188 | Acc |
| Every decision and non-decision produces a Decision Record | ADR-0026 l. 179 | Acc |
| Every consumer of a problem in a run uses the same μₑ and Σ, by ID | ADR-0027 l. 85 (D3.9) | OD |
| Informational sensitivity outputs never determine selection | CRO l. 58 (S416-D6) | Acc |

---

## 1. Objects and information flow

### 1.1 Flow (SYNC-4)

```
PC proposals, with versions ─► CRO reports and cards (S4.16) ─► deliberation records (S4.17)
      │                                  │                            │            │
      │ input matrix W (§4.1)            │                            │            │ composite score
      ▼                                  │                            │            ▼ (ENS-6; ENS-5 (iii) where its declared composite input is required)
LEVEL 1, code:  M.ENSEMBLE, ENS-0 … ENS-7  ◄── declared inputs where the method uses them:
      │                                  │     μₑ, Σ, reference, backtest statistic, A.REGIME
      ├─► A.ENSEMBLE_CANDIDATE, each with the same diagnostics (§6)
      ├─► R3 predicates on every candidate
      ▼                                  ▼                            ▼
CIO INPUT SET (§3): proposals, CRO evidence, deliberation records, A.REGIME, ensemble candidates
      ▼
LEVEL 2, judgement:  the CIO's choice among the candidates
      ▼
CIO Decision Record (§7.1): a recommendation or a non-decision
      │              + Option D packet on the recommended portfolio and on current holdings
      ▼
investor approval ─► approved portfolio decision (§7.3)
      ▼
rebalancing determination (deterministic) ─► Trader ─► execution
```

The trace chain is ADR-0026's: `… → approved target (incl. implementation parameters) → CIO decision → proposals → methods/evidence (with consumer use) → data/fact snapshot → Effective PS → Declared PS` (ADR-0026 l. 180).

### 1.2 Three separate things (ADR-0023 l. 55; PLAN l. 473)

| | PC method evaluation | Peer ranking | CIO combination |
|---|---|---|---|
| **Question** | How has the method performed under a pre-registered protocol? | How do the reviewers rank this run's proposals? | Which portfolio is recommended? |
| **Object** | A method (over time) | Proposal versions (one run) | A portfolio (one run) |
| **Producer** | M.EVALUATION under S7 | Reviewers' ballots; M.DELIBERATION (DEL-3 … DEL-5) | M.ENSEMBLE in code; the CIO's choice |
| **Record** | REC.EVALUATION (TAX l. 147) | A.BALLOT, A.TALLY (TAX l. 94–95) | A.ENSEMBLE_CANDIDATE (TAX l. 96); REC.DECISION (TAX l. 143) |
| **May inform the CIO** | Yes: evaluation informs weighting and selection evidence (ADR-0025 l. 39) | Yes, as deliberative evidence (DEL l. 517, T-4) | — |
| **Is not** | Admission evidence (ADR-0025 l. 41), or a run-time ranking of proposals | A weighting algorithm (ADR-0023 l. 57), or evidence of performance | An evaluation of the methods it combines |

A runtime backtest statistic on a card is neither of the first two. It is a diagnostic with a declared evaluation basis (CRO l. 198).

### 1.3 Two levels of decision

- **Level 1 (deterministic).** Each ensemble method computes a candidate portfolio from declared inputs. No judgement enters.
- **Level 2 (bounded judgement).** The CIO chooses which candidate to recommend, or recommends no change. ANG's CIO score is an aid to this level (§4.4).

ENS-0 touches both. Choosing the *single-method mechanism* is one choice, and *which proposal populates it* is another. The record keeps them apart (CD-2).

### 1.4 What is being combined

| Object combined | Which component | Note |
|---|---|---|
| Portfolio weights | ENS-1, 2, 3, 5, 6, 7; ENS-4, by optimising over the proposals | |
| Candidate portfolios, by selection | ENS-0; the level-2 choice | |
| Method scores | ANG's CIO score (§4.4). The vote–metric blend DEL-4 is S4.17's | ENS-6 *consumes* a composite score and *outputs* a portfolio |
| Expected-return beliefs | None of the eight | CMA combination is upstream (S4.15; S9b). M-2 (ADR-0026 l. 203) is an analogy for heterogeneous methods, not a proof |
| Agent judgements | None of the eight | Votes are aggregated at DEL-3. Repeated CIO runs are a research lead (Annex A, row 20) |

### 1.5 Object map: no new type

| Record | S4.3 type | Class |
|---|---|---|
| Ensemble method ENS-0 … ENS-7 | M.ENSEMBLE (TAX l. 61). An ensemble is "a method of its own type", not a configuration of its parts (TAX l. 199) | Acc |
| Ensemble candidate with diagnostics | A.ENSEMBLE_CANDIDATE (TAX l. 96) | Acc |
| ANG's CIO dimensions, where computable | M.DIAGNOSTIC (TAX l. 59, "computable CIO dimensions") | Acc (type) |
| CIO recommendation or non-decision; approved decision | REC.DECISION (TAX l. 143) | Acc; subtype codes S4.20 |
| Evidence the CIO used; its challenges | REC.EVIDENCE_USE, REC.CHALLENGE (TAX l. 151–152) | Acc |
| Evaluation of CIO choices | REC.EVALUATION, "CIO choice quality" (TAX l. 147) | Acc (type); content Ctg |
| Investment-case memo | A.MEMO (TAX l. 97) | Acc; content S14 |

---

## 2. The CIO mandate stub

### 2.1 Fields (ADR-0026 l. 58; G4 criterion 19, PLAN l. 580)

Every ADR-0026 §3 field is present. Values that belong to another stage are named as deferred. F-numbers are S4.2b's schema (Draft).

| ADR-0026 field (F) | Content for the CIO | Source · class | Value status |
|---|---|---|---|
| Identity, version, position (F1, F2) | Role CIO: last agent role before the investor, after deliberation | BASE l. 128; ADR-0023 l. 26 · Acc | Mandate ID and version: S4.20 |
| Purpose (F3) | Recommend one portfolio for the investor's whole portfolio, chosen among code-computed candidates, with its rationale, invalidation conditions and proposed implementation mandate; hold the total-portfolio responsibility (§2.4) | ADR-0023 l. 69; ADR-0026 l. 85–94; Option D (HANDOFF l. 396) · Acc | Set here as the stub text |
| Owned decisions (F4) | (a) the choice among ensemble candidates, ENS-0 included; (b) the recommendation, or declining to recommend a change; (c) the proposed rebalancing rule and implementation mandate, within each value's authority (§7.2) | PLAN l. 210, l. 212; ADR-0026 l. 85 · Acc | Types S4.20 |
| Prohibited decisions (F5) | Changing weights outside a registered ensemble; waiving a hard constraint; final approval; changing the Policy Statement, a CMA, a regime classification, an estimator, a risk limit or a vote; treating the contrast report or an informational output as a constraint or selection rule | 05 l. 9–14; ADR-0024 l. 26; ADR-0026 l. 188; CRO l. 58, l. 488 · Acc | — |
| Evidence rights and admitted interpretations (F6) | The input set of §3 with its admitted uses; personal data only as ADR-0014 allows | ADR-0026 l. 163–166 · Acc | Values: S4.20, with S4.2b |
| Permitted methods (F7) | Registered ENS methods that are admitted and enabled at the time of use | ADR-0024 l. 10–15; ADR-0025 l. 45 · Acc | None today: registered only. S12 |
| Hard constraints; risk limits (F8, F9) | By reference: Effective PS category-2 constraints (07 l. 42); limits in the Policy Statement and in the approved decision | 05 l. 11 · Acc | — |
| Trade-off resolution (F10) | The CIO weighs several criteria, so the resolution rule or the resolving authority is declared in advance (ADR-0026 l. 74). Existing parts: hard constraints bind; the Policy Statement must declare an order of priority (07 l. 55); the investor approves | Acc | The rule among the remaining criteria: S12 |
| Control type (F11) | Comparison with the simple control. Designated by a party other than the CIO (ADR-0026 l. 68) | Acc (designation); ACC l. 57, Draft (type) | Content S7 (RQ-25) |
| Authority grants (F12) | Dimensions 1 (analyse), 2 (propose or recommend) and 4 (select among candidates, "if eventually permitted") are the ones the role would need; none of 5–8 (ADR-0017 l. 16–23). No grant means no authority (ADR-0017 l. 26) | `INFERENCE` | S4.20, S8 |
| Runtime realisation (F13) | Any realisation that keeps the role separable (ADR-0023 l. 30–33). Default candidate: hybrid, code for level 1 and an agent for level 2 (ACC l. 57). A deterministic fallback is required (§9) | Acc; default Draft | S8; fallback S12 |
| Reporting (F14) | The CIO Decision Record (§7.1); content for the investment-case report | ADR-0023 l. 70 · Acc | Schema S4.20, S14 |
| Escalation (F15) | Investment-case information to the CRO, an ANG re-run or the investor; it never reverses an approved target unilaterally | ADR-0026 l. 151–157 · Acc | Triggers: S12, S13 |
| Provenance (F16) | Trace keys emitted and consumed; evidence-use log | ADR-0026 l. 166, l. 180 · Acc | S4.20, S8 |
| Cost responsibility (F17) | Its own observed resource use (H-12, DEL l. 186). Implementation costs of the recommendation are layer-8 costs, kept apart | ADR-0026 l. 58 · Acc | S8; S13 |
| Evaluation (F18) | Structure only: §10 | Acc | S7 |
| Change control (F19) | Any change to owned or prohibited decisions, information rights, limits, escalation rules or control type is material and needs human approval | ADR-0026 l. 77 · Acc | — |
| *Candidate* verifiability (F20) | Entry point: the level-2 choice is a closed choice among listed candidates | ACC l. 35; RQ-55 (OQ l. 64) · Lead | Stays a candidate: S4.2b, S4.20 |
| *Candidate* learning signals (F21) | §10.4 | ACC l. 36; PLAN l. 585 · candidate field; inventory requirement Acc | Stays a candidate field: S4.20 |

### 2.2 What the CIO may do

| Action | Permitted | Source · class |
|---|---|---|
| **Observe** | The input set (§3), exclusion reports included. Excluded methods cannot be reinstated | 05 l. 13 · Acc |
| **Interpret** | Deterministic descriptors, within their admitted interpretations for this role | 05 l. 51; ADR-0026 l. 163–165 · Acc |
| **Compare** | Candidates and ensemble candidates, in writing; registered deterministic analyses by declared specification, logged and counted | ADR-0027 l. 100–102 (ESC-5) · OD |
| **Challenge** | Proposals, reviews and CRO commentary; a descriptor's applicability through REC.CHALLENGE. The descriptor is unchanged | DEL l. 592–595; 05 l. 51 · Acc |
| **Select** | One candidate from the code-computed set | 05 l. 9; PLAN l. 210 · Acc |
| **Combine** | Only through a registered ensemble method run in code | ADR-0024 l. 26; TAX l. 61 · Acc |
| **Recommend** | The target, the rebalancing rule and the implementation mandate, within §7.2 | ADR-0026 l. 85–94 · Acc |
| **Escalate** | Investment-case information; declining to recommend a change is a recorded non-decision | ADR-0026 l. 151, l. 179 · Acc |
| **Submit for approval** | The investor approves | ADR-0026 l. 188 · Acc |

### 2.3 Judgement and numbers

Three things are kept apart:

1. **Qualitative judgement.** Interpreting, comparing, challenging, choosing among candidates, writing the rationale and the invalidation conditions. This is the CIO's legitimate work. It is exercised within the mandate, the evidence rights, admitted interpretations, the Policy Statement, applicable methodological authority, and the provenance and approval requirements. It is not unrestricted.
2. **Citing a computed number.** The CIO may report any deterministic value it is entitled to see, citing its descriptor (05 l. 51). That is not a numerical investment choice.
3. **Making a numerical investment choice.** Where the CIO selects an investment quantity, it does so only (a) among candidates computed in code (05 l. 9), or (b) within a parameter's declared authority class, where a contract makes that parameter agent-selectable within bounds (ADR-0024 l. 29–34). It never writes a free portfolio weight, risk limit or implementation parameter.

R1 limits what enters a calculation. It is not a prohibition on judgement.

### 2.4 Total-portfolio responsibility (Option D; owner decision 2026-10-24, Acc)

There is no Chief Total Portfolio Agent. The responsibility sits in the CIO's mandate (PLAN l. 280; HANDOFF l. 396, l. 1003–1004):
- The recommendation is for the investor's **whole portfolio**, judged against current holdings, not a set of separately attractive sleeves.
- The CIO reads the deterministic Option D packet: the CRO contract and the funding report applied to the final ensemble and to current holdings (CRO l. 595).
- It considers imbalance, consistency with the Policy Statement and cross-position interactions, using that packet. Those functions are otherwise covered by deterministic services (HANDOFF l. 1002).
- It gains **no** new authority over limits, execution or approval.
- Where a part of the packet is unavailable (for example joint risk of a mixed asset-class and security portfolio, F-11; CRO l. 599), the CIO states the gap. It does not fill it.

**Revisit** if several goal portfolios run at once, household scope enters, or process evidence shows total-portfolio errors that the packet misses (HANDOFF l. 1005).

### 2.5 Relation to the S4.2b draft

S4_ACCOUNTABILITY is DRAFT and its review is outstanding. The CIO-related provisions were checked against accepted authority on 2026-12-13, and the owner accepted the result on 2026-12-16.

| S4.2b provision | Result | Carried to the full S4.2b review |
|---|---|---|
| CIO purpose, prohibitions and control type (ACC l. 57); PC agent (ACC l. 52); Trader (ACC l. 60); matrix row 1 (ACC l. 94); escalation (ACC l. 111–114) | Already governed by accepted authority | — |
| "All upstream evidence (logged use)" (ACC l. 57) | Too coarse. Read within R5, the research-lane exclusion, admitted interpretations and data necessity | Rewording; F6 values |
| CIO total-portfolio responsibility; CIO as consumer of deliberation records; ESC-3 independence | Absent, because the draft predates them. Carried here (§2.4, §3, CD-12) | Stub update |
| CRO "sets interim-risk limits" (ACC l. 55); "the CRO sets limits … the Trader plans within them" (ACC l. 103) | **Conflicts with accepted ADR-0026 l. 85–94.** Decided by S418-D1: ADR-0026 governs | **Correction of the wording** |
| "No portfolio change" as a no-trade concept (ACC l. 122) | Consistent; encoding open | Encoding S8, S13 |
| F20, F21 (ACC l. 35–36) | Candidate fields | Decision there or at S4.20 |

The full review stays outstanding and precedes S4.20's finalisation.

---

## 3. The CIO input set

### 3.1 Inputs and admitted uses

The CIO reads an A.EVIDENCE_PACKET assembled in code (TAX l. 87). Its use is logged as REC.EVIDENCE_USE entries U-1 … U-5 (DEL l. 338–344). "Use" names DEL's declared-use categories (DEL l. 346–351).

| # | Input | Use | Binding on the choice? | Status now | Source · class |
|---|---|---|---|---|---|
| CI-1 | Problem ID, Effective PS version, `POL.benchmark`, run ID and kind | Binding reference | The PS binds | Valid | CRO l. 90–95 · OD (D3.1), Acc |
| CI-2 | Eligibility result and exclusion reports | Contextual; read-only | Yes: excluded methods are not choices | Valid | 05 l. 12–13 · Acc |
| CI-3 | PC proposals, **every version** (round 0 and revisions), with justification, status and group memberships (P-1 … P-10) | Deliberative | No | Valid; failed methods appear as failure records | DEL l. 579; ISSUES l. 26 (ANG-08) · Acc |
| CI-4 | A.CRO_REPORT and A.CARD per proposal version; CRO commentary | Deliberative. Hard-constraint results are binding references; the sensitivity line and the D8(f) content are informational only | Hard-constraint results only | Per field, with the CRO contract's statuses | CRO l. 75–78, l. 57–63 · Acc, OD |
| CI-5 | Reviews, ballots, tally, composite ranking, shortlist | Deliberative | **No.** Never a portfolio weight (T-4) | Rules S12 | DEL l. 135, l. 517 · Acc |
| CI-6 | Open objections, dissent reports, challenges | Deliberative | No | Expressed objections retrievable by ID. Dissent triggers: S12 | DEL l. 613, l. 894 · Acc |
| CI-7 | PC-E2 contrast report | Deliberative | **No:** "Shown, never imposed as a constraint" | Fixture runs only until k is set | CRO l. 488, l. 499 · Acc (ESC-2) |
| CI-8 | Ensemble candidates with diagnostics (§6) | Deliberative: the choice set | R3 results only | No ENS method is adopted | TAX l. 96; BASE l. 114 · Acc |
| CI-9 | Option D packet | Deliberative; total-portfolio evidence | No | Partly unavailable (S5, S6, S10) | CRO l. 593–605 · Acc |
| CI-10 | A.REGIME, by ID | Deliberative: a direct CIO input (TAX l. 83). Its use by a regime-dependent ensemble (ENS-5) is a separate, in-code consumption | No | Unavailable: no regime method is admitted (RQ-11, S9a) | TAX l. 83; BASE l. 114 · Acc |
| CI-11 | Enablement profile; fallback attribution; exposure layers; ESC-3 metadata of the records read | Contextual | No | Family labels unavailable until S8's taxonomy | DEL l. 231–244, l. 471–478, l. 894 · Acc |
| CI-12 | Duplicate information: distances, exact-identity flags, group memberships with the rule's version | Deliberative | No automatic consequence | Exact identity only until S414-OD-7 | CRO l. 404–412 · Acc (S416-D2) |
| CI-13 | Results of registered analyses the CIO requested, with the request count | Deliberative | No | Tool set S7, S8 | ADR-0027 l. 100–105 · OD (ESC-5) |
| CI-14 | Retrieved external items, flagged unverified | Contextual: narrative and bounded choices, never a computed input | No | Rights per the mandate (F6) | DEL l. 297, l. 316 · Acc (ESC-5, S417-D2) |
| CI-15 | Candidate rebalancing-rule versions and implementation-parameter values, where a generator exists | Deliberative | Only admitted candidates are choices | Unavailable: S13 (RQ-44, RQ-53) | ADR-0026 l. 87–94 · Acc |
| CI-16 | Methodological-admission and empirical-evaluation status per method; the "not production-validated" label | Contextual | Admission binds (R5) | `UNEVALUATED` until S7 | ADR-0025 l. 38–45 · Acc |

**What is deterministic evidence and what is binding.** The CRO report is a diagnostic. Within it, only hard-constraint results bind, and they bind through R3, not through the CIO.

**Three kinds of upstream input, kept apart:**
1. **Direct CIO evidence rights.** The items of this table, which the CIO may read and cite within their admitted uses. A.REGIME is one (CI-10).
2. **Inputs consumed by deterministic ensemble methods.** μₑ and Σ (ENS-2, ENS-4 variant (i)), A.REGIME (ENS-5) and the composite score (ENS-6, and ENS-5 reading (iii) where its declared composite input is required), consumed in code by ID (§4.3). The CIO sees their effect through the ensemble candidates (CI-8). That consumption is not an evidence right of the CIO.
3. **A.CMA and other upstream objects not specified as direct CIO inputs** (§3.4). They reach the CIO only through proposals, CRO evidence and ensemble candidates.

In none of the three does the CIO gain authority to change a regime classification or a CMA estimate (05 l. 14; 05 l. 51).

### 3.2 Candidate kinds

| Kind | In the CIO input set | In an ensemble's input matrix |
|---|---|---|
| Deliberable proposals A1 … D4, B6, B7 | Yes | Eligible; which are used is S12's |
| Declared compositions (S49-D5) | Yes, as their own candidates | Eligible. They sit close to their base method (SIGPC l. 213), so grouping matters |
| Revised and original versions | Both, versions stated | **At most one version per method can be intended without double-counting that method.** Which version enters is S12's (EC-2 records it) |
| PC-E2 | Not while inadmissible (CRO l. 499). Then a weight candidate, with the contrast report | As for the others |
| Exact duplicates | Yes, flagged | Consequences S12 (§5.6) |
| Failed methods | As failure records | No column; never imputed |
| PROVISIONAL methods; research candidates | No (ADR-0025 l. 43; ADR-0024 l. 15; DEL l. 486) | No |

### 3.3 The input set is not the input matrix

- The **input set** is what the CIO may read. The **input matrix** W (§4.1) is what an ensemble combines.
- ANG's Exhibit 8 weights all 21 candidates (ISSUES l. 26). The third-party code restricts the CIO to the top five (GHR l. 205). Whether W holds all candidates, a shortlist or another subset is S12's. Nothing here assumes either.

### 3.4 Not inputs

| Item | Status | Destination |
|---|---|---|
| Past Decision Records and the owner's recorded responses (R-4(f)) | **Candidate context only**, admissible after an anchoring test (OQ l. 32; Lead). They could never be preference authority: preferences change only through the Policy Statement (05 l. 12, l. 14) | Test: S7, S17 (RQ-22). Memory: S8. Use: S12 |
| Market-similarity diagnostics (Q-2) | **Open; not an input.** The CRO contract keeps them out of the Option D packet (CRO l. 605). This is not a rejection | RQ-34 (S8); thresholds S7 |
| Goal-projection outputs | No method exists. Not an objective or a selection criterion. Any such use would be a mandate and evaluation question | S4.20; S7 |
| Stress evidence | No stress design exists. If listed later, its design is S10's | S10 |
| Research-lane outputs | Excluded from production | ADR-0024 l. 14–15 |
| A.CMA as a direct input | Not a direct CIO input. The taxonomy names PC methods and the CRO as consumers, not the CIO (TAX l. 84). The CMA curve is report content (UPSTREAM l. 32). ENS-4 consumes μₑ as a method, by ID: an input of the second kind in §3.1, not an evidence right of the CIO | S12, S14 |

---

## 4. Ensemble registration

### 4.1 Notation

- W = [w₁ … w_K] is N × K. Its columns are the risky mixes of K valid proposals on one problem, each with 1′w_k = 1 (CRO l. 93).
- a ∈ ℝᴷ is the coefficient vector. A combination is w_E = Wa.
- Σ is the problem's authoritative risk model. μₑ is the authoritative vector of expected excess returns. SR(w) = μₑ′w/√(w′Σw).
- F is the feasible set of the problem. A is the set of coefficients a variant allows. H = {Wa : a ∈ A} is the set it can reach.

### 4.2 Common provisions

**CP-1. One problem.** An ensemble combines proposals of one declared problem (universe, horizon, risk object), on one universe instance and allocation unit. Combining across problems meets F-11 (CRO l. 599) and is not registered here.

**CP-2. Basis of the combination.** The recorded rule is: "PC methods propose risky mixes", one engine-level rule sets exposure, and "the CIO ensemble is rescaled to the target" (ADAPT l. 76; MVOF l. 351; owner decision S47-D6, binding by ADR at G4). The registered reading is therefore that an ensemble combines **risky mixes** and EQ-SPLIT-1 then sets the exposure (`INFERENCE`). It is a reading of the recorded rule, not a new rule.
- Combining **final portfolios** is a different construction. For final risky holdings p_k = e_k·w_k, normalising a combination Σ_k a_k p_k of the final holdings gives effective risky-mix coefficients ã_k = a_k e_k / Σ_j a_j e_j, proportional to a_k e_k, provided the normalisation is defined (Σ_j a_j e_j ≠ 0). They equal a exactly when every proposal with a non-zero coefficient has the same exposure (Annex C.10).
- On the registered reading, an exposure rule that *is* the method (PC-A5; MVOF l. 350) does not survive combination. The proposal enters through its risky mix, as it does for PC-E2's comparison (AGENTIC l. 283). This fits the record that portfolio-level timing belongs to S13c, so that the same timing is not applied twice (HEUR l. 245).
- **Open → S12, with S13:** confirmation of the basis, and whether the rescaling also applies when ENS-0 selects a method that carries its own exposure rule or an absolute risk limit.
- **Hand-forward → S4.20:** the typed contracts must represent the chosen combination basis and exposure conventions without silently resolving the outstanding S12/S13 question.
- Neither construction is adopted, and no new method is introduced.

**CP-3. Constraints.** Every candidate is checked against the Effective PS hard constraints on its **final** portfolio (CRO l. 176), in code. §6.3 gives the conditions under which combination preserves feasibility.

**CP-4. Authority.** ENS-0 … ENS-7 are registered identities (TAX l. 61, Acc). No mechanism, variant, parameter or score is adopted. The seven ensembles and the choice among them are S12's baseline (PLAN l. 210).

**CP-5. Source status.** ANG names the ensembles and gives no formulas: "Ensemble formulas (centroid membership; trimming fraction; meta-optimiser objective)" are listed as unspecified (BASE l. 114). The third-party code supplies one construction for each (GHR l. 203). It is a **lead**, not a primary source. ADR-0025 requires an identifiable primary source and a clear mathematical definition for admission (ADR-0025 l. 28–29). No primary source is recorded for any of the seven; Bates & Granger (1969) is listed as MISSING (SRCINV l. 147). This is an admission dependency for S12 and later, not an S4.18 gap. No acquisition is proposed.

**CP-6. Third-party construction.** Every third-party ensemble is "each projected" (GHR l. 203). The registered formula is the one before projection. A projection is a separate, declared step (§5.3).

**CP-7. Costs.** The implementation cost of a recommendation is the cost of executing the **combined** target's trade list. Costs of hypothetical constituent trades are not summed (Annex C.6, X13).

**CP-8. Downstream for every ensemble.** S12: adoption, variant, parameters, input matrix. S7: evaluation. S4.20: types, parameter classes, Method Contract. S4.23: implementation verification. S414-OD-7 and S12: duplicates.

### 4.3 The eight registered candidates

`EQ` names the placeholder in the equation list (PLAN l. 432–438). All seven keep their status NOT EXTRACTED / NOT VERIFIED. No Equation Register entry is made here.

#### ENS-0 Single-method selection

| Dimension | Assessment |
|---|---|
| Identity · source | ENS-0 (TAX l. 61). No EQ entry. ANG: "choose one method or one of 7 ensembles" (BASE l. 114) |
| Objective | Select a single proposal under the applicable combination and exposure convention |
| Construction | a = e_k. Two recorded choices: the mechanism (single method) and the proposal that populates it |
| Inputs · dependencies | The input set; the proposal's CRO report. No score is required |
| Unresolved parameters | None numerical. The applicable exposure convention is not resolved here (CP-2: S12, with S13) |
| Constraints | The proposal's own R3 result, and the check after the exposure rule |
| Computation | The portfolio is code-computed. The choice is bounded judgement |
| Decomposability | Yes: a = e_k |
| Evaluation need | Evaluate the selection procedure against the opportunity set and the simple control, and preserve the applicable research-trial accounting under S7, including selection-on-noise and research-selection effects (§10.2) |
| Failure modes | Carries one method's estimation error in full. Choosing the best-looking of K candidates selects partly on noise |
| Authority · downstream | CP-4 · CP-8 |

#### ENS-1 Simple average

| Dimension | Assessment |
|---|---|
| Identity · source | ENS-1; EQ-ENS-1. ANG names it (BASE l. 114) |
| Objective | Diversify across methods without using any estimate of their quality |
| Construction | a_k = 1/K |
| Inputs · dependencies | W only |
| Unresolved parameters | The input matrix (§3.3) |
| Constraints | §6.3 applies |
| Computation | Deterministic |
| Decomposability | Yes. The only ensemble here that is linear in W without conditions (§5.2) |
| Evaluation need | Against the simple control. Also a natural comparator for the weighted ensembles |
| Failure modes | Duplicates and near-duplicates gain weight by count. Within a roster of K entries, a construction entered twice carries 2/K against 1/K; adding a duplicate to K distinct proposals moves that construction from 1/K to 2/(K + 1) (§5.6). The result depends on which methods are in the roster |
| Authority · downstream | CP-4 · CP-8 |

#### ENS-2 Inverse tracking-error weighting

| Dimension | Assessment |
|---|---|
| Identity · source | ENS-2; EQ-ENS-2. ANG's illustrative run used it (BASE l. 273). That confers no status (ADR-0023 l. 85) |
| Objective | Give more weight to proposals close to a reference portfolio |
| Construction | a_k = (1/TE_k)/Σ_j(1/TE_j), with TE_k = √((w_k − ref)′Σ(w_k − ref)) |
| Inputs · dependencies | W; the authoritative Σ; the reference |
| Unresolved parameters | **The reference.** (i) The investor's benchmark `POL.benchmark`: rewards closeness to the benchmark. (ii) The candidate centroid: rewards consensus. ANG's text says the ensemble "rewards 'centrality'" (BASE l. 283) while its exhibit reports TE against 60/40 (BASE l. 281). (iii) Any other legitimately specified reference. These have different economic meanings. Also open: whether TE is taken on risky mixes or final portfolios, the centroid's membership, and the treatment of zero TE |
| Constraints | §6.3 applies |
| Computation | Deterministic |
| Decomposability | Yes when every TE_k > 0. The coefficients depend on W and Σ |
| Evaluation need | Whether closeness to the chosen reference improves the result net of cost, separately per reference |
| Failure modes | **Undefined when a proposal has zero tracking error to the reference under the declared authoritative Σ** (TE_k = 0). With Σ positive semi-definite and singular, that does not require identical weights: TE_k = 0 exactly when Σ(w_k − ref) = 0. S4.16 keeps distance and pseudodistance apart (CRO l. 393–396; Annex C.11). **Potential concentration towards a single proposal:** as one TE_k → 0 with the others fixed and positive, its inverse-TE term grows without bound, while its normalised coefficient stays below 1 and tends to 1. TE is an ex-ante estimate and inherits Σ's error. With the benchmark as reference it favours benchmark-like proposals whatever their merit. With the centroid, duplicates move the reference towards themselves |
| Authority · downstream | CP-4 · CP-8. No reference, floor, zero-TE convention, exclusion rule or fallback is chosen |

PC-E2's centroid (AGENTIC l. 273–281) is defined for PC-E2 and excludes PC-E2 itself. It is not automatically the ENS-2 centroid.

#### ENS-3 Backtest-Sharpe weighting

| Dimension | Assessment |
|---|---|
| Identity · source | ENS-3; EQ-ENS-3. ANG names it (BASE l. 114) |
| Objective | Give more weight to proposals whose method shows a higher historical Sharpe ratio |
| Construction | Lead: a_k ∝ max(ŜR_k, 0) ("Sharpe-weighted (floored at 0)", GHR l. 203). ANG gives no formula |
| Inputs · dependencies | One runtime backtest statistic per method, computed deterministically under the S7 protocol |
| Unresolved parameters | The floor; the window and protocol (S7); whether uncertainty in ŜR_k enters |
| Constraints | §6.3 applies |
| Computation | Deterministic |
| Decomposability | Yes when at least one ŜR_k > 0 |
| Evaluation need | The relation between three samples is declared: the one that estimates ŜR_k, the one used to choose the method or variant, and the one on which the ensemble is evaluated (§10.3) |
| Failure modes | **Undefined when no Sharpe ratio is positive.** Estimation noise in ŜR_k passes into weights. Results computed before a rule was specified are retrospective (RQ-37, OQ l. 47; Lead) |
| Authority · downstream | CP-4 · CP-8. The statistic declares its actual evaluation basis and is labelled in-sample where it is in-sample (CRO l. 198). Its display with sampling uncertainty is `[contingent: ADR-0027 D4.1]`. It is never admission evidence (ADR-0025 l. 41) |

#### ENS-4 Meta-optimisation

| Dimension | Assessment |
|---|---|
| Identity · source | ENS-4; EQ-ENS-4. ANG: the PC proposals are treated as "assets" (BASE l. 114). The objective is unspecified |
| Objective | Optimise a portfolio objective over combinations of the proposals |
| Construction | a* ∈ argmax over a ∈ A of an objective of Wa; w_E = Wa*. Lead: maximum Sharpe ratio with an asset-level cap (GHR l. 203) |
| Inputs · dependencies | **Variant (i):** the authoritative μₑ and Σ, so the proposals' moments are W′μₑ and W′ΣW (D3.9, OD). **Variant (ii):** moments estimated from the proposals' historical backtest returns |
| Unresolved parameters | The objective; A (non-negativity, sum, coefficient bounds); asset-level constraints; the variant; the solver; tie-breaking |
| Constraints | The cap applies to the asset portfolio: (Wa)ᵢ ≤ capᵢ. The third-party review writes it `W′a`, which is the same quantity if proposals are stored as rows. The code's orientation is not recorded in the repository, and no error is attributed to it |
| Computation | Deterministic, given the solver and a tie-breaking rule |
| Decomposability | Algebraically yes for an unprojected Wa* with 1′a* = 1. **The accepted scope note names meta-optimisation as non-linear** (§5.4) |
| Evaluation need | Whether it adds value over PC-B1 and over ENS-1; sensitivity of a* to the inputs |
| Failure modes | Error maximisation in μₑ, as for PC-B1 (MVOF l. 143). Can concentrate on few proposals. W′ΣW is singular with duplicates or K > N, which creates potential non-identifiability and numerical issues; whether a* is unique depends on the objective and on A (Annex C.4) |
| Authority · downstream | CP-4 · CP-8. No objective, bound, estimator or variant is chosen |

- **Relation to PC-B1 (variant (i)).** Suppose PC-B1's portfolio w_B1 maximises SR over F, the ensemble uses the same objective and inputs, H ⊆ F, and some PC-B1 optimum lies in H. Then max over H of SR equals SR(w_B1). This is equality of the **optimal value**. It does not by itself give the same portfolio, a unit coefficient on PC-B1, or unique coefficients (Annex C.4).
- **PC-B1 being an input is not enough.**
  - A coefficient bound can put its optimum out of reach (example X3).
  - Under the recorded exposure rule, a return-based method without leverage holds "a riskier efficient mix" when the risk target exceeds the tangency portfolio's volatility (MVOF l. 348). The proposal is then not the maximum-Sharpe portfolio (example X5; `INFERENCE` from S47-D6).
- **ENS-4 is not declared redundant.** Other objectives, bounds, variant (ii), or a set without an attainable PC-B1 optimum can give different results.
- **Variant (ii) can be a different empirical object.** Its moments equal the sample analogue of variant (i) when the proposals' weights are constant over the window and the same linear estimator is used. With weights that change through time they generally differ (Annex C.5). Its relation to D3.9, which bars a separately estimated μₑ or Σ from replacing the authoritative one (ADR-0027 l. 89), is **unresolved**. It stays a research lead, not an authorised production variant.

#### ENS-5 Regime-conditional weighting

| Dimension | Assessment |
|---|---|
| Identity · source | ENS-5; EQ-ENS-5. ANG names it (BASE l. 114). The mapping is unspecified |
| Objective | Let the combination depend on the identified regime |
| Construction | a = g(regime, …) with 1′a = 1. Readings kept apart, none chosen: (i) a regime-to-method weight table; (ii) weights from performance evidence conditional on the regime; (iii) the regime enters only through a composite score |
| Inputs · dependencies | A.REGIME by ID; for (ii), per-regime evaluation evidence; for (iii), the composite |
| Unresolved parameters | The regime method itself (RQ-11, S9a); g; how confidence in the regime enters |
| Constraints | §6.3 applies when a ≥ 0 and 1′a = 1 |
| Computation | Deterministic given the regime. Not computable today: no regime method is admitted |
| Decomposability | Yes when the coefficients sum to one and are fixed over the period |
| Evaluation need | Evaluation by regime, with few observations per regime; power stated honestly (RQ-26, OQ l. 36) |
| Failure modes | Regime misclassification passes into weights. Regime-conditional evidence is thin. Regime information may enter twice if the composite is already regime-dependent (DEL-4) |
| Authority · downstream | CP-4 · CP-8; S9a for the regime |

**Relation to ENS-6.** The third-party code makes the two identical (GHR l. 203). If the regime enters solely through the same composite and the same weighting map, the two coincide. That is a **sufficient** condition. Necessity is not claimed: different constructions can produce the same coefficients in a given run (example X12). ENS-5 stays registered separately.

#### ENS-6 Composite-score weighting

| Dimension | Assessment |
|---|---|
| Identity · source | ENS-6; EQ-ENS-6. ANG names it (BASE l. 114) |
| Objective | Give more weight to proposals with a higher composite score |
| Construction | a_k ∝ g(s_k), with s the composite score per proposal |
| Inputs · dependencies | **Declared score dependency:** the DEL-4 composite ranking in A.TALLY and the S12 scoring composite (DEL l. 525–528). Through DEL-4, the vote and possibly the regime |
| Unresolved parameters | g; the normalisation; which score. All S12 |
| Constraints | §6.3 applies when a ≥ 0 and 1′a = 1 |
| Computation | Deterministic given the tally |
| Decomposability | Yes when the coefficients are defined and sum to one |
| Evaluation need | Whether score-based weighting beats ENS-1; dependence on the vote; correlated voting (RQ-56) |
| Failure modes | With min–max normalisation, **undefined when all scores are equal**, and unstable with few candidates (GHR l. 197). With maps where g(0) = 0 the lowest candidate gets zero weight. That is a property of the map, not of every g (example X11). Strategic or correlated voting can reach the weights through the score |
| Authority · downstream | CP-4 · CP-8. No map, normalisation, mechanism or coefficient is adopted |

**Three objects kept apart:** DEL-4 blends vote and metric inside deliberation. ENS-6 turns a score into a portfolio at the CIO stage. ANG's CIO score rates methods or candidates on six dimensions (§4.4).

**The vote and the weights.** The peer vote is not a portfolio-weighting algorithm (ADR-0023 l. 57), and the tally is never a portfolio weight (DEL l. 517). Neither rule prohibits a *separately adopted* ensemble mechanism from using deliberation-derived information as a declared input. If S12 adopts ENS-6, the authority for the weights is that adopted method, not the vote (owner, 2026-12-16).

#### ENS-7 Trimmed mean

| Dimension | Assessment |
|---|---|
| Identity · source | ENS-7; EQ-ENS-7. ANG names it (BASE l. 114). "Trimming fraction" unspecified |
| Objective | Average the proposals while limiting the influence of extreme ones |
| Construction | **Variant (a), whole-portfolio trimming:** drop some proposals by a distance rule and average the rest: a_k = 1/m for the m retained, 0 otherwise. **Variant (b), coordinatewise trimming:** for each asset, drop extreme weights and average the rest. The coordinatewise median is the limiting case |
| Inputs · dependencies | W; for (a), a distance and its reference point |
| Unresolved parameters | The variant; the fraction or count; the metric and reference; ties; for (b), the repair that restores the budget |
| Constraints | (a): §6.3 applies. (b): §6.3 does **not** apply; the budget, bounds and group limits need checking |
| Computation | Deterministic |
| Decomposability | (a) algebraically yes. (b) not guaranteed, though possible in particular cases. **The accepted scope note names trimmed mean as non-linear** (§5.4) |
| Evaluation need | Whether trimming improves on ENS-1; sensitivity to the fraction and to duplicates |
| Failure modes | (b) need not sum to one (example X6b: 0.900), can be the zero vector for proposals with disjoint supports, and needs renormalisation or projection. (a) duplicates change which proposals look extreme |
| Authority · downstream | CP-4 · CP-8. No fraction, distance, repair or projection is adopted |

**The third-party reading of (a)** drops "the max- and min-L1 outliers" (GHR l. 203). The record does not say from which point the L1 distance is measured. If it is a centre, the minimum-distance proposal is the most *central* one, not an outlier. To be resolved if S12 considers this reading.

### 4.4 ANG's six-dimension CIO score (O-11)

| Aspect | Registered content |
|---|---|
| Dimensions and weights (ANG) | Backtest Sharpe 25, IPS compliance 15, diversification 15, regime fit 20, estimation robustness 15, CMA utilisation 10 (BASE l. 114). **The weights are not adopted** (ADR-0023 l. 75) |
| What it scores | ANG: the 21 methods (BASE l. 114). How the scores enter the choice is unspecified (ISSUES l. 27, ANG-09). The third-party code applies an argmax of the score among compliant ensembles (GHR l. 204), a pattern consistent with a bounded choice, not a rule |
| Third-party proxies | Crude research objects (GHR l. 202), for example −HHI for robustness and ±(equity − bond weight) for regime fit. Not adopted |
| Type | Computable dimensions are M.DIAGNOSTIC (TAX l. 59). The combination rule has no type or ID assigned here |
| Distinct from | The strategy-review metric score and DEL-4's blend (a different layer, ANG-09), and ENS-6 |
| Open → S12 | Whether a score is used at all; dimensions, definitions, normalisation, weights, argmax or other rule; double use of the same evidence across layers |
| Constraint already fixed | IPS compliance as a *score* never replaces the hard-constraint predicate (05 l. 11). A non-compliant candidate is not a choice, whatever its score |

### 4.5 Can the mechanisms run without library ranking methods? (O-6; G4 criterion 18, PLAN l. 576)

**Yes.** No registered ensemble needs the Method Library to rank methods. Library ranking (the library ranking methods) and peer ranking (reviewers ranking this run's proposals, §1.2) are different things, and dependence on peer ranking is assessed separately.

| ENS | Needs beyond the proposals' weights | Inherent peer-ranking dependency |
|---|---|---|
| 0, 1, 7 | Nothing (7(a): a distance) | None in the described variants |
| 2 | Σ and a reference | None in the described variants |
| 3 | One backtest statistic per method. This is a runtime diagnostic, not a library ranking | None in the described variants |
| 4 | μₑ and Σ, or variant (ii)'s moments | None in the described variants |
| 5 | A regime; for reading (ii), per-regime evaluation evidence; for reading (iii), the composite | **Variant-dependent:** reading (iii) uses the composite, which can include the vote through DEL-4 |
| 6 | **The composite score, by its own definition** | **Requires its declared composite** |

When deliberation is disabled or runs at its fallback, whether a mechanism is available depends on whether its declared inputs exist. ENS-6 is unavailable unless its declared composite exists. Not every ENS-5 variant can be assumed available: reading (iii) needs the composite, and every reading needs a regime. The others have no inherent peer-ranking dependency in the described variants.

---

## 5. Decomposability (ADR-0026 M-1; S418-D2)

### 5.1 The identity

M-1 (ADR-0026 l. 202, `VERIFIED-DERIVATION`): for w = Σ λ_k w_k with Σ λ_k = 1 held over a period, the period return is r = Σ λ_k r_k. Its stated scope: a single period, on the weights held at the period start, with no trading inside the period.

The identity uses only w_E = Wa and 1′a = 1 at the period start. It does not use how a was chosen. A nonlinear algorithm can produce a (Annex C.1).

### 5.2 Five things kept apart

| | Meaning |
|---|---|
| 1. **Linear in the input proposals** | The coefficients do not depend on W or on data about the proposals. ENS-1; ENS-0 for a given selection; ENS-5(i) for a given regime |
| 2. **Common-coefficient representation** | The final portfolio equals Wa for some a with 1′a = 1 |
| 3. **The coefficients the method actually used** | The recorded a (EC-3). Not any a that happens to reproduce the portfolio |
| 4. **The governing attribution authority** | What accepted records allow. Today: M-1 with its scope note |
| 5. **Economic or causal attribution** | Who added value. None of 1–4 establishes it (ADR-0026 l. 181) |

### 5.3 What happens after the combination

Judged on the **actual final construction**, step by step (EC-5):

| Step | Effect on the representation |
|---|---|
| **Exposure scaling (EQ-SPLIT-1)** | With exposure e fixed over the period, the final portfolio is e·Wa plus 1 − e in cash. Its return is Σ_k e·a_k·r_k + (1 − e)·r_cash, with r_k the return of proposal k's **risky mix** and coefficients summing to one. This is an **augmented representation**: risky-mix returns plus a cash or borrowing component. It is **not**, in general, a decomposition into the proposals' own final post-exposure returns (Annex C.2). For e > 1 the cash leg is borrowing at its own rate. The representation does not by itself establish M-1 authority; its applicability is part of the G4 clarification (§12) |
| **Projection, inactive** | Nothing changes |
| **Projection or repair, active** | The original a no longer reproduces the portfolio. Another representation may or may not exist (examples X6b, X7). It would be an ex-post description, not the method's coefficients, and it does **not** preserve the original construction's authorised attribution treatment |
| **Renormalisation by a scalar** | c·Wa = W(c·a). A rescaling so that the coefficients sum to one keeps a representation; it is recorded |
| **Direction rule (O3)** | Acts asset by asset after scaling (SIGPC l. 163). Treated as an active transformation |
| **Trading inside the period** | Outside M-1's single-period scope. Linking across periods: S7, S14 (RQ-54) |

M-1 is stated on the weights held at the period start. If a later step changed those weights, M-1 applies to the changed weights or not at all.

### 5.4 Classification per construction variant

| Variant | Linear in W? | Common-coefficient representation (algebra) | What the accepted scope note says of the named mechanism | Attribution treatment until the G4 clarification |
|---|---|---|---|---|
| ENS-0 | Yes, for a given selection | Yes: a = e_k | Not named; not excluded | M-1 identity |
| ENS-1 | Yes | Yes: a_k = 1/K | Not named; not excluded | M-1 identity |
| ENS-2 | No: a depends on W and Σ | Yes, when every TE_k > 0 | Not named; excluded only on a wide reading | M-1 applicability inferred under the narrow reading; formal G4 clarification outstanding |
| ENS-3 | No: a depends on the methods' statistics | Yes, when some ŜR_k > 0 | Not named; excluded only on a wide reading | M-1 applicability inferred under the narrow reading; formal G4 clarification outstanding |
| ENS-4 (i), (ii), unprojected | No | Yes: a*, when 1′a* = 1 | **Excluded by name:** non-linear, "only counterfactual attribution" | **Counterfactual only** |
| ENS-4 with an active projection | No | Not by a*; otherwise case by case | **Excluded by name** | **Counterfactual only** |
| ENS-5 (i) | Yes, for a given regime | Yes, when the coefficients are defined and sum to one | Not named; not excluded | M-1 identity, for a given regime |
| ENS-5 (ii), (iii) | No: a depends on evaluation evidence or the composite | Yes, when the coefficients are defined and sum to one | Not named; excluded only on a wide reading | M-1 applicability inferred under the narrow reading; formal G4 clarification outstanding |
| ENS-6 | No | Yes, when the coefficients are defined and sum to one | Not named; excluded only on a wide reading | M-1 applicability inferred under the narrow reading; formal G4 clarification outstanding |
| ENS-7(a) whole-portfolio | No: which proposals stay depends on W | Yes: a_k = 1/m or 0 | **Excluded by name** | **Counterfactual only** |
| ENS-7(b) coordinatewise, median | No | Not guaranteed; possible in particular cases (X6a) | **Excluded by name** | **Counterfactual only** |

"M-1 identity" always means: for the recorded coefficients, with no active later transformation, common realised returns, and the holding-period conditions of §5.1. The inferred rows carry the same conditions.

**ENS-2, ENS-3, ENS-5 (ii), (iii) and ENS-6** (`INFERENCE`; the owner's preferred narrow reading, 2026-12-22). Their coefficients depend on data about the proposals, so they are not linear in W. Two things are kept apart:
- **The mathematical identity is established.** For the recorded coefficients the final portfolio has M-1's own form, w = Σλ_k w_k, and the return identity holds under the conditions above (Annex C.1).
- **The governing treatment is inferred.** The scope note names only meta-optimisation and trimmed mean. On the narrow reading of "non-linear ensembles", these mechanisms are not excluded. On a wide reading, covering every method with data-dependent coefficients, they would also be limited to counterfactual attribution.

Their treatment is therefore not settled accepted authority, and the formal G4 clarification is outstanding (§12). Nothing here prohibits analysing them. ENS-5 (i) is treated as ENS-0 is: its coefficients do not depend on W or on data about the proposals once the regime is given (§5.2). This qualifies S418-D2; it does not reverse it.

**The four statements S418-D2 keeps apart, for ENS-4 and ENS-7:**
1. **Algebra.** Unprojected ENS-4 and ENS-7(a) satisfy the conditions M-1's derivation uses. ENS-7(b) does not in general.
2. **The accepted ADR.** Its scope note reads: "Not applicable to non-linear ensembles (meta-optimisation, trimmed mean), which allow only counterfactual attribution" (ADR-0026 l. 202). That text is accepted and unchanged.
3. **The owner's interpretation (2026-12-16).** Classify by construction, not by name.
4. **The formal clarification.** Outstanding for G4: an append-only annotation of M-1, subject to its own approval (§12). This inventory does not amend the ADR, and algebra alone gives no authority to use a treatment the scope note excludes.

### 5.5 What the representation does not establish

w_E = Wa does not establish unique coefficients, unique economic contributions, causal value added by an agent, additivity of nonlinear risk measures, or additivity of implementation costs.

| Quantity | Behaviour under w_E = Wa |
|---|---|
| Return, common realised returns, holding-period conditions | R_E = Σ a_k R_k: additive |
| Variance | Var(R_E) = a′W′ΣWa. Generally **not** the weighted average of the constituents' variances (X10: 0.020 against 0.040) |
| Volatility, VaR, CVaR, drawdown | Not additive across proposals. Euler contributions are a separate, local construct (CRO l. 226–231) |
| Sharpe ratio and other ratios | Not additive, and not averages (X10) |
| Implementation cost | Priced on the combined trade list. Constituent trades can offset (X13: zero net trade against a stand-alone sum of 0.40) |

Traceability is not causal attribution (ADR-0026 l. 181). Attribution kinds and conventions stay with S7, S12, S13 and S14 (RQ-54). **S418-D2 adopts no attribution methodology.**

### 5.6 Duplicates (O-10)

- **Recorded coefficients and identification are different questions.** The record keeps the coefficients the method used, with the group memberships (EC-3, EC-9). Whether the final portfolio identifies them is separate.
- Identical proposals make the split between them a convention: any split with the same total gives the same portfolio. Whether the final portfolio identifies the **group totals** depends on the proposal matrix, the actual portfolio and the feasible coefficient set. Linear independence of the distinct constructions guarantees uniqueness where a representation exists. Linear dependence (one proposal a combination of others, or more distinct proposals than assets) makes non-uniqueness possible: different group totals can produce the same portfolio. A particular constrained representation can still be unique (Annex C.12).
- The record does not present a split between duplicates, or between dependent groups, as an economic finding.
- Effects on the mechanisms. **Basis:** adding an identical copy of one proposal to a roster of K distinct proposals, other inputs unchanged unless stated. Comparing two entries within a fixed roster is a different basis, stated where used.

| ENS | Effect of adding a duplicate |
|---|---|
| 1 | The construction moves from 1/K to a combined 2/(K + 1); every other construction moves from 1/K to 1/(K + 1). Within a fixed roster of K entries, an entry present twice carries 2/K against 1/K |
| 2 | With a fixed reference and unchanged TEs, the combined share moves from t_d/T to 2t_d/(T + t_d), with t = 1/TE and T the sum over the original roster: more weight, not double. With the centroid reference the centroid moves towards the copy, so every TE and every coefficient can change |
| 3 | With unchanged statistics, the same form with s = max(ŜR, 0): from s_d/S to 2s_d/(S + s_d); no change when s_d = 0 |
| 6 | The scores can change as well: the vote may split between the copies, the composite may move, and a roster-dependent normalisation such as min–max may shift. The size and direction follow from the score, the vote and the map |
| 4 | The optimal value is unchanged where the copy adds no reachable portfolio; coefficients may be non-unique. Where restrictions apply to proposal coefficients, such as a per-proposal cap, duplication can loosen the effective cap per construction (two copies capped at c can carry up to 2c together). Whether the reachable set H changes depends on the other constraints |
| 5 | Depends on g |
| 7 | Changes which proposals or weights count as extreme |

- Economic grouping (algorithm, metric, τ) is S414-OD-7's (CRO l. 621). Operational consequences for weighting are S12's. Neither is settled here: no grouping algorithm, metric, threshold or weighting consequence is adopted. Until then the flag is exact identity (CRO l. 410).

---

## 6. Ensemble-candidate diagnostics, feasibility and projection

### 6.1 The candidate record (A.ENSEMBLE_CANDIDATE)

| # | Field | Content | Source · class |
|---|---|---|---|
| EC-1 | Identity | ENS ID and variant; contract version; configuration hash; run ID; problem ID | TAX l. 208–210; CRO l. 90 · Acc, OD |
| EC-2 | Input matrix | The proposal IDs **and versions** used as columns, in order; the rule that selected them; what was left out and why | TAX l. 89; ISSUES l. 26 · Acc |
| EC-3 | Coefficients used | The vector a the method produced; its sum, signs and bounds. **Inapplicable** where the method produces none (ENS-7(b)) | ADR-0026 l. 202 · Acc |
| EC-4 | Portfolios | Risky mix w_E; exposure e with the rule's ID; final portfolio p_E | CRO l. 93 · Acc |
| EC-5 | Later transformations | Each step after the combination, in order: scaling, projection, repair, renormalisation, direction rule. For each: active or inactive, and the distance moved (d₁, d_Σ) | CRO l. 242–246 (the same report for post-processed heuristics) · `INFERENCE` for ensembles |
| EC-6 | Decomposability | Whether EC-3 reproduces the final portfolio; the attribution treatment §5.4 records for the variant, with its standing (accepted scope note, or inferred under the narrow reading) | S418-D2 |
| EC-7 | Compliance | Hard-constraint result per constraint object, with slack; soft-target result per target. On p_E | CRO l. 176–177 · Acc |
| EC-8 | Diagnostics | The CRO contract's §5–§10 fields, by reference (§6.2) | BASE l. 114; TAX l. 96 · Acc |
| EC-9 | Duplicates among the inputs | Group memberships with the grouping rule's version | CRO l. 410–411 · Acc |
| EC-10 | Basis of historical inputs | For any backtest statistic consumed: protocol, window and actual evaluation basis | CRO l. 198 · Acc |
| EC-11 | Failure | The typed failure record, where construction failed | GHR l. 233 (I-2); CRO l. 166 · Acc |
| EC-12 | Provenance and resources | Method ID and version, code commit; observed resource use | DEL l. 180, l. 186 · Acc |

Types, names and codes: S4.20. No new effective-number, concentration or diversity metric is introduced.

### 6.2 Diagnostics on every candidate (O-4)

ANG evaluates each ensemble "on the same diagnostic suite" (BASE l. 114), and the taxonomy defines the candidate "with diagnostics" (TAX l. 96). So every **successfully constructed** ensemble candidate carries the CRO contract's §5–§10 fields, computed by the same formulas on its own portfolio. The Option D packet (CRO l. 595) is then computed for the recommended portfolio and for current holdings.

| Outcome | Meaning for an ensemble candidate | Example |
|---|---|---|
| **Valid** | A result under the field's definition, a true zero included | TE of p_E against `POL.benchmark` |
| **Unavailable** | A required input is missing; carries the reason and the destination | Backtest statistics until S7's protocol exists; joint risk of a mixed portfolio (F-11 → S5, S10) |
| **Undefined** | The definition yields no value | The diversification or funding ratio in its degenerate cases |
| **Inapplicable** | The field does not apply | EC-3 for ENS-7(b); distance to a base method |
| **Construction failure** | No portfolio exists, so there is nothing to diagnose. A failure record (EC-11), **not** a result value | ENS-2 with a zero TE_k under the declared Σ; ENS-3 with no positive Sharpe ratio; ENS-6 with equal scores; solver failure in ENS-4; no regime for ENS-5 |

- The first four are the CRO contract's result kinds (CRO l. 157–164). No fifth kind or new vocabulary is added. None is encoded as zero or filled by a substitute.
- A failed ensemble stays visible in the CIO's option set (CD-3) with its reason.
- Diagnostics are **informational or deliberative**. Only hard-constraint results bind (CRO l. 57–61). They establish no ranking and select no ensemble.
- Whether the CRO also comments on each ensemble candidate, or only on the recommended one, is S12's protocol.

### 6.3 When a combination preserves feasibility

**Result.** If every column w_k lies in the same convex set F, a ≥ 0 and 1′a = 1, then Wa ∈ F (Annex C.3).

**It holds only when the objects are aligned:** one problem, universe instance and allocation unit; one Effective PS version; the same cash treatment and exposure convention; the same constraint objects with the same thresholds; and, for model-based limits, the same risk estimates or scenarios.

| Constraint | Preserved by such a combination? |
|---|---|
| Budget; asset bounds; group and class limits; linear exposure limits | Yes |
| Volatility cap; tracking-error cap against a fixed reference | Yes, with a common Σ and threshold |
| CVaR cap | Yes, with a common scenario set, level and threshold |
| Turnover limit against the same current holdings | Yes: an L1 ball is convex |
| Minimum position size; cardinality; round lots | **Not in general.** These sets are not convex. Contract fields: S4.20 (INPUTS l. 234) |

**It does not apply when** a coefficient is negative, the coefficients do not sum to one, the construction is coordinatewise (ENS-7(b)), or a later step changes the portfolio.

**The exposure step needs its own check.** The result covers the risky mixes. The hard constraints are evaluated on the final portfolio (CRO l. 176), after EQ-SPLIT-1 has rescaled the combination (REG l. 469; MVOF l. 351). The volatility of a combination never exceeds the weighted average of its constituents' volatilities and can be well below it, so the scaled ensemble can carry **more** exposure than any constituent. A limit that every constituent met can then fail. Example X8: two proposals hold 61.4% of an asset after scaling, under a 65% limit; their scaled average holds 70.0%. Combining final portfolios directly would preserve the limit, but it is a different construction (CP-2), and rescaling it would raise the same question.

The exposure step is a state-dependent transformation: e depends on the combination's own volatility. So the convexity result, which keeps the combination in the common convex set, need not carry over to the final portfolio.

**Every final candidate therefore goes through the R3 predicates** (05 l. 11), whatever the theory says. No projection, repair or other exposure rule is adopted for this (§6.4).

### 6.4 Projection and repair

- A projection, repair or renormalisation is a declared deterministic step, recorded in EC-5. It is never silent and never performed by an agent.
- None is selected here. Open → S12, with S4.20 for the post-processing rule: whether any ensemble may be projected at all; onto which set; under which metric; and whether a candidate that needs it is kept, or dropped as non-compliant.
- An active projection can remove the property that defines the ensemble, as well as its coefficients (§5.3).
- A candidate that violates a hard constraint is not a choice. The consequences follow the existing rules (CRO l. 180). If **no** candidate is compliant, the CIO has nothing to recommend: that is a recorded non-decision. Its handling is S12's.

---

## 7. The CIO Decision Record and the approved portfolio decision

### 7.1 CIO Decision Record (REC.DECISION)

One record per CIO decision: a recommendation **or** a non-decision (ADR-0026 l. 61, l. 179).

| # | Field | Content | Source · class |
|---|---|---|---|
| CD-1 | Header | H-1 … H-12 (DEL l. 175–186), reused unchanged | DEL · Acc |
| CD-2 | Choice | The recommended candidate's ID. For ENS-0, the mechanism **and** the proposal, as two entries. Or the non-decision: no change recommended, or no compliant candidate | ADR-0023 l. 69; DEL l. 221 · Acc |
| CD-3 | Option set | Every ensemble candidate considered, with the failed and the non-compliant ones and their reasons | 05 l. 9; GHR l. 233 · Acc |
| CD-4 | Input set | The evidence-packet ID; which of CI-1 … CI-16 were available | TAX l. 87 · Acc |
| CD-5 | Evidence use | U-1 … U-5 entries: what was used, and for what | ADR-0026 l. 166; DEL l. 338–344 · Acc |
| CD-6 | Rationale | Why this candidate; main alternatives and why not; descriptors cited for every number | ADR-0023 l. 69; 05 l. 51 · Acc |
| CD-7 | Assumptions and invalidation conditions | What must hold, and what would end the case. **Encoding open**: typed condition or prose (S4.20, S12) | ADR-0023 l. 69; BASE l. 248 · Acc |
| CD-8 | Trade-off resolution | The pre-declared rule or authority applied where criteria conflicted | ADR-0026 l. 74 · Acc; rule S12 |
| CD-9 | Objections and dissent | Open objections, dissent reports and challenges, by ID, with the CIO's response or "not addressed" | DEL l. 613, l. 894 · Acc |
| CD-10 | Soft-target deviations | Each miss, flagged, with the investor response it requires | 07 l. 43 · Acc |
| CD-11 | CRO evidence | The CRO's risk and compliance evidence on the recommendation, its challenge, any alternative limits it recommends, and the CIO's response | S418-D1 · Acc |
| CD-12 | Independence metadata | E-1 … E-5 for the CIO against each proposer whose proposal it assesses | DEL l. 467–477 (ESC-3) · Acc |
| CD-13 | Contrast report | By reference, where PC-E2 is in the run | CRO l. 486–499 · Acc |
| CD-14 | Proposed implementation mandate | Proposed values for AF-2 … AF-8, each with its origin (§7.2) | ADR-0026 l. 85–94 · Acc |
| CD-15 | Analyses requested | The number of registered analyses the CIO requested, shown with their results | ADR-0027 l. 101 · OD |
| CD-16 | Materiality flag | By reference to the CRO contract's flag. Unavailable until its rule is registered | CRO l. 313–318 · OD |
| CD-17 | Status labels | "Not production-validated"; evaluation status of the methods and ensemble used | ADR-0025 l. 38, l. 44–45 · Acc |
| CD-18 | Operation | Agent or deterministic fallback, with the six attribution items of S4.17 | DEL l. 231–240 · Acc |
| CD-19 | Links | The approval record; the record it supersedes | ADR-0026 l. 180; TAX l. 213 · Acc |

**Two records, not one.** The CIO decision and the approved target are separate links in the trace chain (ADR-0026 l. 180). The CIO's record is a recommendation. The approved-decision record exists only after the investor approves, and it names that authority.

### 7.2 Where each value comes from (S418-D1)

The CIO proposes the decision. That does **not** mean it originates every value in it. Nine things are kept apart:

| # | Origin or control | Who or what | Can the CIO change it? |
|---|---|---|---|
| 1 | **Inherited Policy Statement constraints** | The investor, through the Policy Statement | No (05 l. 12) |
| 2 | **Fixed upstream references**: problem, universe, `POL.benchmark`, data snapshot | Upstream stages, by ID | No |
| 3 | **Governed methodological parameters**: estimators, method parameters, the class `fixed`, `system-estimated` or `user-authorized` | Method Contracts; their owning stages | No (ADR-0024 l. 29–34) |
| 4 | **Candidate values generated in code**: ensemble candidates; implementation alternatives where a method exists | Deterministic services | It may choose among them, not edit them (05 l. 9) |
| 5 | **Parameter selection**: a parameter whose contract makes it `agent-selectable`, for this role, within bounds | The contract | Within the bounds only. None is assigned today (S4.20) |
| 6 | **The recommendation** | The CIO | This is its decision |
| 7 | **Approval** | The investor (ADR-0026 l. 187–188) | No |
| 8 | **Enforcement at run time** | Predicates, the rebalancing determination, the Trader's limits | No |
| 9 | **Changes to a mandate** | Human approval (ADR-0026 l. 77) | It may propose, not apply |

- **Approval does not override the Policy Statement or a methodological authority.** An investor who wants a different constraint changes the Policy Statement. A parameter outside its contract's bounds stays outside them.
- Where no candidate generator or admitted value exists, the field is unavailable. The CIO does not fill it with a number of its own.

### 7.3 Approved-decision fields

Class: Acc (ADR-0026 l. 85–94). For AF-1 … AF-8, **the CIO recommends and the investor approves**. "Origin" refers to the numbering of §7.2.

| # | Field | Mathematical type | Permitted values now | How the value is generated | Calibrated value | Enforced at |
|---|---|---|---|---|---|---|
| AF-1 | Target w* (version) | Weight vector on the problem's universe | One compliant ensemble candidate | In code by the chosen ENS method (origin 4) | None | R3 predicates; the determination; the Trader cannot change it |
| AF-2 | Rebalancing rule (version) | Reference to a rule version with its parameters | Only a rule that can be evaluated without judgement (ADR-0026 l. 106) | Choice among admitted rules (origin 4 or 5). **None admitted yet** | S13 (RQ-44) | The deterministic determination |
| AF-3 | Implementation window | Time interval or duration | Default posture: relatively narrow (ADR-0026 l. 130). No value | Origin 4 or 5 once specified | S13 (RQ-53) | Trader mandate |
| AF-4 | Maximum interim deviation, **with its measure** | A non-negative scalar and a measure ID | **No measure or value chosen** | Origin 4 or 5 once specified; CRO evidence informs it (CD-11) | S13 (RQ-53), with S7 | Deterministic evaluation during implementation (CRO l. 589) |
| AF-5 | Urgency class | Enumerated class | Classes not defined | Choice among defined classes | S13 | Trader mandate |
| AF-6 | Escalation triggers | Set of trigger definitions | The listed examples (ADR-0026 l. 151–155). Thresholds open | Choice among defined triggers; the stated invalidation conditions are one (ADR-0026 l. 154) | S12, S13 | Monitoring (S16); the Trader escalates |
| AF-7 | Admitted timing-evidence methods, **if any** | References | None admitted | A reference to an admitted method | S13 (RQ-53) | Trader mandate |
| AF-8 | Default action while escalated | Enumerated action | Candidates: continue, hold within the window, suspend (ACC l. 113, Draft) | Choice among defined actions | S13 | Trader mandate |
| AF-9 | Fixed references | IDs: problem, Effective PS version, `POL.benchmark`, run | By reference. **Not decision fields** | Origins 1 and 2 | — | The trace chain |
| AF-10 | Version and supersession | Record links | A change to any of AF-1 … AF-8 is a new approved decision | The investor's approval | — | The record chain |

### 7.4 Roles around the decision (S418-D1)

| Role | Does | Does not |
|---|---|---|
| **CIO** | Proposes the investment decision and its implementation mandate, with reasons | Approve; originate values outside §7.2 |
| **CRO** | Supplies deterministic risk evidence. Assesses compliance and risk implications. Challenges where appropriate. May **recommend** alternative limits (CD-11). Keeps its monitoring and escalation responsibilities | Independently set or alter the investor-approved maximum interim deviation; choose the portfolio |
| **Investor** | Approves, rejects, or asks for a new proposal. Responds to flagged soft-target deviations | — |
| **Rebalancing determination** | Evaluates the approved rule in code (ADR-0026 l. 102) | Exercise judgement |
| **Trader** | Decides when and how, within the approved window and limits (ADR-0026 l. 109) | Change the target, the thesis, the rule, the window or the limits; create new exposure; run a tactical strategy (ADR-0026 l. 117–120) |
| **Tactical mandate** | Conditional on RQ-17. If it ever exists it is **separate**, with its own control, limits, costs and attribution (ADR-0026 l. 142–148) | Enter through this decision's fields |

- **Several limits can apply at once.** A Policy Statement limit, the approved interim deviation and other governed controls may all bind the same quantity; the tightest then governs. What S418-D1 settles is narrower: no existing authority makes the CRO an independent setter of this one. Future risk controls with their own accepted authority are not excluded.
- **Evaluating the role that proposed the limit.** The CIO proposes AF-4 and is later evaluated on its decisions. The independence of that evaluation (control designated by another party, pre-registration) is S7's and the full S4.2b review's. Nothing is added here.

### 7.5 Further conditions

- **The rebalancing-rule corollary covers the rule only** (ADR-0026 l. 106). Extending it to invalidation conditions or triggers would be a new requirement. A condition stated in prose needs an agent or a person to detect it (S12, S16).
- **The deviation measure matters** (research leads; nothing adopted). A tracking-error measure d_Σ moves with the risk estimate: scaling Σ by c > 1 tightens a fixed band by √c in weight space. A weight measure d₁ does not use Σ. Whether fast-reacting risk estimates make a limit procyclical depends on the measure, the threshold, the update and the response. For S13.
- **Stage ownership.** S4.18: the fields and their authority. S4.20: types and parameter classes. S11: PC parameters. S12: how the CIO forms its recommendation. S13: implementation values and conventions.

---

## 8. Evidence, traceability and unavailable information

| Requirement | Content | Source · class |
|---|---|---|
| **Citing numbers** | Every number in the CIO's text cites its descriptor: value, method and version, basis, time, provenance | 05 l. 51 · Acc. Automatic check (DR-4, S8B l. 127): Draft |
| **Horizon and interpretation** | Each item is used within its declared horizon and the interpretation admitted for the CIO | ADR-0026 l. 163–165 · Acc |
| **Missing evidence** | The CIO states what is unavailable, why, and how it limits the conclusion. It never supplies a replacement value | CRO l. 164–165 · Acc |
| **No conclusion from absence** | An unavailable flag is not "no material change" (CRO l. 314–317). An unavailable family label is not "different" (DEL l. 476) | Acc |
| **Use and influence** | Recorded use is what the CIO declares. It is not proof of causal influence | DEL l. 631 · Acc |
| **Trace chain** | Approved target → CIO decision → proposals → methods and evidence → snapshots → Effective PS → Declared PS | ADR-0026 l. 180 · Acc |
| **Counterfactual runs** | A CIO record made in a backtest, what-if or evaluation run is marked so that it cannot be read as a live recommendation | DEL l. 184, l. 222–226 · Acc; marking S4.20, S8 |
| **Replay** | The archived CIO output is reused, and everything after it is recomputed in code. A run that asks the CIO again is a new run, not a replay | 04 l. 33; DEL l. 224–225 · Acc |
| **Personal data** | Only what the role needs reaches an external model | ADR-0023 l. 34–36; ACC l. 21 (Draft) · Acc |

---

## 9. Deterministic fallback and enablement profile

### 9.1 The requirement

Every agent decision point needs a deterministic fallback rule, and the whole pipeline must run in deterministic-only mode (05 l. 10). Read from the owned decisions (F4, §2.1), the CIO stage has three decision points (`INFERENCE`; S4.20 fixes the list; the rule is S12's):

| Decision point | What the fallback must produce, where admitted, compliant alternatives exist | Otherwise |
|---|---|---|
| Choice among ensemble candidates | One compliant candidate, from the same code-computed set | A recorded non-decision: no compliant candidate (§6.4) |
| Recommend, or decline to recommend a change | One of the two | — |
| Proposed implementation mandate (AF-2 … AF-8) | Values from admitted candidates or declared defaults | The field is unavailable, with its reason (§7.2) |

**The output is conditional.** A fallback cannot be required to produce a valid portfolio when no compliant candidate exists, a required input is unavailable, no admitted implementation method exists, or a necessary parameter candidate is unavailable. The existing treatment then applies: a recorded non-decision, a failure record or an unavailable field, and escalation (F15). The fallback never fabricates a value and never relaxes a constraint.

### 9.2 Current status: declared gap

**No fallback rule is adopted for any of the three.** A deterministic-only run can therefore compute the ensemble candidates and their diagnostics, but it cannot yet complete a CIO output. The rule is S12's, with S7 for its evaluation and role as a control. This is a dependency, not a decision for S4.18.

- The third-party code picks the compliant ensemble with the highest CIO score (GHR l. 204). It shows that a rule of this form can be written. It is not adopted, and its score is not either (§4.4).
- What existing authority already requires of any later rule: deterministic and reproducible; declared inputs only; respects the R3 predicates; can be backtested, as the control for the value of agent judgement (05 l. 10); labelled as the fallback (GHR l. 233).

### 9.3 When a fallback operates

- The record is still the CIO role's Decision Record. The six attribution items are recorded separately (CD-18; DEL l. 231–240).
- Fields that only an agent fills, such as the written rationale, are **unavailable**, not filled with generated text. A code-computed output is never presented as an LLM judgement (DEL l. 242).
- The enablement profile records, per decision point, whether it ran as an agent, at the fallback, or not at all (DEL l. 654).
- The evaluation ladder's rung "adds the CIO's choice without peer review, vote or revision" (DEL l. 646) is a research lead for S7. No rung or order is adopted.

---

## 10. Evaluation needs and learning hooks

S4.18 states what must be evaluated. Protocols, statistics and thresholds are S7's.

### 10.1 Three objects to evaluate separately

1. **An ensemble mechanism**: a deterministic rule applied over time.
2. **The CIO's choice**: a decision among candidates, by an agent or by the fallback.
3. **The proposal methods** the ensembles combine: evaluated in their own right (§1.2).

A good result for one is not evidence for another.

### 10.2 Needs

| Need | Why | Destination |
|---|---|---|
| A simple control, designated by a party other than the CIO | ADR-0026 l. 68 | S7 (RQ-25) |
| Comparison with the **opportunity set**: all compliant candidates of the run | A choice can only be judged against what was available | S7 (RQ-09); related unrecorded research leads (Annex A, row 21) |
| Comparison with the deterministic fallback | It is the control for the value of agent judgement (05 l. 10) | S7, S12 |
| ENS-1 as a comparator for the estimated-weight ensembles | Shows whether the added estimation pays | S7 |
| Trial accounting | Research selection on noisy outcomes overstates what a procedure delivers. Five cases are kept apart (below) | S7 (RQ-37) |
| Costs priced on the combined trade list | CP-7 | S13, S7 |
| Power stated honestly | Few independent decisions at strategic horizons | RQ-26 (OQ l. 36) |
| Regime-conditional evidence | Few observations per regime | S7, S9a |
| Materiality of a changed recommendation | Needs S12's definition of the recommendation first | S7 after S12 (CRO l. 316, l. 742) |

**Trial accounting.** Five cases are kept apart:
1. research-stage comparisons of mechanisms, variants or candidates;
2. selection of specifications using outcomes;
3. adaptive changes to a protocol;
4. repeated application of a pre-specified selection procedure at run time;
5. the CIO's repeated choices within an authorised protocol.

A frozen rule applied at successive dates is not automatically a new trial, and no runtime choice is counted as a trial unconditionally. Which cases count as trials, and how, is S7's. The requirement is: evaluate the selection procedure and preserve the applicable research-trial accounting under S7, including selection-on-noise and research-selection effects. The qualifications of the selection-hindsight note on RQ-37 (ML-R2; OQ l. 47; Lead) are kept: results before a specification was fixed are labelled retrospective; whether they are in-sample depends on what influenced estimation, calibration or selection, not on the date alone; and the multiple-testing method and its trial universe stay S7's.

### 10.3 What historical evidence can show

ANG-19 records that ANG uses a backtest Sharpe ratio for scoring and ensemble weighting, while the paper says that the agentic pipeline "cannot be cleanly backtested". The recorded reading: "Deterministic method components can be backtested; the agentic layer cannot" (ISSUES l. 37). This is a statement about clean historical testing of the agents' **judgement**. It does not rule out other analyses. Five kinds are kept apart:

| Kind | What it is | What it can show | Limit |
|---|---|---|---|
| **Reconstruction from archived outputs** | Replay: the recorded CIO outputs, everything after them recomputed (04 l. 33) | That the recorded decision leads to the recorded result | Nothing about skill |
| **Retrospective evaluation** | A rule applied to data from before the rule was specified | How the deterministic rule would have behaved | Selection hindsight; labelled retrospective (RQ-37, OQ l. 47; Lead). In-sample or not depends on what influenced the design |
| **Historical runs of an LLM** | An agent asked to judge past periods | Very little about skill. Historical evaluation of CIO judgements carries "essentially no evidential weight" (LOOK l. 147, `INFERENCE`) | The model may have seen the outcomes. The deterministic layers are unaffected (LOOK l. 148) |
| **Prospective evaluation** | A frozen protocol, judged on outcomes after the specification and after the model's training cutoff | The cleanest available evidence on the agent's judgement | Slow; low power; a model upgrade restarts the record (LOOK l. 152–154, candidate rule) |
| **Deterministic counterfactuals** | The other candidates of the same run, or the fallback, carried forward in code | What the alternatives would have returned | Conditional comparisons, not causal effects (ADR-0026 l. 205) |

**Labels.** A statistic is labelled by its actual relation to estimation, selection and evaluation samples. Runtime use of historical data does not by itself make it in-sample (CRO l. 198).

### 10.4 Learning signals (O-2; criterion 24)

G4 criterion 24 requires each stub to declare its learning signals and the records needed for them (PLAN l. 585). That requirement is accepted. The learning **rules** of ADR-0027 are not: that the CIO's ensemble choices are learning objects is `[contingent: ADR-0027 D1.1]` (ADR-0027 l. 36), and the clean-window and per-role promotion rules are `[contingent: ADR-0027 D1.2]` (ADR-0027 l. 48, l. 50).

| # | Signal | Type | Records needed |
|---|---|---|---|
| LS-1 | Realised result of the approved target, against the control, the fallback and the opportunity set | Outcome | CD-2, CD-3, EC-1 … EC-4 of **every** candidate, REC.OUTCOME, REC.EVALUATION |
| LS-2 | Whether a stated invalidation condition occurred, when, and whether it was noticed | Outcome | CD-7; escalation records |
| LS-3 | Any forecast the CIO states explicitly | Outcome | REC.FORECAST, REC.OUTCOME |
| LS-4 | Citations that resolve, and use within admitted interpretations | Process | CD-5, CD-6 |
| LS-5 | Objections left unanswered | Process | CD-9 |
| LS-6 | Divergence from the deterministic fallback | Process | CD-18; the fallback's output (mitigation M2, a candidate: INPUTS l. 216) |
| LS-7 | Number of analyses requested before the choice | Process | CD-15 |
| LS-8 | Investor response: approved, rejected, changed | Process | Approval record |

- The unchosen candidates have to be archived from the first run. They cannot be reconstructed later from the recommendation alone.
- LS-8 records what the investor decided. It is never read as a change of preferences (05 l. 12, l. 14).
- **No learning rule is adopted:** no threshold, reward, weighting update or promotion. Material changes need human approval (ADR-0026 l. 77). F21 stays a candidate field.

---

## 11. No-container audit and implementation invariants

### 11.1 Decision types at the CIO stage (criterion 21; ADR-0026 l. 182)

| | Ensemble computation | Candidate choice | No change recommended | Proposed implementation mandate | Investor approval |
|---|---|---|---|---|---|
| **Mandate; role** | Deterministic service (M.ENSEMBLE) | CIO | CIO | CIO | Investor |
| **Method, evidence** | The ENS method; W | Input set CI-1 … CI-16 | As choice | CI-15; CRO evidence | CIO record; memo; CRO evidence |
| **Authority** | Registered configuration | F4(a) | F4(b) | F4(c), within §7.2 | ADR-0026 l. 187–188 |
| **Target acted on** | A candidate portfolio | The recommended target | Current approved target | AF-2 … AF-8 | AF-1 … AF-8 |
| **Constraints** | R3 on p_E | R1, R3, R4, R5 | R1, R4 | R1; parameter classes | Policy Statement |
| **Timing** | After the proposals and any score it needs | After deliberation | After deliberation | With the recommendation | After the recommendation |
| **Data** | Snapshot IDs | Packet ID | Packet ID | Packet ID | Record ID |
| **Rationale** | None: no discretion | CD-6 | CD-6 | CD-6, CD-14 | Investor's response |
| **Cost** | H-12, to the run | H-12, to the CIO | H-12, to the CIO | H-12; implementation cost in layer 8 | — |
| **Outcome** | EC-7, EC-8 or EC-11 | CD-2; later evaluation | CD-2; later evaluation | Approved or not | Approved-decision record |
| **Record** | A.ENSEMBLE_CANDIDATE | REC.DECISION | REC.DECISION (non-decision) | Within the CIO record | REC.DECISION (approved decision) |

A requested analysis is logged as evidence use (CD-5, CD-15), and a challenge as REC.CHALLENGE. Neither is a separate investment decision. "CIO judgement" is never used as a category for an unexplained difference in weights: any weight difference comes from a named ENS method.

### 11.2 Implementation invariants (criterion 22; ADR-0026 §5)

| # | Invariant | Source |
|---|---|---|
| IV-1 | No field lets the Trader or the execution service change the target, the rebalancing rule, the window or the limits | ADR-0026 l. 117–120; PLAN l. 583 |
| IV-2 | No field lets the CRO change an approved value. Its recommendation is recorded as a recommendation | S418-D1 |
| IV-3 | The rebalancing determination needs no judgement | ADR-0026 l. 102, l. 106 |
| IV-4 | A changed value is a new approved decision, never an edit of the old record | ADR-0026 l. 188; TAX l. 213 |
| IV-5 | Escalation never reverses the target by itself | ADR-0026 l. 157 |
| IV-6 | Implementation discretion and tactical deviation never share a field | ADR-0026 l. 120, l. 148 |
| IV-7 | No approval implies authority to submit or execute orders | ADR-0017 l. 14; ADR-0026 l. 126 |

---

## 12. Deferred decisions and dependencies

| Item | Destination |
|---|---|
| Adoption of any ENS mechanism; the CIO's decision method; any CIO score, its dimensions, normalisation, weights and selection rule | S12 |
| Input matrix: all candidates, a shortlist or another subset; which version of a revised proposal enters | S12 (ANG-08) |
| Combination basis; whether the rescaling applies when ENS-0 selects a method with its own exposure rule or absolute risk limit (CP-2) | S12, with S13 |
| Representation of the chosen combination basis and exposure conventions in the typed contracts, without silently resolving the S12/S13 question (CP-2) | S4.20 |
| ENS-2's reference and zero-TE treatment (floor, convention, exclusion or fallback); ENS-3's floor and protocol; ENS-4's objective, bounds, solver and variant, with variant (ii)'s relation to D3.9; ENS-5's mapping; ENS-6's map and equal-score case; ENS-7's variant, fraction, distance and repair | S12; S7 for protocols; S9a for regimes |
| Projection and repair of ensembles | S12; post-processing rule S4.20 |
| Primary sources for each ensemble (CP-5) | Before any admission: S12 and a later gate. No acquisition now |
| Deterministic fallback for the three CIO decision points, its output conditional on admitted, compliant alternatives (§9) | S12, with S7; the list of decision points S4.20 |
| Trial accounting for research selection and for runtime selection procedures (§10.2) | S7 (RQ-37) |
| Trade-off resolution rule (F10) | S12 |
| Definition of the recommendation for the materiality rule; CIO use of the contrast report | S12, then S7 |
| Simple control; opportunity-set comparison; pre-registration; independence of the evaluation; attribution conventions | S7; S14 for attribution (RQ-54) |
| Field types, names, codes; parameter classes; mandate values F1, F6, F7, F12, F14–F16; encoding of invalidation conditions; F20 and F21; non-convex constraint fields | S4.20 |
| AC/CMA sleeve-review mandate fields (F4–F7); not CIO fields (Annex A, row 12) | S4.20, with the S4.2b review |
| Implementation verification of ensemble formulas | S4.23 |
| Values and conventions for AF-2 … AF-8; the deviation measure; implementation cost | S13 (RQ-44, RQ-53) |
| Economic duplicate grouping; its consequences for weighting | S414-OD-7; S12 |
| Joint risk of mixed portfolios; point-in-time holdings; sensitivity set; stress design | S5, S6, S10 |
| Regime method | S9a (RQ-11) |
| Storage of input sets, candidates, decision and approval records; run structure; family taxonomy; R8 check | S8 (SYNC-4) |
| Memo content; presentation of dissent | S14 |
| Monitoring of triggers and invalidation conditions; learning rules | S16; S17 |
| Full S4.2b review, including the CRO limit-setting wording (ACC l. 55, l. 103) | Before S4.20 is finalised |
| **Clarification of M-1's scope note** (below) | G4 |

**The G4 clarification of ADR-0026 M-1.** One consolidated item; outstanding; not made here.
- **Why:** the scope note excludes "non-linear ensembles (meta-optimisation, trimmed mean)" by name (ADR-0026 l. 202). The derivation it qualifies depends on the representation w = Σλ_k w_k, not on how λ was found. Unprojected meta-optimisation and whole-portfolio trimming satisfy it. Coordinatewise trimming does not in general.
- **Standing:** ADR-0026 is unchanged, no attribution methodology is adopted, and no owner decision on the clarification is needed for S4.18. When it is made at G4, an append-only annotation of M-1 is preferred, subject to its own approval.
- **What it covers:**
  1. construction-based representability: the test is the final construction, not the mechanism's name;
  2. the two named mechanisms, meta-optimisation and trimmed mean (ENS-4; ENS-7 (a) and (b));
  3. other data-dependent mechanisms (ENS-2, ENS-3, ENS-5 (ii) and (iii), ENS-6), whose M-1 applicability is now inferred under the narrow reading (§5.4);
  4. recorded coefficients versus alternative representations of the same portfolio (§5.2, §5.6);
  5. exposure scaling and the cash or financing component: the augmented representation (§5.3; Annex C.2);
  6. active subsequent transformations: projection, repair, renormalisation and the direction rule (§5.3);
  7. holding-period and return-basis conditions (§5.1);
  8. accounting identity versus causal attribution (§5.5; ADR-0026 l. 181).
- **Until then:** ENS-0, ENS-1 and ENS-5 (i): M-1 identity. ENS-2, ENS-3, ENS-5 (ii), (iii) and ENS-6: M-1 applicability inferred under the narrow reading. ENS-4 and ENS-7: counterfactual attribution only, as the scope note says.

**Unchanged and outstanding:** S4.2b and S4.15b are DRAFT with their reviews outstanding; ADR-0027 is PROPOSED; S414-OD-7 is unresolved; PC-E2's k is not set; Q-1 … Q-4 are open.

---

## 13. Exit check, verification and hand-offs

### 13.1 Exit criterion: "Registered, not approved" (operational reading approved 2026-12-16)

| Condition | Where established |
|---|---|
| ENS-0 … ENS-7 and the CIO score carry all approved dimensions and can be set to REGISTERED FOR S12 | §4.3, §4.4 |
| Every ADR-0026 §3 mandate field is present, with content or a named destination | §2.1 |
| The input set and the Decision Record fields are complete | §3, §7.1 |
| The approved-decision fields carry type, permitted values, value origin, recommending and approving authority, calibration stage and enforcement point | §7.2–§7.3 |
| PC method evaluation, peer ranking and CIO combination are kept apart | §1.2 |
| M-1 decomposability per ensemble and variant | §5.4 |
| Nothing is adopted | §0.2, CP-4 |

### 13.2 Coverage of O-1 … O-11

| # | Requirement | Where |
|---|---|---|
| O-1 | CIO mandate stub with Option D | §2.1, §2.4 |
| O-2 | Learning signals and records | §10.4 |
| O-3 | S4.17 hand-offs: input set, versions, disagreements, dissent, enablement profile, ESC-3 | §3.1, §3.2, CD-9, CD-12, CD-18 |
| O-4 | Diagnostics for every constructed candidate | §6.1, §6.2 |
| O-5 | Deterministic fallback | §9 |
| O-6 | Ensembles without library rankings | §4.5 |
| O-7 | No-container audit; implementation invariants | §11 |
| O-8 | Written rationale and invalidation conditions | CD-6, CD-7, AF-6, §7.5 |
| O-9 | EQ-ENS-1 … 7 mapped | §4.3 |
| O-10 | Duplicates | §5.6, CI-12, EC-9 |
| O-11 | ANG's six-dimension score | §4.4 |

### 13.3 Verification

S4.18 requires no code (PLAN l. 473).
- **Documentary checks** at drafting (2026-12-16) and after the corrections (2026-12-22): every citation resolves at `5833c5e`; the dimension, field and criterion coverage; a scan for adoption wording and adopted values; the derivations of Annex C, with the arithmetic of the examples checked by working scripts kept outside the repository. Those scripts are drafting aids, not tests of record and not reference scripts. A mechanical citation check establishes the location of the cited text, not every interpretation.
- **Repository invariants**, checked in the package rehearsal on a fresh copy at `5833c5e` and again after application: the S4.13 checker's output byte-identical; the existing contingent-marker inventory of `S4_RISK_DEPENDENCIES.md` unchanged (37 occurrences on 31 lines, plus three placeholders); ADR-0027 unchanged and PROPOSED; no ADR and no verification script modified. The contingent markers of this document are counted separately. S4.18 is DONE only if both checks pass.
- **Not verified:** the ANG paper was not reread (the repository's baseline record is relied on); the third-party code was not inspected (its review is relied on); no ensemble was implemented or run (S4.23), and none was evaluated (S7).

### 13.4 Hand-offs

| To | Item |
|---|---|
| S8 (SYNC-4) | Storage of CI-, EC- and CD- records and the approved-decision record; **all** candidates archived, not only the chosen one; enablement profile |
| S12 | §12's S12 rows; the definition of the recommendation object |
| S7 | §10's needs |
| S4.20 | Types, parameter classes, mandate values; the candidate fields F20, F21; the combination basis and exposure conventions, represented without resolving S12/S13's question (CP-2); the list of CIO decision points (§9.1); the AC/CMA sleeve-review mandate fields, with the S4.2b review |
| S4.23 | Implementation verification of the formulas, with ENS-5 and ENS-6 as separate methods |
| S13 | AF-2 … AF-8 values; the deviation measure; the combination basis, with S12 |
| S14, S16, S17 | Memo; monitoring of triggers; learning |
| S4.2b review | §2.5 |
| G4 | The consolidated M-1 clarification (§12); criteria of Annex D |

---

## 14. Owner decisions

Each row states the decision's substance; the sections cited carry the full specification. The drafting records kept outside the repository are provenance only. The corrections of the substantive approval of 2026-12-22 keep the owner's item numbers (2–10); those of the package approval of the same date are cited as package items 2.1–2.3.

| ID | Decision | Carried in |
|---|---|---|
| Scope (2026-12-16) | The foundation assessment's scope is approved with O-1 … O-11, the document structure, the operational exit reading and the verification approach. Drafting outside the repository is authorised | Whole document |
| **S418-D1** (2026-12-16) | **Approved-decision authority.** ADR-0026 governs over the conflicting S4.2b DRAFT. The CIO proposes the investment decision and its implementation mandate; the investor approves. The CRO supplies evidence, assesses, challenges and may recommend alternative limits, but does not independently set or alter the approved maximum interim deviation. The Trader implements within its discretion. Value origins stay separate; approval does not override the Policy Statement or methodological authority; concurrent limits are not prohibited; evaluation independence goes to S7 and the S4.2b review; no measure, threshold or mechanism is adopted | §2.5, §7.2–§7.5, CD-11, IV-2 |
| **S418-D2** (2026-12-16) | **Decomposability.** Variants are classified by the conditions M-1 rests on, not by name. The algebra, the accepted ADR's wording, this interpretation and the formal G4 clarification are kept apart. The ADR is unchanged; representation is not accountability; no attribution method is adopted. *Qualified on 2026-12-22 (item 3), not reversed:* for ENS-2, ENS-3, ENS-5 (ii), (iii) and ENS-6, M-1 applicability is inferred under the narrow reading, with the formal G4 clarification outstanding | §5; §12 |
| S4.2b bounded review (2026-12-16) | The results A-1 … A-14 are accepted; A-7 is resolved by S418-D1; the full review stays outstanding | §2.5 |
| Substantive approval (2026-12-22) | **The owner's acceptance of the substantive draft, subject to limited corrections**, incorporated without another decision round. Not reopened: S418-D1, S418-D2 (except the qualification above), the scope, the authority labels and the other sections. Corrections: **(2.1)** combining final holdings gives effective risky-mix coefficients proportional to a_k e_k where the normalisation is defined; the risky-mix reading stays an `INFERENCE`; S4.20 represents the chosen basis without resolving S12/S13's question; **(2.2)** a state-dependent exposure step need not preserve final-portfolio feasibility; R3 checks kept; no projection, repair or exposure rule adopted; **(2.3)** the PC-B1 qualification and the optimal-value result kept; ENS-4 not redundant; **(2.4)** A.REGIME is a direct CIO input; direct evidence rights, in-code ensemble inputs and upstream objects that are not CIO inputs kept apart; no authority to change regime or CMA estimates; **(2.5)** the sleeve-review mandate fields go to S4.20 with the S4.2b review, not as CIO fields; **(3)** the narrow reading of the scope note preferred; the identity kept apart from the inferred governing treatment; the cash representation is augmented, not a decomposition into final returns; one consolidated G4 clarification; **(4)** ENS-0's objective; **(5)** ENS-2's zero tracking error under the declared Σ and its potential concentration; **(6)** peer-ranking dependencies per mechanism; **(7)** duplicates: 2/(K + 1), identification of group totals, effective caps; **(8)** trial accounting; **(9)** the fallback output conditional on admitted, compliant alternatives; **(10)** the weighted triangle bound's conditions. No ensemble, scoring mechanism, fallback rule, attribution methodology or implementation method is adopted | 2.1: CP-2, §12, §13.4, C.10 · 2.2: §6.3 · 2.3: ENS-4 · 2.4: F5, §3.1, §3.4 · 2.5: §12, §13.4, Annex A row 12 · 3: §5.3, §5.4, §12, C.2 · 4: ENS-0 · 5: ENS-2, §6.2, C.11 · 6: §4.5 · 7: §5.6, ENS-1, C.12 · 8: ENS-0, §10.2 · 9: §9.1 · 10: C.6 |
| Package authorisation (2026-12-22) | Preparation of the application package outside the repository: this document, corrected, and the minimum necessary tracker updates and dated notes, rehearsed on a fresh copy of `5833c5e` | Status line; §13.3 |
| Package approval (2026-12-22) | **The owner's approval of the application package, subject to three narrow corrections**, incorporated without another decision round, with application authorised once the revised rehearsal passes. **(Package item 2.1)** Annex C.2: the risky-mix-plus-financing identity stands; a representation through the proposals' final returns needs a common financing convention and non-zero exposures wherever e·a_k ≠ 0; a missing risky exposure (e_k = 0) cannot in general be recovered by a cash term; distinct financing components are kept; matching each coefficient is kept apart from the existence of an alternative representation. **(2.2)** Identification of group totals depends on the proposal matrix, the actual portfolio and the feasible coefficient set. **(2.3)** The composite-score input serves ENS-6, and ENS-5 (iii) where its declared composite input is required. Accepted without change: the other corrections, ENS-5 (i) as conditionally linear for a given regime, and the classifications of §5.4. Unchanged: S414-OD-7, the construction scope of ENS-5 and ENS-6, the distinction between library and peer ranking, and the consolidated G4 clarification. No ADR amendment and no attribution methodology | 2.1: C.2 · 2.2: §5.6, C.12 · 2.3: §1.1, §3.1 |
| Application and closure (2026-12-22) | **S4.18 DONE 2026-12-22:** the package applied on the owner's authorisation and verified after application. DONE is step completion only: this document stays DRAFT, registered for S12 at G4, not approved; ADR-0026 and every other ADR are unchanged, and ADR-0027 stays PROPOSED; no ensemble, CIO score, fallback rule, attribution methodology, implementation method or value is adopted; S4.2b, S4.15b and S414-OD-7 stay open; the G4 clarification of M-1 is outstanding | Status line |

---

## Annex A. Hand-forwards to S4.18

| # | Source | Item | Disposition |
|---|---|---|---|
| 1 | PLAN l. 473 | The S4.18 row: ensembles, inputs, dependencies, evaluation needs, separation, decomposability, approved-decision fields | §1.2, §4, §5, §7, §10 |
| 2 | PLAN l. 280; HANDOFF l. 396 | Option D in the CIO's mandate | §2.4 |
| 3 | CRO l. 739 | Option D packet on the final ensemble; interim-limit values | CI-9, §6.2; AF-4 (values S13) |
| 4 | CRO l. 588, l. 634 | Who proposes or sets interim limits | S418-D1; §7.2–§7.4 |
| 5 | DEL l. 894 | Input set; CIO Decision Record; ESC-3 fields | §3; §7.1 |
| 6 | DEL l. 839; CRO l. 634 | Mandate values | §2.1; values S4.20 |
| 7 | DEL l. 110, l. 840; HANDOFF l. 423 | R-4(f): past Decision Records as CIO context | §3.4: candidate, not admitted |
| 8 | DEL l. 579 | Revised and original versions at the CIO | CI-3, §3.2, EC-2 |
| 9 | DEL l. 316, l. 626 | Use of retrieved items under F6 | CI-14; values S4.20 |
| 10 | DEL l. 660 | Which decision points exist | §9.1 |
| 11 | ADAPT l. 76 | B-46: one exposure rule; ensemble rescaled | CP-2, §5.3, §6.3 |
| 12 | ACC l. 79; HANDOFF l. 402 | AC/CMA sleeve-review mandate fields "at S4.18/S4.20" | Not CIO fields. Carried to S4.20, with the S4.2b review (accepted 2026-12-22) |
| 13 | ADAPT l. 86 | B-13: exact ensemble formulas | §4.3: variants registered; the source gives none |
| 14 | GHR l. 202–204 | Third-party ensembles, score and selection | §4.3, §4.4, §9.2: leads |
| 15 | SRCINV l. 147 | Bates & Granger (1969) missing | CP-5 |
| 16 | HANDOFF l. 1108 | PC-E2's treatment in ensembles | §3.2, CI-7, CD-13 |
| 17 | SIGPC l. 213; CRO l. 755 | Near-duplicates and compositions | §3.2, §5.6 |
| 18 | ACC l. 36; PLAN l. 585 | Learning signals | §10.4 |
| 19 | CRO l. 742; CRO l. 316 | The recommendation object for the materiality rule | CD-16; definition S12 |

**Side-session research leads.** They come from review batches not yet incorporated in the repository. They are named in words and are not records here. None changes the scope.

| # | Lead | Disposition |
|---|---|---|
| 20 | AI-agents review: repeated runs of a closed choice, such as the CIO's, as a stability check; a candidate clause on independence between CIO and proposers | Pending pointers to F20 (S4.2b, S4.20) and RQ-56. Only a limited screening was done, so this does not say the review is irrelevant |
| 21 | Evaluation of a choice within its opportunity set; risk of optimising a diagnostic (Goodhart); active share | S7, S16. No field added |
| 22 | Procyclical limits under fast-reacting risk estimates; buffer-scaled rules | §7.5; S13 |
| 23 | Factor-level view of implied returns on the target | Optional extension: S10, S4.20, S14 |
| 24 | Stress evidence | No design exists: S10 |
| 25 | Goal projections | §3.4: not an objective or a selection criterion |
| 26 | Hindsight in evaluation | Recorded in part as RQ-37 (OQ l. 47); §10.3 |
| 27 | Carry; machine-learning aggregation | No ensemble or field affected |
| 28 | Offline reflection | Exploratory; not registered |
| 29 | Similarity questions Q-1 … Q-4 | Open. Q-2: "open; not an input" (§3.4) |

---

## Annex B. Citation index

Generated from this document at `5833c5e` by the working citation check, a drafting aid kept outside the repository (regenerated after the corrections of 2026-12-22). It is not a test of record.

| Abbr. | File at `5833c5e` | Lines cited |
|---|---|---|
| 04 | `04_REPRODUCIBILITY.md` | 33 |
| 05 | `05_DETERMINISTIC_VS_AGENT.md` | 9, 9–14, 10, 11, 12, 12–13, 13, 14, 51 |
| 07 | `07_POLICY_STATEMENT_GOVERNANCE.md` | 42, 43, 55 |
| ACC | `research/s4/S4_ACCOUNTABILITY.md` | 21, 35, 35–36, 36, 52, 55, 57, 60, 79, 94, 103, 111–114, 113, 122 |
| ADAPT | `research/s4/S4_ANG_ADAPTATION.md` | 76, 86 |
| AGENTIC | `research/s4/S4_AGENTIC_PC.md` | 273–281, 283 |
| BASE | `research/s4/S4_ANG_BASELINE.md` | 114, 128, 248, 273, 281, 283 |
| CRO | `research/s4/S4_CRO_CONTRACT.md` | 57–61, 57–63, 58, 75–78, 90, 90–95, 93, 157–164, 164–165, 166, 176, 176–177, 180, 198, 215, 226–231, 242–246, 313–318, 314–317, 316, 393–396, 404–412, 410, 410–411, 486–499, 488, 499, 588, 589, 593–605, 595, 599, 605, 621, 634, 739, 742, 755 |
| DEL | `research/s4/S4_DELIBERATION_REQUIREMENTS.md` | 75–79, 110, 135, 175–186, 180, 184, 186, 221, 222–226, 224–225, 231–240, 231–244, 242, 297, 316, 338–344, 346–351, 467–477, 471–478, 476, 486, 517, 525–528, 579, 592–595, 613, 626, 631, 646, 654, 660, 839, 840, 894 |
| GHR | `research/s4/S4_GITHUB_IMPL_REVIEW.md` | 197, 202, 202–204, 203, 204, 205, 233 |
| HANDOFF | `HANDOFF.md` | 396, 402, 423, 1002, 1003–1004, 1005, 1108 |
| HEUR | `research/s4/S4_HEURISTICS.md` | 245 |
| INPUTS | `research/s4/S4_INPUTS_2026-10-07.md` | 216, 234 |
| ISSUES | `research/s4/ANG_ISSUES_REGISTER.md` | 26, 27, 37 |
| LOOK | `research/s4/S4_LIT_LOOKAHEAD_2026-10-07.md` | 147, 148, 152–154 |
| MVOF | `research/s4/S4_MVO_FAMILY.md` | 143, 348, 350, 351 |
| OQ | `research/OPEN_QUESTIONS.md` | 32, 36, 47, 64 |
| PLAN | `research/s4/S4_PLAN.md` | 210, 212, 254, 280, 432–438, 473, 564, 576, 580, 583, 585 |
| REG | `research/s4/S4_EQUATION_REGISTER.md` | 469 |
| S8B | `research/s8/S8_DEVELOPER_ARCHITECTURE_BRIEF.md` | 127 |
| SIGPC | `research/s4/S4_SIGNAL_PC_COMPATIBILITY.md` | 163, 213 |
| SRCINV | `research/s4/S4_0_SOURCE_INVENTORY.md` | 147 |
| TAX | `research/s4/S4_TAXONOMY.md` | 59, 61, 83, 84, 87, 89, 94–95, 96, 97, 143, 147, 151–152, 199, 208–210, 213 |
| UPSTREAM | `research/s4/S4_UPSTREAM_INVENTORY.md` | 32 |
| ADR-0017 | `decisions/ADR-0017-authority-model.md` | 14, 16–23, 26 |
| ADR-0023 | `decisions/ADR-0023-ang-architectural-baseline.md` | 26, 30–33, 34–36, 55, 55–57, 57, 69, 70, 75, 85, 98 |
| ADR-0024 | `decisions/ADR-0024-s4-method-governance.md` | 10–15, 14–15, 15, 26, 29–34 |
| ADR-0025 | `decisions/ADR-0025-methodological-admission-vs-empirical-evaluation.md` | 27–37, 28–29, 38, 38–45, 39, 41, 43, 44, 44–45, 45 |
| ADR-0026 | `decisions/ADR-0026-agent-mandates-and-implementation-authority.md` | 58, 61, 68, 74, 77, 85, 85–94, 87–94, 102, 106, 109, 117–120, 120, 126, 130, 142–148, 148, 151, 151–155, 151–157, 154, 157, 163–165, 163–166, 166, 169, 179, 180, 181, 182, 187–188, 188, 202, 203, 205 |
| ADR-0027 | `decisions/ADR-0027-ang-adaptation-learning-risk-units.md` | 36, 48, 50, 85, 89, 100–102, 100–105, 101 |

---

## Annex C. Derivations and examples

Status: `VERIFIED-DERIVATION` for the algebra under the stated conditions. The examples (X-numbers) are constructed with fixed inputs to show that something can happen. They say nothing about how often it happens.

### C.1 The M-1 identity

Let w_E = Wa and let R be the vector of asset returns over the period. Then r_E = w_E′R = (Wa)′R = Σ_k a_k (w_k′R) = Σ_k a_k r_k.
- Used: the representation at the period start, common realised returns, no trading inside the period. With 1′a = 1 and 1′w_k = 1, w_E is fully invested and the coefficients are weights in the sense of M-1.
- Not used: how a was chosen. If a = a(W, Σ, data) is a nonlinear function, the identity holds for the value a takes.

### C.2 Exposure scaling: an augmented representation

With exposure e fixed at the period start, p_E holds e·Wa in risky assets and 1 − e in cash. Its return is r_E = Σ_k (e·a_k) r_k + (1 − e) r_c, where r_k is the return of proposal k's **risky mix** (CP-2) and r_c the cash rate; for e > 1, r_c is the borrowing rate, kept separate. The coefficients e·a_k and 1 − e sum to one (X9).
- **Augmented, not a decomposition into final returns.** The identity above, in the risky-mix returns and a financing component, stands. A representation through the proposals' own final portfolio returns needs further conditions. Proposal k's final return is r_k^f = e_k r_k + (1 − e_k) r_c,k, with r_c,k its financing return.
  - *One common financing convention.* If the ensemble and every proposal use the same cash or financing rate r_c, and e_k ≠ 0 wherever e·a_k ≠ 0, substituting r_k = (r_k^f − (1 − e_k) r_c)/e_k gives r_E = Σ_k (e·a_k/e_k) r_k^f + [1 − Σ_k e·a_k/e_k] r_c. The coefficients e·a_k/e_k are not the method's, and they sum to one only in particular cases, for example when every e_k = e (X14: e = 0.8, exposures 0.5 and 1.0, equal coefficients: Σ_k e·a_k/e_k = 1.2, and the financing coefficient is −0.2).
  - *Zero exposure.* If e_k = 0 while e·a_k ≠ 0, proposal k's final return does not in general contain the risky-mix return that the ensemble holds, and a separate cash term cannot in general recover that missing risky exposure (X14b).
  - *Distinct financing returns.* Where borrowing and lending rates differ, or the proposals use different financing conventions, the substitution leaves the applicable financing components distinct: r_E = Σ_k (e·a_k/e_k) r_k^f − Σ_k (e·a_k/e_k)(1 − e_k) r_c,k + (1 − e) r_c,E, with r_c,E the ensemble's own financing return. No common rate is assumed (X14c).
  - *Matching each coefficient versus the existence of an alternative.* The coefficients e·a_k/e_k are what matching each proposal's risky-return coefficient requires. They are not necessary conditions for every alternative representation: when the proposal portfolios are dependent, other coefficients on their final returns can give the same return (X14d).
- **Authority.** The representation does not by itself establish M-1 authority for the exposure step. Its applicability is point 5 of the G4 clarification (§12).

### C.3 Convex feasibility

If w_k ∈ F for all k, F is convex, a ≥ 0 and 1′a = 1, then Wa is a convex combination of points of F and lies in F. Volatility, tracking error to a fixed reference, CVaR for a fixed distribution and the L1 distance to fixed holdings are convex functions of the weights, so their sublevel sets are convex.

**Scaling.** σ is convex, so σ(Wa) ≤ Σ_k a_k σ(w_k). With e = min(σ*/σ(·), L), the ensemble's exposure can exceed every constituent's. X8: exposures 0.877, 0.877 and 1.000; final weight of the capped asset 0.614, 0.614 and 0.700.

### C.4 ENS-4 and PC-B1

Conditions: the same objective SR, the same μₑ and Σ; w_B1 attains the maximum of SR over F; H ⊆ F.

1. **Value.** SR(w) ≤ SR(w_B1) for every w in H. If H contains a maximiser over F, the two maxima are equal. H is the set the coefficients can actually reach, not automatically the convex hull of the proposals.
2. **Portfolio.** Equality of value does not imply the same portfolio (X2: two identical, perfectly correlated assets; every mix has SR 0.2). The maximiser is unique if F is convex, Σ is positive definite, weights sum to one and the maximum s is positive. Proof: let w₁ ≠ w₂ both attain s. Their midpoint m is in F, with μₑ′m = s(σ₁ + σ₂)/2. Two different portfolios that sum to one are not multiples of each other, so σ(m) < (σ₁ + σ₂)/2 and SR(m) > s: a contradiction.
3. **Coefficients.** a = e_B1 is the only solution only if no other allowed a gives the same portfolio. Affinely independent proposals are sufficient. With a duplicated optimum, any split gives the same Sharpe ratio (X4b).
4. **Singular W′ΣW.** When Σ is positive definite, W′ΣWd = 0 exactly when Wd = 0. Moving a along d then changes nothing, but a + td must also be allowed. At a vertex of the simplex it may not be, so the optimum can be unique although the matrix is singular (X4: rank 2 of 3, unique optimum).
5. **When PC-B1's presence is not enough.** With coefficients capped at 0.5, the best reachable Sharpe ratio is 0.263, below 0.283 (X3). With a risk target of 20% above a tangency volatility of 10.6% and no leverage, PC-B1's proposal has a Sharpe ratio of 0.231, not 0.283 (X5).

### C.5 Moments of proposals

Variant (i): the proposals' expected excess returns are W′μₑ and their covariance is W′ΣW.

Variant (ii): let r_kt = w_kt′R_t. If w_kt = w_k for every t in the window, the sample mean of r_k is w_k′R̄ and the sample covariance of the proposal returns is W′SW, with S the sample covariance of asset returns over the same window. That is variant (i) with sample moments in place of μₑ and Σ. If w_kt changes over time, the mean of w_kt′R_t also contains the covariation of weights and returns, and no fixed W reproduces the moments in general. Costs, different windows, shrinkage or other nonlinear estimators add further differences.

### C.6 Trades and costs

Let h be current holdings and p = Σ a_k p_k a combination of final portfolios with Σ a_k = 1. The net trade is p − h = Σ a_k(p_k − h). With a_k ≥ 0, the triangle inequality gives ‖p − h‖₁ ≤ Σ a_k‖p_k − h‖₁: the weighted stand-alone trades are an upper bound, and they can offset completely (X13: 0 against 0.40). For signed coefficients the general bound is ‖p − h‖₁ ≤ Σ |a_k|·‖p_k − h‖₁, and the weighted form can fail (X15: a net trade of 2.0 against a weighted sum of 1.0; Σ |a_k|·‖p_k − h‖₁ = 2.0). With minimum commissions and other nonlinear charges, cost is not additive over trades either. So cost is computed on the combined list.

### C.7 Risk and ratios

Var(R_E) = a′W′ΣWa. For two uncorrelated proposals with variance 0.04 each and equal coefficients, it is 0.020; the weighted average of the variances is 0.040 (X10). The Sharpe ratio of the average is 0.283; the average of the Sharpe ratios is 0.200.

### C.8 Coordinatewise trimming

- **It can be representable.** Proposals (0.6, 0.4, 0), (0.5, 0.4, 0.1), (0.4, 0.4, 0.2): the coordinatewise median is the middle proposal (X6a).
- **It need not be, and the budget can fail.** Proposals (0.6, 0.4, 0, 0), (0, 0.5, 0.5, 0), (0.2, 0, 0.3, 0.5): the median is (0.2, 0.4, 0.3, 0), which sums to 0.9. After renormalisation, no coefficient vector reproduces it (X6b).
- **An active projection can leave a representation, with other coefficients.** (0.9, 0.1) projected to (0.7, 0.3) is still a combination of the same proposals, but not with the coefficients the method used (X7).

### C.9 Maps from scores to weights

With min–max scores (0.9, 0.5, 0.1): the identity map gives (0.667, 0.333, 0); the exponential map gives (0.506, 0.307, 0.186) (X11). Zero weight for the lowest score is a property of the first map. A regime table and a score map can give the same coefficients in one regime and different ones in another (X12).

### C.10 Combining final holdings (CP-2)

For final risky holdings p_k = e_k w_k with 1′w_k = 1, a combination Σ_k a_k p_k (Σ_k a_k = 1) has risky part Σ_k a_k e_k w_k, with total risky weight Σ_j a_j e_j. Where that total is non-zero, normalising gives the risky mix Σ_k ã_k w_k with ã_k = a_k e_k / Σ_j a_j e_j. Then ã = a exactly when e_k = Σ_j a_j e_j for every k with a_k ≠ 0, that is, when those proposals share one exposure. X16: risky mixes (1, 0) and (0, 1), exposures 0.5 and 1.0, a = (0.5, 0.5): ã = (1/3, 2/3).

### C.11 ENS-2: zero tracking error and bounded coefficients

- **Zero TE without identical weights.** For Σ positive semi-definite, x′Σx = 0 exactly when Σx = 0, so TE_k = 0 exactly when Σ(w_k − ref) = 0. When both portfolios are fully invested, w_k − ref lies in 1^⊥, and distinct portfolios can have zero TE exactly when null(Σ) ∩ 1^⊥ ≠ {0}: the case in which S4.16 treats d_Σ as a pseudometric (CRO l. 393–396). X17a: two perfectly correlated assets with volatility 0.2, ref = (0.5, 0.5) and w = (0.8, 0.2) give TE = 0.
- **Bounded coefficients.** a_j = (1/TE_j)/Σ_i(1/TE_i) = 1/(1 + Σ_{i≠j} TE_j/TE_i) lies strictly between 0 and 1 when K ≥ 2 and every TE is positive. As TE_j → 0 with the others fixed and positive, 1/TE_j grows without bound and a_j → 1. X17b: TEs (t, 0.1, 0.2) give a₁ = 0.870 at t = 0.01 and 0.985 at t = 0.001.

### C.12 Duplicates

- **Shares.** For a rule a_k = t_k/T with T = Σ_j t_j and the other t_k unchanged by the copy, adding a copy of proposal d moves its combined share from t_d/T to 2t_d/(T + t_d). Equal weights (t = 1) give 1/K → 2/(K + 1). X18a: K = 3 gives 1/3 → 0.5; inverse-TE weights with fixed-reference TEs (0.05, 0.10, 0.20) give 0.571 → 0.727 for the first proposal, not double.
- **Identification.** It depends on the proposal matrix, the actual portfolio and the feasible coefficient set. If the distinct proposals are linearly independent, a representation, where one exists, is unique, so the final portfolio determines each group's total coefficient. If not, different group totals can produce the same portfolio, but need not. X18b: (1, 0, 0), (0, 1, 0) and their midpoint (0.5, 0.5, 0); coefficients (0.5, 0.5, 0) and (0, 0, 1) give the same portfolio. X18d: w_1 = (1, 0), w_2 = (0, 1) and w_3 = (0.5, 0.5) are linearly dependent, yet with non-negative coefficients summing to one the portfolio (1, 0) has the unique feasible representation (1, 0, 0): its second coordinate gives a_2 + 0.5·a_3 = 0, so a_2 = a_3 = 0 and a_1 = 1. The portfolio (0.5, 0.5) has two, (0, 0, 1) and (0.5, 0.5, 0).
- **Effective caps.** A cap c on each proposal coefficient allows up to 2c on a construction entered twice (X18c: c = 0.4 gives 0.8). Whether this changes the reachable set H depends on the other constraints.

---

## Annex D. Traceability

### D.1 G4 criteria (PLAN §K)

| Criterion | Sections |
|---|---|
| 10: CIO ensemble inventory, registered for S12, not approved | Status line; §0.2; §13.1 |
| 15: separation of proposal, CRO, assessment, revision and CIO; the vote is not a weighting rule; parameter classes | §0.4; §1.2; §4.3 (ENS-6); §7.2 |
| 18: can the CIO combine candidates by any registered ensemble without library rankings? | §4.5 |
| 18: does the user still approve as the "board"? | §7.2–§7.4 |
| 19: mandate stub with all ADR-0026 §3 fields | §2.1 |
| 20: horizon, admitted uses, consumer log | §3.1; §8; CD-5 |
| 21: no-container audit | §11.1 |
| 22: implementation invariants | §11.2 |
| 24: learning readiness | §10.4 |

### D.2 ANG issues

| Issue | Sections |
|---|---|
| ANG-08 (CIO input set) | §3.2, §3.3; S12 |
| ANG-09 (two scoring layers) | §4.4; ENS-6 |
| ANG-11 (effective number of assets) | §6.1: no new effective-number metric; the CRO contract's definition (CRO l. 215) |
| ANG-19 (backtest use) | ENS-3; §10.3 |
| ANG-24 (card and composite) | §1.4; ENS-6 |
| ANG-31 (no learning metric for the CIO choice) | §10.4 |
| ANG-32 (dissent reports) | CI-6, CD-9; triggers S12 |
| ANG-37 (homogenising through learning) | §10.4: no learning rule; S17 |

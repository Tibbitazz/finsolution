# Changelog — notes/v2

## 2026-12-23 — S4.19 DONE: Equation Register reconciliation, formal closure (branch `stage/s04-method-library`)

- **S4.19 DONE 2026-12-23:** on the owner's confirmation of the exit criterion and approval of the closure procedure (2026-12-23) and the owner's closure application authorisation (2026-12-23), on successful post-application verification. The reconciliation itself was applied in `6d83f18` (the entry below).
- **Exit criterion** ("All entries reconciled", `S4_PLAN.md` §G) met through complete reconciliation accounting: 68 original entries, 67 with reconciliation blocks and EQ-AG-4 accounted for by its owner-approved preservation under its existing research-lane disposition; one supplementary entry, EQ-EPO-6; 69 entries and 69 index rows; the 23 PLAN §F placeholders, each cross-referenced; 21 PC method-status records and two SEMI configuration records. EQ-AG-4 received no reconciliation block and no new extraction, verification, specification, admission, implementation, certification or enablement; its status and dependencies are unchanged.
- `research/s4/S4_EQUATION_REGISTER.md`: a dated closure note at the start of the closing "S4.19 reconciliation record", and the status line. No entry, block, status, evidence classification or decision changed.
- Trackers: `S4_PLAN.md` S4.19 row (DONE); `S4_METHODS_OUTLINE.md` Section 4 row; `HANDOFF.md` §3.1 (the hash of `6d83f18`, and a row for this commit), §3.3, the §5 stage table (S4 row), §5 item 4 and §12.5; `README.md` current position; this file. The earlier "applied, not closed" entries are kept as written.
- **Step completion only:** ADR-0027 is still PROPOSED and G4 OPEN; no method is admitted, implemented, enabled or certified; no open estimator or numerical value is adopted; the outstanding exposure, calibration and diagnostic contracts stay open (D-1 … D-30, for S4.20 and later). S4.2b and S4.15b stay open.
- Unchanged: every ADR; the S4.13 checker and every verification script; every existing bracketed status marker (in `S4_RISK_DEPENDENCIES.md`, 37 contingent-marker occurrences on 31 lines, plus three placeholders); `S4_CRO_CONTRACT.md` and `S4_RISK_DEPENDENCIES.md`.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on rehearsal copies and after application: PASS, output byte-identical to the run at `6d83f18` (sha256 `866b2e54…`). The EPO Semicov reference output is unchanged (`b03ccb25…`).
- **Next:** S4.20, typed contracts (entry: S4.19, S4_PLAN §G), not started.

## 2026-12-23 — S4.19 applied (not closed): Equation Register reconciliation (branch `stage/s04-method-library`)

- **What happened.** The S4.19 texts were applied on the owner's authorisation to apply (2026-12-23). They had been approved through Owner Reviews 1 and 2 and the final review of 2026-12-22, and applied by a guarded mechanism after a rehearsal on a fresh copy of `d621545`.
- **Not closed.** S4.19 is **not** formally closed: closure is a separate owner decision, and the `S4_PLAN.md` S4.19 row is unchanged.
- **Owner decisions:**
  - S419-D1: the 23 PLAN §F IDs without an entry are cross-referenced, not counted (option A);
  - S419-D2: engine-wide initial regularisation R_{0.05} for raw sample covariance and semicovariance, superseding the S47-D2(i) clause;
  - S419-D3: EPO Semicov as the risk-basis configurations PC-B6 · SEMI and PC-B7 · SEMI;
  - S419-D4: S4.19's own record is the register's closing section;
  - S419-D5: the ANG *FAJ* version is recorded, and V-1 is scheduled before final G4 acceptance;
  - S419-D6: EQ-DIAG-8, the diversification ratio, is a contextual CRO diagnostic, with its field contract at S4.20 (option C).
- `research/s4/S4_EQUATION_REGISTER.md`:
  - canonical notation §0 (the provisional table kept as §0.8);
  - 36 index rows (69 in all) and the "S4.19 cross-references" (23 rows);
  - 10 family headers and 67 reconciliation blocks (EQ-AG-4 preserved as recorded);
  - EQ-EPO-6 (new, S419-D3);
  - annotations on EQ-EPO-1, EQ-EPO-2, EQ-DS-1, EQ-SPLIT-1 and the S4.12b heading;
  - the closing "S4.19 reconciliation record": decisions, conventions, evidence rules, method status A.4, notation and source-version concordances, outstanding dependencies D-1 … D-30.
- **Method status.** NOTATION RECONCILED is recorded for PC-A1 … A5, PC-B1 … B7, PC-C1 … C5 and PC-D1 … D4, and for the configurations PC-B6 · SEMI and PC-B7 · SEMI. These configurations are first recorded at MATHEMATICS EXTRACTED · COMPUTATION VERIFIED (source level) in `S4_MVO_FAMILY.md`. Dated pointers sit under the ladder tables of `S4_HEURISTICS.md`, `S4_MVO_FAMILY.md`, `S4_RISK_STRUCTURED.md` and `S4_NON_TRADITIONAL.md`. No other rung is granted.
- **S419-D2 and S419-D3 texts:**
  - `S4_MVO_FAMILY.md`: S47-D2 annotation, PC-B6 cross-reference, "Semicovariance risk basis";
  - `S4_RISK_DEPENDENCIES.md`: §0 item 7, COMOM, RO-9, COV-25, the PC-B6 row and two SEMI rows, COV-1, COV-11, F-6, §7 item 4; no new contingent marker;
  - `S4_NON_TRADITIONAL.md` l. 316;
  - `10_SCOPE_EXCLUSIONS.md` X-20 (scope note; no E item changed);
  - `S4_ANG_BASELINE.md` §13.2 point 3.
- **Sources.** `S4_0_SOURCE_INVENTORY.md`: new §30 (the thesis, its research code as provenance only, and the ANG *FAJ* file, S419-D5); notes on l. 35, 159 and 328. Nothing was downloaded.
- **CRO contract.** `S4_CRO_CONTRACT.md`: new §6.9 and a §16 row, a dated cross-reference to S419-D6. S4.16 is not reopened and the contract's status is unchanged.
- **Verification.** New `research/s4/verification/s419_epo_semicov.py`: 39 [MATH] and 6 [POLICY] checks; synthetic; output sha256 b03ccb25…; not a test of record, nothing CERTIFIED. `verification/README.md`: its entry, and a Q-13 note on the `s412_downside_b5.py` row.
- **Trackers:**
  - `S4_PLAN.md` §F annotation (the S4.19 row unchanged);
  - `HANDOFF.md` §3.1 (the S4.18 row gets its hash, and a row for this commit) and §12.5;
  - this file.
- **Unchanged:**
  - every ADR (ADR-0024 not reopened; ADR-0027 PROPOSED); G4 OPEN; protected tags;
  - the S4.13 checker (`3aee22d1…`) and every existing verification script;
  - every existing bracketed status marker (in `S4_RISK_DEPENDENCIES.md`, 37 contingent-marker occurrences on 31 lines, plus three placeholders);
  - S4.2b and S4.15b as recorded; EQ-AG-4 and Bera & Park as recorded.
- **S4.13 checker** run as `env -u PYTHONOPTIMIZE python3 …` on the rehearsal copy: PASS. The output differs from the run at `d621545` (sha256 `28cff468…`) only by the S419-D2/D3 additions:
  - input rows 33 → 35;
  - objects 8 → 9;
  - candidates 24 → 25;
  - ESTIMATOR 7 → 8;
  - Binding unresolved 34 → 36;
  - decision IDs found elsewhere 33 → 35.

  New output sha256 `866b2e54c27937f9896e32639953e244fbddf89ca72cda1c60dd850e19a51e14`. The applied files were verified byte-identical to the rehearsal's by hash.

## 2026-12-22 — S4.18 DONE: CIO inventory (branch `stage/s04-method-library`)

- **S4.18 DONE 2026-12-22:** on the owner's approval of the substantive draft (2026-12-22; the corrections of its items 2–10 incorporated), the owner's authorisation to prepare the package (2026-12-22), and the owner's approval of the package with three further corrections and authorisation to apply it (2026-12-22), and successful post-application verification; the inventory scope is complete. DONE does not establish production readiness, formal approval of the document at G4, acceptance of ADR-0027, adoption of any ensemble mechanism, CIO score, fallback rule, attribution methodology, implementation method or numerical value, implementation, or empirical validation; S4.2b, S4.15b and S414-OD-7 stay open.
- New: `research/s4/S4_CIO_INVENTORY.md` (DRAFT; at G4 registered for S12, not approved): ENS-0 … ENS-7 and ANG's six-dimension CIO score registered, each with construction variants, inputs, dependencies, unresolved parameters, constraints, decomposability, failure modes and evaluation needs; PC method evaluation, peer ranking and CIO combination kept apart; the CIO mandate stub with Option D; the CIO input set; candidate diagnostics, feasibility and projection; the CIO Decision Record and approved-decision fields with value origins (S418-D1); M-1 per variant (S418-D2, qualified on 2026-12-22; the consolidated G4 clarification of ADR-0026 M-1 outstanding); the declared fallback gap; evaluation needs and learning signals; hand-forwards disposed (Annex A). §14 records the owner decisions and approvals.
- Dated notes in `HANDOFF.md`: §6 item 21 (the AC/CMA sleeve-review mandate fields: not CIO fields; to S4.20 with the S4.2b review); §6 item 42 (R-4(f): candidate context only); §10.5 SYNC-4 (S4 side done; developer side pending).
- Trackers: `S4_PLAN.md` S4.18 row; `S4_METHODS_OUTLINE.md` Section 3 row; `HANDOFF.md` §3.1, §3.3, the §5 stage table (S4 row), §5 item 4 and §12.5; `README.md` current position (one dated sentence: S4.18 done, S4.19 next); this file.
- Unchanged: every ADR (ADR-0026 unchanged; ADR-0027 PROPOSED); the S4.13 checker and every verification script; every existing bracketed status marker (in `S4_RISK_DEPENDENCIES.md`, 37 contingent-marker occurrences on 31 lines, plus three placeholders). No computation was required (S4_PLAN §G); the line citations were checked against `5833c5e`, and the examples' arithmetic, with working scripts kept outside the repository, which are not tests of record.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a rehearsal copy and after application: PASS, output byte-identical to the run at `5833c5e`.

## 2026-12-13 — Side-session intake: three notes on the batch list; ML-R1 and ML-R2 recorded; sequencing annotations (branch `stage/s04-method-library`)

- `HANDOFF.md` §6 item 38, three dated notes: B-2 takes all seven AlphaAgents records, P-1 … P-7, settled on 2026-11-22 (the list named only P-5 and P-7); B-6 takes the podcast-transcripts records P-P1 and P-P2, settled by the owner on 2026-12-07 after the list was written; B-7 takes two 2026-12-09 book-research reviews: ML factor strategies (ML-R3 not selected for drafting, not rejected) and carry, whose proposed records CA-R1 … CA-R4 are not settled; and the 2026-12-13 AI-agents review, whose seven possible records await the owner's choice and a substantive review.
- `HANDOFF.md` §5 item 4 and §6 item 38 (action column): dated planning annotations recording the remaining-S4 sequence the owner approved on 2026-12-13: drafting by stage need (B-2 before B-5 where needed; Equation Register screening before S4.19 completes; the relevant batch work before the S4.20 specifications it affects; B-3 and TPM-18 at S4.23 – S4.24; one bounded side-session disposition before the S4.26 freeze); a bounded review of S4.2b's CIO-related provisions during S4.18's foundation assessment; the full S4.2b review before S4.20 is finalised, S4.15b preferably before it too. Planning checkpoints, not new entry conditions or G4 criteria; S4_PLAN and 08_ROADMAP unchanged.
- `research/OPEN_QUESTIONS.md`, from B-7 (approved for drafting by the owner on 2026-12-09, "Yes, R1 and R2"; final texts approved by the owner on 2026-12-13, with qualifications): ML-R1 on RQ-32, R-11's candidate (D) calibrated in a realistic setting (investable universe, publication-gated signals, costs inside construction; the 115-year figure an illustrative extrapolation, not a FinSol-specific power estimate; transferability and detectability evaluated at S7; the linear composite stays the control, (D) a challenger; estimating on the traded universe a candidate safeguard, not a rule); ML-R2 on RQ-37, selection hindsight (candidate S7 controls: a publication-gated variant beside the ungated one, proxy publication years marked; results for the reference composite before its July 2026 specification labelled retrospective, with design-sample overlap disclosed; multiple-testing controls no substitute for temporal controls). Header status line extended. Research-lead annotations from a working paper; nothing adopted.
- `research/s4/S4_0_SOURCE_INVENTORY.md`: new §29 (ML-R4, approved by the owner on 2026-12-13 as administrative source registration), Esakia & Goltz, working paper, PARTIAL.
- `HANDOFF.md` §3.1: the S4.17 row gets its hash; a row for this commit. This file.
- Unchanged: every ADR (ADR-0027 PROPOSED); the S4.13 checker and every verification script; every existing bracketed status marker (in `S4_RISK_DEPENDENCIES.md`, 37 contingent-marker occurrences on 31 lines, plus three placeholders); S4_PLAN and the README.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a rehearsal copy: PASS, output byte-identical to the run at `870ebbe`.

## 2026-12-08 — S4.17 DONE: PC deliberation requirements (branch `stage/s04-method-library`)

- **S4.17 DONE 2026-12-08:** on the owner's approval of the substantive draft (2026-12-08; corrections (1)–(5) incorporated) and of the package (2026-12-08; qualifications (a)–(c) incorporated), and successful post-application verification; the metadata-specification scope is complete. DONE does not establish production readiness, formal approval of the document at G4, acceptance of ADR-0027, adoption of ANG's deliberation mechanics or of any numerical value, a final voting methodology, implementation of deliberation or implementation authority, model routing, or empirical validation; S4.2b, S4.15b and S414-OD-7 stay open.
- New: `research/s4/S4_DELIBERATION_REQUIREMENTS.md` (DRAFT; at G4 registered for S12, not approved): the metadata of proposal, reviewer-packet, CRO-commentary, assignment, review, ballot, tally, blend, shortlist, revision, disagreement and evidence-use records, with authority classes and status cases; DEL-1 … DEL-6 registered (ANG's mechanics, not adopted); record support for M3, M4, M8 and the ANG review's R-1 and R-2; population by candidate kind; the no-container audit; 21 hand-forwards disposed. §16 records owner decisions S417-D1 and S417-D2, routing confirmations C-1 and C-2, the scope approval, the substantive approval with corrections and the package approval with qualifications.
- Append-only dated notes: `ANG_ISSUES_REGISTER.md` ANG-12 (C-2: routed to S12, unverified) and ANG-36 (C-1); `OPEN_QUESTIONS.md` RQ-34 (S417-D2; the evidence-challenger role not raised); `S4_0_ACQUISITION_CHECKLIST.md` M-6.
- Trackers: `S4_PLAN.md` S4.17 row; `S4_METHODS_OUTLINE.md` Section 3 row; `HANDOFF.md` §3.1, §3.3, §5 item 4, §6 item 42 and §12.5; `README.md` current position (one dated sentence: S4.17 done, S4.18 next); this file.
- Unchanged: every ADR (ADR-0027 PROPOSED); the S4.13 checker and every verification script; every existing bracketed status marker (in `S4_RISK_DEPENDENCIES.md`, 37 contingent-marker occurrences on 31 lines, plus three placeholders). No computation was required (S4_PLAN §G); the line citations were checked against `7b916b0` with a working script kept outside the repository, which is not a test of record.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a rehearsal copy and after application: PASS, output byte-identical to the run at `7b916b0`.

## 2026-12-07 — S4.16 DONE: CRO diagnostic contract (branch `stage/s04-method-library`)

- **S4.16 DONE 2026-12-07:** the owner's closure decision, on successful post-application verification; the analytical-specification scope is complete. DONE does not establish production readiness, formal approval of the contract at G4, acceptance of ADR-0027, method admission or certification, or tests of record; F-11, S414-OD-7, S4.2b and S4.15b stay open.
- New: `research/s4/S4_CRO_CONTRACT.md` (DRAFT; at G4 registered for S12, not approved): the contract for the CRO report and candidate card, the funding report, distances and the duplicate interface, the sensitivity line and materiality flag, SCH-2, the PC-E2 contrast report and the Option D packet. §20 records owner decisions S416-D1 … D8, the contract review of 2026-12-07 (corrections C-1 … C-6; Annex B approved as corrected) and the package approval and closure.
- New: `research/s4/verification/s416_reference_diagnostics.py`: synthetic reference diagnostics, 54 checks PASS; fixture tolerances and the round-off clipping are fixture conventions, not production rules; not a test of record, nothing CERTIFIED. A block in `verification/README.md`.
- Append-only dated notes: `S4_RISK_DEPENDENCIES.md` l. 146 (the reporting contract for the funding report; F-11 open; the row's markers unchanged) and l. 288 (authority clarification on ADR-0027 D3 point 5), both citing S4.16 and contract sections without decision IDs, so the S4.13 checker's output is unchanged; `S4_AGENTIC_PC.md` (l. 31, 60, 281, 882, 893, and a new line under D8(f)); `S4_EQUATION_REGISTER.md` EQ-AG-1; `S4_SIGNAL_PC_COMPATIBILITY.md` §5 condition 3.
- Trackers: `S4_PLAN.md` S4.16 row; `S4_METHODS_OUTLINE.md` Section 3 row; `HANDOFF.md` §3.1, §3.3, §5 and §12.5; `README.md` current position (one dated sentence: S4.16 done, S4.17 next); this file.
- Unchanged: ADR-0027 (PROPOSED); the S4.13 checker and every existing verification script; every existing bracketed status marker (in `S4_RISK_DEPENDENCIES.md`, 37 contingent-marker occurrences on 31 lines); S4.14's construction.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a rehearsal copy and after application: PASS, output byte-identical to the run at `fb16f49`.

## 2026-12-07 (corrections) — SYNC-1 status and README position corrected (branch `stage/s04-method-library`)

- Two statements left stale by the S4.0–S4.2 reviews (`bf4b079`), corrected on the owner's request. No review reopened; no new architectural or methodological decision.
- `HANDOFF.md` §10.5 sync table: the SYNC-1 row read "Delivered". A dated note corrects it: SYNC-1 is open; it comes after S4.1, S4.2 and S4.2b (S4_PLAN §H); the S4.1 and S4.2 reviews are done; S4.2b is DRAFT, its review outstanding; ADR-0027 is at r5, still PROPOSED. §3.1: the previous row named `bf4b079`; a row for this commit.
- `README.md` current position: a dated note says the S4.0–S4.2 reviews are done, S4.14 and S4.15 are done, S4.2b and S4.15b remain drafted with their reviews outstanding, and S4.16 is next.
- `research/s8/S8_DEVELOPER_ARCHITECTURE_BRIEF.md` §8 sync map (DRAFT, not yet circulated): the same dated correction to the SYNC-1 state.
- Files: `HANDOFF.md` §10.5 and §3.1, `README.md`, `research/s8/S8_DEVELOPER_ARCHITECTURE_BRIEF.md` §8; this file. Append-only: dated notes only, nothing deleted or replaced. ADR-0027, `S4_RISK_DEPENDENCIES.md` and the verification scripts unchanged.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a copy with these edits: PASS, output identical to the run at HEAD.

## 2026-12-07 (reviews) — S4.0, S4.1 and S4.2 reviews done; ADR-0027 r5 (branch `stage/s04-method-library`)

- The owner's reviews before S4.16 (HANDOFF §6 item 0; recommended order item 3), in one commit, each decision separately identifiable.
- **S40-D1 (S4.0):** accepted as DONE. Every row has a status; the acquisition-route half of the exit criterion is not fully met, and route identification and acquisition for the remaining missing sources are deferred, by the owner's explicit authorisation, to the stage that uses each source. Nothing acquired; the primary-source requirement is unchanged. The Spinu (2013) row is noted as superseded by §14 (reviewed and reproduced 2026-10-08, `5db675e`). Files: `research/s4/S4_0_SOURCE_INVENTORY.md` (status line; Spinu row), `research/s4/S4_0_ACQUISITION_CHECKLIST.md` (status line).
- **S41-D1 (S4.1):** accepted as DONE, as the reconstruction of ANG v2 as of 2026-10-08; later dispositions are in the register; FinSol's adaptations are S4.2's. File: `research/s4/S4_ANG_BASELINE.md` (status line).
- **S42-D1 … D6 (S4.2 and ADR-0027),** recorded in `research/s4/S4_ANG_ADAPTATION.md` §7: S42-D1, ADR-0027 amended to r5, stays PROPOSED, formal acceptance review at G4; S42-D2, D5's total/excess field, the reference rate and the investor-specific conversion (D5 points 1 and 5); S42-D3, F-8 kept with S10, no change to ADR-0027 or S4.13; S42-D4, charter P7 and D2 (D2 point 5); S42-D5, S414-D2 recorded (D3 point 9); S42-D6, UF-1 recorded (D3 point 1). S4.2 DONE: exit criterion met; the escalated conflicts (C-5, C-6, C-11 … C-13) keep the G4 destination. SYNC-1 stays open: its S4.1 and S4.2 parts are complete; S4.2b is DRAFT, its review outstanding.
- `decisions/ADR-0027-ang-adaptation-learning-risk-units.md`: r5 (revision history; D2 point 5; D3 points 1 and 9; D5 points 1 and 5; three Consequences lines). Status PROPOSED. No other provision changed; D1 and D4 points 1–3 are not approved by this review.
- Pointers where earlier records noted these rules as missing from ADR-0027: `research/s4/S4_UPSTREAM_INVENTORY.md` UF-1 and UF-5; `research/s4/S4_AGENTIC_PC.md` §4. Status: S4_PLAN rows S4.0, S4.1, S4.2 and SYNC-1. `HANDOFF.md`: §3.1 row; §3.2 (0027); §3.3 rows; §5 (S4 row; recommended order item 3); §6 item 0; §10.10 row.
- Append-only, with one owner-authorised exception: in ADR-0027 D5 point 1 the fifth field's full stop becomes a semicolon, so that the sixth field follows (S42-D2); ADR-0027 stays PROPOSED.
- No method admitted or specified; no equation, verified result or verification script changed. The 31 contingent ADR-0027 markers in `S4_RISK_DEPENDENCIES.md` are untouched (reconciled at G4).
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a copy with these edits: PASS, output identical to the run at HEAD.

## 2026-12-07 — S4.15 DONE: upstream inventory (branch `stage/s04-method-library`)

- Owner decisions (2026-12-07), recorded in `research/s4/S4_UPSTREAM_INVENTORY.md` §11: S415-D1 content accepted after an independent review, with corrections A-1 … A-5 (C-5 withdrawn), and S4.15 DONE; S415-D2 EI-R2 described in words in §4, recorded by batch B-2, which links back; S415-D3 two relocations (CMA-L1's predictive covariance → S10; SCH-2 → S4.16); S415-D4 no sources downloaded now.
- New: `research/s4/S4_UPSTREAM_INVENTORY.md` (REVIEWED; inventory only). §1 the dependency structure (exit criterion "Dependency structure fixed"): a flow, edges UE-1 … UE-10 with sources, and the S4 / S9 / S10 split. §2 CMA-1 … CMA-7, the third-party code's formulas and fixes, leads CMA-L1 … L6, the evidence panel's candidate columns, non-equity classes. §3 combination and judge (RQ-12 stays `OPEN`). §4 the horizon grid HG-1 … HG-9 (ESC-1), proposed validity ranges (`INFERENCE`) and the forward-return check. §5 regime RG-1 … RG-5. §6 the covariance role (ANG-29 recorded). §7 signals (the Renshaw composite folded in). §8 findings UF-1 … UF-8. §9 sources. §10 handed forward.
- Corrections after the independent review (2026-12-07): the conversion after A.CMA to μ in excess of the investor's after-tax cash rate (S46-D1), with ESC-1 kept (UE-10, UF-5, the diagram; a note for ADR-0027 D5 at G4); CMA-3 consumes the authoritative Σ of a declared equilibrium problem (UF-1); the HG-3 check's domain (a simple spread r − r_f does not compound); UF-3 restated as a prior–view overlap (S47-D1); §10 rows for UF-6 … UF-8.
- Pointers: RQ-12 and RQ-11 (`research/OPEN_QUESTIONS.md`); ANG-29 (`research/s4/ANG_ISSUES_REGISTER.md`). Status: S4_PLAN row S4.15; outline tracker (Section 3 in progress). `HANDOFF.md`: §3.1 row; §3.3 row; §5 (S4 row; recommended order item 4); §6 items 35 and 38; §12.5.
- No method admitted or specified; ADR-0027 stays PROPOSED; no existing decision, equation or verification script changed. Nothing downloaded.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a copy with these edits: PASS, output identical to the run at HEAD.

## 2026-12-06 (brief) — Developer Architecture Brief written (branch `stage/s04-method-library`)

- Owner request (2026-12-06): after batch B-1, write the Developer Architecture Brief (HANDOFF §6 item 1). Owner decisions that day: "Approve content"; it lives on this branch under `research/s8/`; it goes to the developer together with the S8 UX lead, after the owner's review of that lead (§6 item 23).
- New: `research/s8/S8_DEVELOPER_ARCHITECTURE_BRIEF.md` (DRAFT). One document from S4_PLAN §I, prescribing no stack or product: what the engine is; the principles; R1–R8, I-1 … I-9 and what not to build in code; layers, roles and objects; DR-1 … DR-11 and later design inputs (ESC-3, ESC-5, ESC-6; ANG review R-6 … R-8; §6 items 36 and 37), labelled interface-only or proposal; the sync map; a **proposed** developer-readiness matrix (READY / INTERFACE ONLY / NOT READY) and core/module boundary, which ADR-0022 requires and which G8a fixes; S8a and the foundation slice; change control; reading path and handover set.
- `research/s4/S4_PLAN.md` §I: a dated pointer to the brief. `HANDOFF.md`: §3.1 row; §3.3 row; §5 (S8 row and recommended order item 5); §6 items 1 and 23; §10.1 row; §10.5 item 1; §10.10 row.
- The brief summarises; the documents it cites govern (01 §2). It accepts no DR item and changes no decision.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a copy with these edits: PASS, output identical to the run at HEAD.

## 2026-12-06 (B-1) — ANG review set recorded (branch `stage/s04-method-library`)

- Batch B-1 of HANDOFF §6 item 38: the ANG review of 2026-12-04 (a side-session review of ANG's 2 Dec 2026 webinar deck and Q&A, ten linked pages and repositories, and seven papers), settled by the owner on 2026-12-04 ("Yes record this, with the recommendation option 1 for point 6-7", plus the direction on Norwegian sources).
- `research/OPEN_QUESTIONS.md`: dated research-lead annotations R-1 … R-22 on RQ-08, 10, 11, 12, 14, 16, 18, 22, 26, 28, 32, 34, 37, 40, 53, 55, 56 and 59, and a status-line note. R-20 (TradingAgents and FinRobot functions as tools and skills of existing roles; no new agent) is the owner's decision, Option 1. No new RQ, no ADR, no scope change, no effect on S4.14.
- `research/s4/S4_ACCOUNTABILITY.md` §2: R-21, persona agents named after real investors are not in roster v0 (owner decision of 2026-12-04; reading confirmed 2026-12-06); status line note.
- `research/s4/S4_0_SOURCE_INVENTORY.md`: §28 (the deck, the Q&A, seven papers, the ten links, SR 26-2, Koijen et al. 2018, the owner's Norwegian institutions); a V-1 note on the ANG v2 entry.
- Owner decisions of 2026-12-06 for this batch: R-21 recorded as an owner decision; references to items of later batches (B-2, B-3, B-4) are written out in words with their batch, never as bare labels. Drafting changes: R-10a and R-6 cite ESC-1 and ESC-6 instead of restating them; ADR-0027 L-5 and L-7 are cited by full name; R-12's trial sentence follows S414-D10 (a registered variant is a trial; other runs and looks are recorded and S7 decides on them).
- `HANDOFF.md`: §3.1 row; §6 item 38 (B-1 done; notes for B-2) and new item 42 (reminders by stage).
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a copy with these edits: PASS, output identical to the run at HEAD.

## 2026-12-06 (latest) — `main` corrections merged (PR #5) and merged back; HANDOFF notes (branch `stage/s04-method-library`)

- On the owner's authorisation, `fix/main-corrections-2026-10-29` (`9be2d34`; C-01, C-06, C-12, 4.3 and 4.4 of 2026-10-29) was pushed and opened as PR #5. The owner then authorised the merge, made with a merge commit: `main` = `fb43852` (parents `dcce874`, `9be2d34`).
- `main` was merged back into this branch as `0c075ac`. The only conflict, this file, was resolved by keeping this branch's entries and inserting `main`'s 2026-10-29 entry (9 lines, byte-identical) in date order. `01_SOURCE_OF_TRUTH_AND_WORKFLOW.md`, `facts/README.md` (now 83 records, 81 facts), `research/S3_FINDINGS.md` and `research/S3_REGISTRY_ARCHITECTURE.md` take `main`'s version; `facts/no_wrappers.yaml` was already identical. The S4.13 checker's output is unchanged.
- `HANDOFF.md`: dated notes only, in §2.4, §3.1 (the fix-branch paragraph; rows `c90ff3a`, `0c075ac` and this commit; the refresh row named `1417edc`), §3.3, §5, §6 items 22 and 33, §9, the repository lines, the owner-authorisation table and §12.2–§12.3.
- Left as they are: the worktree `finsolution-main-fixes` and the remote branch `fix/main-corrections-2026-10-29` (the owner decides whether to remove them); §6 item 29, the 2027 tax-fact re-check after the December adoption.

## 2026-12-06 (later) — S4.13 checker: explicit failure exit (branch `stage/s04-method-library`)

- `research/s4/verification/s413_risk_dependencies.py`: the final `assert not errors, …` is replaced by `if errors: sys.exit(…)` with the same message, and `import sys` is added, as approved on 2026-11-22 (proposal (ii), after S4.14). Under `python3 -O` or `PYTHONOPTIMIZE` the `assert` was skipped, so a failing check printed PASS and exited 0. One docstring line records the change. Nothing else in the checker changed.
- Tested on copies of HEAD with one injected error (a citation of a nonexistent ADR): before the fix, normal Python exited 1 and `-O` printed PASS and exited 0; after it, normal Python, `-O`, `-OO` and `PYTHONOPTIMIZE=1` each exit 1 with the error list. Without the injection, the output under normal Python and `-O` is identical to the run before the fix.
- `research/s4/verification/README.md`: dated note on the S4.13 entry. `HANDOFF.md` §6 item 39: done.

## 2026-12-06 (later) — HANDOFF refreshed to 2026-12-06 (branch `stage/s04-method-library`)

- Owner request (2026-12-06): refresh the handoff after S4.14 closed, then commit and push. Only `HANDOFF.md` and this file changed.
- Commits the uncommitted refresh of 2026-10-30, with its later additions (2026-11-07: §6 item 35 and a §9 row; 2026-11-13: the §7 verdicts and a §9 row), and its CHANGELOG entry. Applies the deferred edits F (2026-11-15: §7) and J (dated 2026-11-22: §5; §6 items 0, 24, 25, 31 and new 36–37; §8; §9; §10.7; §10.10; §11.14) with their own scripts, as rehearsed on 2026-11-22 (owner: "Include F and J (Recommended)").
- The 2026-12-06 layer: header; §2.4 (durable drafts); §3.1 rows `df03e9b` … this refresh; §3.2 (ADR-0027 r4); §3.3 (RQ-59/60, new S4 files, 33 scripts); §5 status and recommended order; §6 items 1, 24, 25, 29, 31, 32, new items 38–41 and a resolved list; §9 paths; §10.1, §10.2, §10.3, §10.5, §10.7, §10.10; §11.6, §11.7; new §12.
- No specification, ADR, methodology or decision changed.

## 2026-12-06 — S4.14 DONE (branch `stage/s04-method-library`)

- The owner checked the four E-0 items (S414-OD-16) against `S4_PLAN.md`'s S4.14 row and accepted S4.14 as DONE on 2026-12-06 (S414-OD-17). The exit check found two open choices without a destination, and the owner gave each one: the authority of r (Section 7's quantile level) is decided together with BP-3 and the D12 question (S9 and S10/S11, then the owner); ε_Σ in D8(f) is settled at S4.16, with the duplicate grouping rule and metric (S414-OD-7). The exit check is kept outside the repository.
- `research/s4/S4_AGENTIC_PC.md`: status line (REVIEWED; S4.14 DONE); §2 row S414-OD-17; dated notes in 7.5 and §4 (the S4.14 exit row; the ε_Σ row); a §6 line.
- `research/s4/S4_PLAN.md` S4.14 row: DONE 2026-12-06. `research/s4/S4_METHODS_OUTLINE.md`: Section 2 note and tracker row. `research/s4/verification/README.md`: S4.14 entry status.
- DONE admits nothing, certifies nothing and runs no test of record. The lane stays below SPECIFIED, EQ-AG-4 stays EXTRACTED and ADR-0027 stays PROPOSED. The record's status label is mapped to 01 §5 at G4 (HANDOFF §6 item 27).
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a copy with these edits: PASS, with output identical to the run at `766cce4`.
- Unchanged: the S4.14 specification and its earlier decisions, Appendix D, the verification scripts and the S4.13 checker.

## 2026-12-06 — S4.14 Step C: the verification script (branch `stage/s04-method-library`)

- The owner approved Step C at the Step B review (2026-12-05; S414-OD-16, E-0), on Step B's run 2 (2026-12-04, after the owner's corrections C-1 … C-3 of that day), with V-8's report amended on 2026-12-06 by the owner's ruling D-B6-3 (b). Step B's scripts, outputs and report stay outside the repository.
- New `research/s4/verification/s414_adversarial_diversifier.py`: restates the Step B fixtures inline with provenance, derives the offline exact constants twice, reruns the reference solver D8(a)–(f) on C0/C1 and the V-list (V-1 … V-12, V-6 EXCLUDED), prints the Step B report's tables again and compares every output, verdict and table with the reviewed values embedded in it, by sha256; any difference is a FAIL. It refuses optimised Python and writes no files. Run on 2026-12-06 in the reviewed environment: PASS, 109 comparisons. The cross-environment tolerance stays `OPEN`. Nothing is CERTIFIED; no test of record has run.
- `research/s4/S4_AGENTIC_PC.md`: dated notes in the status line, §4 (Verification; S4.14 exit; the numerical safety margin row) and §5, and a §6 line.
- `research/s4/verification/README.md`: S4.14 entry. `research/s4/S4_PLAN.md` S4.14 row: status note.
- S4.14 stays IN PROGRESS: DONE is the owner's decision (E-0). From the Step B review: F-2 ruled 2026-12-06 (D-B6-2 (a): no change in Step B; noted for S414-OD-10 in record §4); O-1 ruled 2026-12-06 (D-B6-3 (b): V-8 also reports near-binding bounds within ε_x = 10⁻⁶; reporting only) (record §4).
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …` on a copy with these edits: PASS, with output identical to the run at `2340881`. Its `assert`/`-O` exposure stays open (follow-up, approved for after S4.14): under `python3 -O` its final assert is removed, so a failed check would not stop it.
- Unchanged: the S4.14 specification and decisions (§2, §3, §3A), Appendix D and the S4.13 checker.

## 2026-12-04 — Owner decisions ESC-1 … ESC-6 recorded (branch `stage/s04-method-library`)

- Owner decisions ESC-1 … ESC-6 (2026-12-02, "All recommended" on the six questions of the engine summary check): ESC-1 a horizon grid for CMAs; ESC-2 a contrast report on PC-E2 for the CIO; ESC-3 assessor and assessed on different LLM families; ESC-4 what an agent learns from; ESC-5 agent-requested analyses and agent-supplied evidence; ESC-6 a model tier and token budget per role. Terms confirmed: "monoculture" and "contamination".
- `research/OPEN_QUESTIONS.md`: dated annotations on RQ-08, RQ-10, RQ-12, RQ-16, RQ-22, RQ-34 and RQ-56; status line.
- `decisions/ADR-0027-ang-adaptation-learning-risk-units.md` (PROPOSED): r4, D4 point 4 (agent-requested analyses) and a Consequences line.
- `research/s4/S4_PLAN.md`: S4.15 and S4.16 scope notes. `research/s4/S4_AGENTIC_PC.md` §4: an open item for ESC-2.
- Unchanged: 05 R1 and layer 1, ADR-0027 D3, ADR-0026, and the scope of S4.14 Step B.

## 2026-12-02 — S4.14 Section 7 recorded; exit decided (branch `stage/s04-method-library`)

- Owner decision S414-OD-16 (2026-12-01, one session): S4.14's exit definition and remaining scope (E-0 … E-10, option A each). Step C needs separate approval; BP-3 is deferred to S9 and S10/S11, then the owner.
- `research/s4/S4_AGENTIC_PC.md`: new §3A (Section 7, Option A): 7.1 the candidate record, with its identity re-read against page images; 7.2 five derivations under A-1 to A-3; 7.3 relations to PC-B7, B4 and B3; 7.4 BP-3 (alternatives, the D12 question, deferral); 7.5 lane state and open items. Dated notes in the status line, §1, §2 (S414-OD-16), 6.9, §4, §5 and §6.
- `S4_EQUATION_REGISTER.md` EQ-AG-4: the source check is now `VERIFIED-SOURCE`; a note on "B = 500"; the status stays EXTRACTED.
- `ANG_ISSUES_REGISTER.md` BP-3: deferral note.
- `S4_PLAN.md` S4.14 row: status note.
- S4.13 checker run as `env -u PYTHONOPTIMIZE python3 …`: PASS, with output identical to the run before these edits, under normal execution. Its `assert`/`-O` exposure stays open (follow-up, approved for after S4.14).

## 2026-11-22 — S4.14 Section 6 decided and recorded (branch `stage/s04-method-library`)

- Owner decisions 2026-11-16 … 22, one item at a time: S414-D1 … D16 and S414-OD-1 … OD-14 (D11 and D15 settled earlier by C-14 and ADR-0030), the reading of ADR-0030 decision 4 for D10, two corrections to D8(i) (2026-11-20), and the corrections from the read-only audit of 2026-11-21 (owner instruction, 2026-11-22); S414-OD-15 authorised this package, drafted first and applied after review, with every derivation written before applying.
- New record `research/s4/S4_AGENTIC_PC.md`: the decisions (§2); the Section 6 specification as decided (§3: revision 7 with the Phase 2 consolidation, the four corrections and the owner's amendments); open items and carry-forwards (§4); evidence status (§5); derivations of every claim tagged `VERIFIED-DERIVATION` (Appendix D). Amendments made by the owner's answers: D1's run-time support sentence; D2's same-estimate wording; D4's absolute-spread check (a defect found during the decisions); D6's PC-A5 clarification; D9's pointer; D10's re-entry reading (ADR-0030 decision 4); D12's lead line; ε_f split from a new de-duplication tolerance (OD-8); the canonical-order tie rule (OD-14); the implementation authority (OD-9); D8(i)'s class condition c′Σc > 0 and its treatment of an identically zero edge polynomial (defects found while writing the derivations); from the audit of 2026-11-21: D8(i) step 7's positive-nappe filter, (A4) in C₂ and C₃ with an exact step-2 decision, Lemma C, the step-1 class check, the no-valid-α outcome, new T-10 and T-11 fixtures, D8(b)'s summation and `math.fsum` attribution, and D5, D14 and T-15 wording.
- `S4_RISK_DEPENDENCIES.md`: dated S4.14 line in §0 item 1 (S414-D16) and a correction note on the RO-2 row (S414-OD-11); checker rerun before staging: PASS; its count of decision IDs found elsewhere rises from 32 to 33 (the new S414-D16 citation) and its other counts are unchanged.
- `OPEN_QUESTIONS.md`: RQ-09 annotated (two trial counts; S414-D10, OD-12).
- `S4_GITHUB_IMPL_REVIEW.md`: dated correction to the C-08 note (the floor set is a cone for any positive semidefinite Σ).
- `S4_PLAN.md`: S4.14 step status; §F EQ-AG-3 and EQ-AG-4 notes (S414-D3, D13).
- `S4_EQUATION_REGISTER.md`: EQ-AG-1 … EQ-AG-3 added as SPECIFIED; EQ-AG-4 as EXTRACTED (identity fixed by S414-D13; resampling scheme open until Section 7).
- `S4_TAXONOMY.md` §11: dated note on reading "new trial" in ADR-0030 decision 4 (S414-D10).
- `ANG_ISSUES_REGISTER.md`: ANG-10 resolved and ANG-16 specified; Bera & Park source issues BP-1 … BP-6 and the candidate BP-7.
- `S4_0_SOURCE_INVENTORY.md` §27: two Michaud sources supplied by the owner on 2026-11-17 (a 1997 manuscript of the 1998 book; the 2007 pre-publication copy of the JOIM paper), both PARTIAL; Bera & Park recorded as supplied.
- No `HANDOFF.md` change is part of this entry; the proposed handoff updates (J) are kept for the uncommitted refresh and applied separately.
- No test of record has run; nothing is admitted; the values of k and τ_P remain open.

## 2026-11-15 — News literature, the owner's news sources and the Scherer ch. 2 addendum recorded (branch `stage/s04-method-library`)

- Owner requests: review "Factor Zoo Meets the News Library" (Didisheim et al. 2026) and "Business News and Business Cycles" (Bybee et al. 2024), assess news use by the research and analysis agents given access to the FT, DN, Finansavisen, E24 and Yahoo Finance, and examine Scherer ch. 2 (clustering, distances, the correlation problem, the autocorrelation filter, betas, down-period correlations).
- New record `research/s4/S4_NEWS_LITERATURE_2026-11-15.md`: findings NWS-1 … NWS-7, BKM-1 … BKM-6, SRC-1 … SRC-3; per-source verdicts; candidate conditions N-1 … N-8 for agents' news reading.
- `research/s4/S4_BOOK_REVIEWS_2026-11-13.md` §8 addendum: SCH-15 … SCH-22, including two book errors (note 5's metric claim; note 10's variance factor) and a mis-cited source (Dimson vs Scholes–Williams).
- `research/s4/S4_0_SOURCE_INVENTORY.md` §26; `research/OPEN_QUESTIONS.md` RQ-08, RQ-11 and RQ-28 annotated.
- No `HANDOFF.md` change is part of this entry; the proposed §7 entries are kept with the uncommitted handoff refresh.
- No signal, method, data source, decision or open question changed; no owner decision raised.

## 2026-11-13 — Reviews of four owner-uploaded books recorded (branch `stage/s04-method-library`)

- Owner request: review four uploaded books (Scherer 2010; Roncalli 2013; Tharp, *Trade Your Way to Financial Freedom*; Tharp 2008, position sizing) for the engine and its agent roles, critically, with a fit verdict per section.
- New review record `research/s4/S4_BOOK_REVIEWS_2026-11-13.md`: identity and coverage; FITS / PARTIAL / DOES NOT FIT by section; findings SCH-1 … SCH-14, RON-1 … RON-12, THA-1 … THA-5 and TPS-1 … TPS-6, each routed to a stage; reviewer's limits. Paraphrase only; no text reproduced.
- `research/s4/S4_0_SOURCE_INVENTORY.md` §25 (four rows) and a dated note on the PC-B4 critique row; `research/s4/S4_PC_SOURCE_MAP.md` PC-B4 row note.
- `HANDOFF.md` §7 and §9 entries are added to the uncommitted handoff refresh and are committed with it.
- No method, equation, decision or open question changed; no owner decision raised.

## 2026-11-08 — Four deferred items recorded from the owner's 2026-11-07 discussion (branch `stage/s04-method-library`)

- Owner instruction (2026-11-07): record a factor-regression dashboard, interactive 3D views, Damodaran's ERP and country risk premiums, and IBKR paper trading as deferred items, to be raised again at their roadmap stages; not approvals; no effect on S4.14. Applied on the owner's approval (2026-11-08) of the assessment of a transfer handoff from another session (ENGINE_V1 lineage, non-authoritative under ADR-0001).
- `research/OPEN_QUESTIONS.md`: RQ-59 (factor-regression views and fixed factor outputs) and RQ-60 (interactive views, including 3D, with the PCA conditions) added DEFERRED; RQ-12 annotated (Damodaran lead, S4.15); RQ-19 annotated (paper-trading venue, S13f); status line.
- `HANDOFF.md` §6 row 35 and a §9 path row are added to the uncommitted handoff refresh of 2026-10-30 and are committed with it (owner: "Not yet" to committing that refresh).
- No specification, ADR, methodology or S4.14 change.

## 2026-10-30 (later) — HANDOFF refreshed after the repository audit (branch `stage/s04-method-library`)

- Owner request: a fully updated handoff before answering audit Section 6 per item. Only `HANDOFF.md` and this file changed.
- Header and binding rule (branch-accepted ADRs); §2.2 notation rule (ADR-0029); §2.4 tooling (the `main` fix worktree, splitting commits, shell pitfalls, raw page text); §3.1 rows `18db5ff` … `a529048` and the `main` fix branch `9be2d34`; §3.2 ADR-0029, ADR-0030; §3.3 facts count, RQ-57/RQ-58 and S4 file rows; §5 status and recommended order; §6 items 0, 5, 24, 25 updated, new items 31–34, resolved list for 2026-10-29/30; §7 Bera & Park and the side-session verdicts; §8 floor, SCP, probe and Bera & Park rows; §9 paths; §10.2, §10.7, §10.8 (lane exits), §10.10; §11 title, §11.6, §11.7, §11.12 note.
- New §11.13 (the audit: objective, disputed points, sequence, findings and decisions, the C-09 question, disclosed assistant errors including the RQ-37/RQ-09 citation in ADR-0030), §11.14 (the S4.14 decision set D1 … D16 with recommendations and alternatives, verification plan V-1 … V-11, worked-example options, Bera & Park source issues BP-1 … BP-5), §11.15 (the data-proxy research side session; proposals P-1 … P-4 pending).

## 2026-10-30 — Repository audit, Section 5: ADR-0029 and ADR-0030 accepted (branch `stage/s04-method-library`)

- **Owner decisions C-18 and C-13** (2026-10-29, option (a) each); texts revised after the owner's review (R1–R8) and **accepted by the owner on 2026-10-30**:
  - **ADR-0029** clarifies ADR-0028 decision 4: a notation may not reuse a word of 02's vocabularies with a different meaning; a reuse passes if a reader taking the word in its 02 sense draws no false conclusion about the object's status. The S4.13 rename stands; the research-lane state `VERIFIED` is compatible (its reading tagged `INFERENCE`; entry condition fixed at S4.20). Revisions: R1 (the test replaces "same meaning"; §C's `OPEN` is narrower than §A's), R2 (ADR-0024 does not define the lane state).
  - **ADR-0030** adds the research-lane terminal states `DECLINED` (reason code required) and `WITHDRAWN`; records append-only; re-entry as a new version counts as a new trial; a failed step before review goes to the review or is declined by the owner. Revisions: R3 (`withdrawn` already a `legal_status` value and used for withdrawn proposals; same sense), R4 (`REJECTED` avoided because 02 §B reserves it to the owner), R5 (`NOT_DISTINCT` rests on S4_TAXONOMY §9 and the admission distinctness test, not invariant I-3), R6 (run logs required here, not by ADR-0024 §1), R7 (S4_TAXONOMY §11 note), R8 (failed steps).
- **Updated:** decision register (rows ACCEPTED; ADR-0028 row notes the clarification; acceptance note); 02 header and §A annotation line (ACCEPTED); `S4_TAXONOMY.md` §11 dated note; README current position and HANDOFF §6 item 28 and §10.1 authority row (ADR-0028 … ADR-0030 accepted on the branch).
- ADR-0028's own file is unchanged (clarification, not supersession; precedent ADR-0013).

## 2026-10-29 — Small corrections on `main` (branch `fix/main-corrections-2026-10-29`)

- **Owner decisions of 2026-10-29** (repository audit; 01 §3 small corrections, no decision changed). A correction goes to `main` when the defect exists on `main` and the fix cites nothing that exists only on an unmerged branch (owner decision 0.1, all stages).
- 01 §8: the stale bullet saying S0 "is pushed and merged only on owner approval at gate G0" is replaced by the general stage-branch rule, pointing to the README's current position.
- `S3_REGISTRY_ARCHITECTURE.md` header: "Proposed decision: ADR-0019" → "Decision basis: ADR-0019 (ACCEPTED at G3)"; the facts are registry v1 records, with only the physical format provisional. `facts/README.md` line 5 aligned with its own status line (owner decision C-06).
- **ASK eligible holdings, version 2** (`no.wrapper.ask.eligible_holdings@2`, owner approval P5 of 2026-10-25, recorded on `stage/s04-method-library`): applied here byte-identically; v1 carries `superseded_by`. Version 2 corrects the claim wording only ("EEA-listed shares" → issuer domiciled in the EEA; listing alone does not qualify). `facts/README.md`: 83 records, 81 facts (owner decision C-12).
- **`no.tax.parameters_2027`** (`reverify_by` 2026-10-31) is left to expire as designed (03 §4). The October re-check after the budget proposal (S3 §8) is skipped by owner decision; one re-check follows Storting adoption and Skatteetaten publication in December. Reason: proposed values are not law and nothing consumes 2027 parameters before S5. The replacement version also corrects `legal_status` (owner decision 4.4, option (b)).
- `S3_FINDINGS.md` §2 table: a dated pointer note under the table says the registry record `no.wrapper.ask.eligible_holdings@2` governs ASK eligible holdings (issuer domicile, not listing). The G3 row is unchanged. A pointer to the governing record that changes no decision (ADR-0019 makes the registry the authority for facts) is a small correction under 01 §3 (owner decision 4.3, option (a)).

## 2026-10-29 (latest) — Repository audit, Section 5 (S4) corrections (branch `stage/s04-method-library`)

- **Owner decisions of 2026-10-29, Section 5:**
  - C-09, option (a): dated notes on EQ-SPLIT-1 (`S4_EQUATION_REGISTER.md`) and S47-D6 point 1 (`S4_MVO_FAMILY.md`), binding at G4 with B-46: the Policy Statement holds no risk target; σ* is a derived model parameter set by calibration (ADR-0010; RQ-02d, S11) and enters S4 contracts as a typed input. No Policy Statement field added. HANDOFF §8 EQ-SPLIT-1 row and the G4 binding row list the note;
  - C-15: README current position updated (ADR-0023 … ADR-0026 and ADR-0028 accepted on the branch, ADR-0027 PROPOSED; S4.0 … S4.13 worked through; per-step status in HANDOFF §5);
  - C-16: RQ-57 status "ON HOLD" relabelled `DEFERRED` (02 §C);
  - C-17: `VERIFIED-ABSTRACT` retired (9 uses in `S4_RISK_MODEL_CHOICE.md`, 1 in ADR-0027, PROPOSED) as `VERIFIED-SECONDARY` (abstract), which ADR-0028's definition covers. The ADR-0028 sweep missed this label; ADR-0028's Context undercounts the labels in use;
  - C-10: HRP-1 figures corrected to the committed check (61/100; turnover mean 4.9%, maximum 43.9%; published vs tree-split mean 16.2%, maximum 48.4%); 127/200 and 52% came from a run not in the repository. `s44_hrp_lopez_de_prado.py` now prints the turnover statistics (assertions unchanged); HANDOFF §8 row and verification README updated;
  - C-08: the SCP convergence row in `S4_GITHUB_IMPL_REVIEW.md` states its conditions; stationary is not locally optimal;
  - C-07: S4_PLAN §F rows EQ-AG-3 (k open; 0.75 not adopted) and EQ-AG-4 (from the primary source; ANG's variant is ANG-10) carry dated corrections;
  - C-14: HANDOFF §6 item 14 widened to methods originated inside the engine; interim scope: the Researcher proposes published methods only;
  - C-18 and C-13: see 2026-10-30 (ADR-0029 and ADR-0030).

## 2026-10-29 (later) — Repository audit, Section 4 (S3) decisions recorded on this branch (branch `stage/s04-method-library`)

- **Owner decisions of 2026-10-29, Section 4:** C-06, C-12 and the 2027 tax-parameter record go to `main` (branch `fix/main-corrections-2026-10-29`; HANDOFF §2.2 routing). Recorded here are the items that live only on this branch.
- **RQ-58 added, DEFERRED:** Nordic extension (Sweden, Denmark, Finland listings) of the supported universe; reason, revisit trigger and scoping recorded; RQ-07 cross-referenced.
- **HANDOFF:** §6 items 29 (2027 income-tax parameters: expire as designed, re-check in December) and 30 (RQ-58); §10.10 universe row; item 22 closed (decision 4.3, option (a): pointer note on `main`).

## 2026-10-29 — Repository audit, Section 1 (S0) corrections (branch `stage/s04-method-library`)

- **Owner decisions of 2026-10-29** on the sequential repository audit (Step 0 and Section 1).
- **Charter P5 annotated (ADR-0025).** "Empirical admissibility" in P5 is superseded and kept as history; ADMISSIBLE is methodological admission (ADR-0025 §2), and empirical evaluation is a separate S7 axis (§3). ADR-0025's consequences named 02 and 06 but not the charter. P7 is not annotated: ADR-0025 does not address whether a method remains enabled; P7's interplay with ADR-0027 D2 (PROPOSED) belongs to the ADR-0027 review.
- **HANDOFF:**
  - §2.2: the correction-routing rule (owner decision 0.1; every stage);
  - §10.1: ADRs accepted on `main` (0001–0022) are separated from those accepted on the S4 branch (0023–0026), which bind Track A on the branch and give Track B interfaces and stubs only until the G4 merge;
  - §6 items 27 (status labels of S4 documents, mapped at G4) and 28 (whether 01 §2 needs a branch-acceptance clause, decided at G4).
- **ADR-0028 (ACCEPTED 2026-10-29; evidence tags; extends ADR-0003 and supersedes it in part for the `OPEN` accompaniment)**, owner decision C-04 ((i) option a2, (ii) rename, (iii) handoff rule):
  - 02 §A annotated: `VERIFIED-SECONDARY` and `INFERENCE` added with their accompaniment and use limits; `VERIFIED-REPO`, `HYPOTHESIS` and `UNVERIFIED` retired and mapped; register row added;
  - re-tagged individually: ANG issues register (1), source inventory (2), S4 inputs memo (legend and 1), S4_MVO_FAMILY (1), third-party code review (legend), S6 lead (legend note and 1); S4_PLAN §E.1 and HANDOFF §2.2 point to 02 §A;
  - S4.13 markers renamed `[established: …]` → `[settled: …]` and `[provisional: …]` → `[contingent: …]` (138 and 38 markers; 7 Binding cells) in §1–§9; dated §10–§12 unchanged; the checker renamed and now rejects retired markers; its output is identical to the pre-rename output once names are mapped;
  - acceptance: ADR-0003 status line and register row record the partial supersession; HANDOFF §3.2, §6 item 28 and §10.1 list ADR-0028;
  - decision 7, option (a): `OPEN` is accompanied by an RQ-id or by the stage or open item that will settle it; the six unknowns are re-tagged `OPEN` (RQ-35; RQ-08 via O-5; S6 three times; S8 once).

## 2026-10-28 (third) — HANDOFF fully refreshed (branch `stage/s04-method-library`)

- **Owner request:** every HANDOFF section was checked against the repository and stale statements were updated:
  - §2.2: developer UX documents name no product; Investwiser's AI assistant;
  - §2.4: tooling;
  - §3.1 and §3.3: commits and file rows;
  - §4.1 and §4.6: the Renshaw composite, the score table and F-1;
  - §5: status and the recommended order;
  - §6: items 1, 3, 10, 11 and 13; new items 24–26;
  - §7–§9: sources, results and local paths;
  - §10: the developer guide;
  - §11: including the new §11.12, the S4.14 layout.
- *[2026-10-29]* **Before commit, three factual corrections** (owner decision 0.2, audit of 2026-10-29):
  - the 75% Sharpe floor is governed by ADR-0023 §8 (accepted; not a draft to reconcile) and X-21; k is open (§3.3 S4.2 row, §6 item 24, §11.12);
  - the SCP convergence claim and the second-order-cone claim now state their conditions (§11.12);
  - Bera & Park (2008) is supplied (§5, §6 items 3 and 25, §9, §11.12).
- No governing document changed.

## 2026-10-28 (later) — Hecht (2014) record fixes (branch `stage/s04-method-library`)

- **Owner approval:**
  - `S4_NON_TRADITIONAL.md` §9.8 Cavaglia row corrected: Hecht (2014) and Kepos (2018) are cited for treating the candidate as any mixture of assets, factors or return drivers. The base-to-reference analogy is Cavaglia et al.'s own (p. 76).
  - Citation issue CHS-1 (Hecht 2014 listed as an AQR working paper; the article is from hedgefundinsight.org, 2014) recorded in `ANG_ISSUES_REGISTER.md`.
  - Source-inventory cross-references; HANDOFF (§3.1, §5, §6 item 12, §11.2, §11.6, §11.11).

## 2026-10-28 — S4.13 accepted; Renshaw alignment; F-1 decided (branch `stage/s04-method-library`)

- **S4.13, the risk and covariance dependency inventory, accepted by the owner** (2026-10-28).
  - Scope: the inventory only. ADR-0027 stays PROPOSED, and the items handed forward stay open.
  - The corrected inventory was committed on 2026-10-24 (`0ae42a9`: corrections 1–21, the candidate kind MEASURE, finding F-11). That commit had no entry here.
- **Renshaw alignment and source corrections** (2026-10-26, `828e0e7`):
  - a SIG-1/R row for idiosyncratic momentum on RO-8;
  - cross-cutting rows for the construction (EQ-MAP-5 on RO-2) and the timing models;
  - findings F-12 and F-13;
  - the checker accepts REN-Dx;
  - evidence sweep: 119 markers checked, five misattributions corrected.
- **F-1 decided, option (a)** (2026-10-28, `22b384c`):
  - "demeaned" means each asset's excess return minus its own mean, centred on zero, with the cash rate not added back (D1 V0, D3);
  - μ-consuming methods declare their basis at S4.20;
  - dated notes on S412-D6, EQ-SCN-1 and R-3;
  - the return basis is proposed for ADR-0027 D5.
- **Bookkeeping:**
  - S4_PLAN C.2: S4.13 DONE; Option D notes on S4.16 and S4.18;
  - outline tracker (S4.12b, S4.13); RQ-14 note;
  - source inventory §24 (Wang, Chen & Wu 2025; Hecht 2014);
  - verification README;
  - HANDOFF (§3.1, §3.3, §5, §6 items 0, 10–13 and 15, §10, §11.3, §11.4, §11.11).

## 2026-10-25 (third) — Momentum and interface review decisions; combined interface reference; S8 UX lead (branch `stage/s04-method-library`)

- **Owner approvals (2026-10-25)** of the read-only momentum and interface review:
  - **P1:** `research/s4/S4_SCORING_PEER_METHODS.md` §9.1. The Sørensen REFERENCE rows are replaced by the four Renshaw factor rows. A trend-state (SIG-2) context column is added; the multifactor score is a labelled aggregation; the Sørensen 12–1 moves to the drill-down.
  - **P2:** rule T-9 (vocabulary: "Momentum" = cross-sectional factor; "Trend" = time-series state).
  - **P3:** T-1 clarified (multifactor score only as a labelled aggregation; no "strongest overall" banner). T-7 revised by the owner: red/green allowed for visual representation only, never stored, never an agent input and never a factor in the analysis.
  - **P4:** not needed. The owner states that Investwiser's FAQ previously confirmed EODHD; the S6 lead §4.2 is annotated as owner-confirmed.
  - **P5:** `facts/no_wrappers.yaml` gains `no.wrapper.ask.eligible_holdings@2`, with the claim wording corrected to listed shares of EEA-domiciled companies. Source passage re-read on 2026-10-25; v1 is kept, with a `superseded_by` link. The RQ-07 note is corrected.
  - **P6:** `research/s4/S4_ACCOUNTABILITY.md` §2. The security-sleeve review sits in the host class's AC/CMA mandate; no new agent.
  - **P7:** RQ-20. The 13-section CIO report is recorded as the candidate S14 template.
- **OB-2 amended:** the interface reference is a combined Investwiser / OpenBB Workspace reference. OpenBB Workspace covers the shell; Investwiser is UX inspiration for Market, Find Investments and Analysis, adapted and never copied; its AI assistant is disregarded. Recorded in the S6 lead §4.7, DR-11 (`S4_INPUTS_2026-10-07.md`) and RQ-10.
- **New:** `research/s8/S8_LEAD_UX_MARKET_FIND_ANALYSIS_2026-10-25.md` (DRAFT developer brief; names no product).
- **Updated:** HANDOFF (§3.1, §3.3, §5, §6 items 21–23, §10.6, §11.10); OPEN_QUESTIONS status line.
- **Deliberately unchanged (accepted at G3):** `S3_FINDINGS.md` line 48 and `facts/README.md` (HANDOFF §6 item 22).

## 2026-10-25 (later) — Renshaw et al. reference specification recorded (branch `stage/s04-method-library`)

- **Owner decisions REN-D1 … REN-D7** (2026-10-25): reference specification for the multifactor composite (construction only, own universe and data); Renshaw replaces the Sørensen definitions (Sørensen kept as display transform, reproduction oracle and standalone SIG-1); R-1 refined and EQ-MAP-5 registered (V0), EQ-MAP-3 the tested V1; factor momentum follows the source; timing models in the research lane in shadow mode, embargo mandatory; analyst revisions missing until a licensable dated source; EBIT/EV a cyclical-value test variant.
- **New:** `research/s4/S4_SCORING_RENSHAW_ANG.md`; `research/s4/verification/s4ren_multifactor_reference.py` (P-R1 … P-R8, PASS); EQ-MAP-5 in the equation register.
- **Annotated:** `S4_SIGNAL_PC_COMPATIBILITY.md` (R-1), `S4_SCORING_SORENSEN.md` (§0), `S4_SCORING_PEER_METHODS.md` (§9), S4_PLAN (amendment 21; amendment 17 note), OPEN_QUESTIONS (RQ-08, RQ-11, RQ-17, RQ-28, RQ-29, RQ-33, RQ-37).
- **Source inventory §23:** Eisfeldt, Kim & Papanikolaou (NBER WP 28056, downloaded with owner permission); Stewart 2009, Lev & Sougiannis 1996, Sloan 1996 located, for the owner to supply.
- Verification README (32 scripts); HANDOFF (§3.1, §3.3, §5, §6, §10.7, §11.9).

## 2026-10-25 — Corrections against Renshaw et al. (2026) and the iSTOXX methodology guide (branch `stage/s04-method-library`)

- **Owner decisions (2026-10-25):** Renshaw, Gu, Candar & Ang (2026) is the reference specification for the multifactor composite (construction only; FinSol's own universe and datasets; no replication of the paper's results); factor-momentum timing follows the source.
- **Corrected in place** (the earlier text rested on an owner-reported podcast remark):
  - RQ-28: cyclical value is book-to-price + earnings yield; the Shiller-type definition is removed (CAPE stays an asset-class input); enhanced value, momentum and quality signals stated from the source; the judgement that economic profit is weak as a value measure removed; positioning signals enter the reference momentum composite and stay separate descriptors;
  - RQ-31: source attribution and the reference transform (z against the parent universe, ±3 truncation, equal-weighted available signals, re-z);
  - RQ-32: source attribution; "enhanced and cyclical value are highly correlated" replaced by the source's evidence (active-return correlation 0.13; near-zero cross-exposures).
- **Recorded:** RQ-11 reference timing specification; S48-D6 annotated (factor-momentum V0 for composite-weight timing).
- **Source inventory §23:** the July paper, the August whitepaper and the methodology guide §118.
- HANDOFF: §3.1, §6 items 17–20, §11.9.

## 2026-10-19 — HANDOFF refreshed for hand-over (branch `stage/s04-method-library`)

- Stale entries corrected: last push date; the `2135803` commit hash (was "(latest)"); RQ-57 in the register range; S4_PLAN amendments 1–20; the S4.12 source issues, equations and oracle script in the file table and §10.7; DR-11 in §6 item 1.
- S4.12b carried through: TPA-R and the funding report in §4.6 and as a §10.8 rule; fit verdicts for the three TPA uploads in §7 (Cavaglia et al. FITS; Gilmore & Simonian and Elkamhi & Lee PARTIAL); S4.12 governing sources in §7; the TPA results (TB-1, TPA-2, distinctness) in §8. No decision changed. Pushed (owner authorisation).

## 2026-10-19 (S4.12b done) — Owner decision S412-D4; methodological review records (branch `stage/s04-method-library`)

- **S412-D4 = option (a)** (chosen as "B" in the discussion, where the options were restated as A framework and lens only, B A plus the TPA-R candidate, C a Gilmore & Simonian multi-objective candidate): TPA-R (V1) is the family-D candidate as specified in `S4_NON_TRADITIONAL.md` §9.4, and the funding report (β, α, AR against `POL.benchmark`, funding set stated) becomes a lens on every candidate card (S4.16). Formal admission at G4 (ADR-0025).
- **The three TPA papers** (owner uploads) read and recorded: Gilmore & Simonian 2025, Elkamhi & Lee 2025, Cavaglia, Han & Seshadri 2026 (`S4_NON_TRADITIONAL.md` §9.8; inventory §21). All treat TPA as a framework, and none gives a constrained weight rule. Cavaglia et al.'s single-candidate weight is T&B's one-asset case, now verified in `verification/s412b_tpa.py` (PASS, 453 cases). ANG's own use re-checked in both versions (one roster row, one sentence, no formulation or code; 6th of 21 in the vote, 2.7% of the ensemble). Gap memo §10 item 4 closed; ANG-15 and ANG-22 resolved.
- **Owner's methodological review (2026-10-19), recorded only where it adds to existing governance:**
  - RQ-08: no text-to-signal capability is built and none is prohibited; three revisit triggers.
  - RQ-28: cash-based operating profitability registered as a quality candidate.
  - RQ-30: within- and across-industry components registered as a comparison-universe candidate.
  - S4.15b T6 and T12: sources located (inventory §22, bibliographic records only).
  - The remaining proposals are covered by existing governance or held for a later stage, and are not recorded here.
- S4_PLAN C.2 (S4.12b DONE; S4.13 NEXT), outline, verification README, HANDOFF. Pushed with `e50fed5`, `11c6fd0` and `5e671fe` (owner authorisation).

## 2026-10-18 (S4.12b) — Total Portfolio Approach drafted (branch `stage/s04-method-library`)

- `S4_NON_TRADITIONAL.md` Part B. Treynor & Black 1973 read in full. ABD §III.C and App. C and AQR pp. 3–16 re-read. Gerard's course note read (secondary).
- **PC-D4 TPA-R (V1):**
  - reference = `POL.benchmark`;
  - ABD sum-to-one funding over the reference's assets, with betas from the authoritative Σ;
  - alphas from S9's μ;
  - max α′a within the Policy Statement active-risk budget and a total-risk constraint, long-only;
  - the unconstrained T&B/AQR form as the oracle.
- **Distinctness test passed:** max |Δw| 0.21–0.44 against B1, B1 with a TE budget, Roll and Anchored EPO at TE 3%.
- **Findings:**
  - TB-1: T&B's ratios are squared.
  - TPA-1: total risk is not additive under sum-to-one funding.
  - TPA-2: the funding set decides the alpha (absolute return 2.0% → 0.05% without a cash leg).
  - TPA-3: TPA-R = Roll + exposure neutrality.
  - TPA-4: = B1 only unconstrained, with cash funding and a factor-efficient reference.
- TPA gap memo (§10): Gilmore & Simonian 2025, Cavaglia et al. 2026 and Elkamhi & Lee 2025 are not in hand (optional).
- Register EQ-NT-4; `verification/s412b_tpa.py` (PASS); ANG-06/15/22 annotated; inventory §20. Decision **S412-D4 open**. S4_PLAN C.2, outline, README, HANDOFF. Not pushed.

## 2026-10-18 (S4.12a done) — Owner decisions S412-D1, D2, D3, D5, D6 (branch `stage/s04-method-library`)

- Owner accepted option (a) in each:
  - **S412-D1:** min-CVaR on demeaned scenarios, β = 0.95; R&U's mean–CVaR as V1. Accepted after the owner asked how (a) differs from (b).
  - **S412-D2:** relative compounded maximum drawdown in its convex form, γ = the Policy Statement limit, maximise expected return, α = 1; CUZ's LP as the oracle.
  - **S412-D3:** ERC-CVaR on demeaned scenario CVaR by the convex form; MCC a variant with a recorded seed or start set; modified CVaR not the default.
  - **S412-D5:** maximum Sortino ratio, MAR = the cash rate, exact target semivariance; family B, separate candidate.
  - **S412-D6:** scenario location rule (EQ-SCN-1). Demeaned for μ-free uses, centred on S9's μ for μ-consuming uses, never raw historical. The owner's question on historical means was answered: S9 is the only source of μ; an implicit sample mean adds estimation error and a horizon-set risk aversion.
- S4.9 annotated under S412-D6 (§2 item 3, R-3, D1 row). ANG-02, ANG-18, ANG-39 and ANG-40 resolved. Register note and EQ-SCN-1 updated. HANDOFF §10.8 gains the scenario-location rule.
- `S4_NON_TRADITIONAL.md` (REVIEWED, S4.12a DONE), S4_PLAN C.2 (S4.12b NEXT), outline, HANDOFF. Not pushed.

## 2026-10-18 (S4.12a) — Scenario and downside methods drafted (branch `stage/s04-method-library`)

- **S4_PLAN amendment 20:** S4.12 split into S4.12a (D1 CVaR, D2 drawdown, D3 tail-risk parity, B5 mean–downside) and S4.12b (D4 TPA), as agreed by the owner ("Yes to both").
- **New** `research/s4/S4_NON_TRADITIONAL.md` (DRAFT): method records for PC-D1, D2, D3 and B5.
  - **NT-1:** scenario methods are not location-free. Min-CVaR's gap to GMV grows with the horizon (1.9 to 14 pp from one month to five years), and BCP's contributions contain −w′μ. S4.9's "μ-free" holds only on demeaned scenarios.
  - **New decision S412-D6** (scenario location rule; Grinold *Advances* ch. 32 eq. 10 as EQ-SCN-1).
  - Normal limits verified: min-CVaR → GMV; ERC-CVaR → ERC; max Sortino → max Sharpe; mean–TSV frontier → MV frontier.
  - **CDD-3:** the relative compounded drawdown limit is convex. **CDD-1** quantified in both directions.
  - Decisions S412-D1, D2, D3, D5, D6 open.
- **Sources read in full:** Rockafellar & Uryasev 2000 (preprint); Sortino & van der Meer 1991 (scan, page images); Markowitz, Todd, Xu & Yamane 1993; *Advances* ch. 27 (Kahn & Stefek) and ch. 32 (Grinold). Also Cesarone et al. 2026 §1–§5 and Estrada 2008 method sections. CUZ and BCP re-checked. Inventory §19.
- **Register:** EQ-NT-1 … 3, EQ-DS-1, 2, EQ-SCN-1.
- **New** verification scripts (PASS):
  - `s412_cvar_ru.py`: R&U Tables 3–6 and the NT-1 profile.
  - `s412_drawdown_tail.py`: drawdown definitions, γ_min, CDD-3, BCP-1/3/4/5, historical ERC-CVaR, D3 × O2.
  - `s412_downside_b5.py`: fn. 3, A10, MTXY QP, Estrada, homogenised max Sortino, normal reductions, EQ-SPLIT-1 invariance.
- **Issues:** RU-1 (eq. 19 reading), RU-2 (continuity assumption; LP verified on discrete scenarios), RU-3 (Table 5 signs), SVDM-1 (Figure 4 arithmetic), KS-1 (√12 target conversion), BCP-4 (ERC-CVaR existence), BCP-5 (modified-CVaR accuracy), CDD-3, CES-1 (text vs table in Cesarone et al.). ANG-02, ANG-18, ANG-39 and ANG-40 annotated.
- S4.9 matrix: D3 × O2 tested → research lane (S49-D1).
- S4_PLAN C.2, outline, verification README, HANDOFF. Not pushed.

## 2026-10-18 — HANDOFF: developer guide (branch `stage/s04-method-library`)

- New HANDOFF §10 at the owner's request: building the engine from scratch. What is binding (ACCEPTED ADRs, STABLE documents) and what is design input; repository, branches and what stays outside; minimum reading path; the accepted architecture (layers, R1–R8, ANG pipeline, six kinds, configuration, facts, reproducibility); build order (S8a → G8a → foundation slice → SYNC-1 … SYNC-6 → gates); interface and data (OB-1, OB-2, DR-7, DR-8, accounts); Method Library status with records, equations, oracle scripts and decisions; cross-cutting rules; what not to build; open items and change control.
- §3.3 file table refreshed (S4.9 … S4.11 documents, register contents, verification folder, issues). Not pushed.

## 2026-10-18 (S4.11 done) — Owner decisions S411-D1 … D5 (branch `stage/s04-method-library`)

- Owner accepted S411-D1 … D5 as recommended: GMV long-only with Policy Statement bounds (unconstrained only where shorting is permitted); HRP V1 tree split in production, V0 as the reproduction oracle; MinCorr in production, MinCorr2 as a sensitivity variant; Policy Statement bounds for ERC, HRP and MinCorr by declared post-processing at S4.20, constrained variants as research-lane leads; typed failure records, no silent fallback.
- `S4_RISK_STRUCTURED.md` (DONE), S4_PLAN C.2 (S4.12 NEXT), outline, HANDOFF. Pushed with `9d4eddb` (owner authorisation).

## 2026-10-18 (S4.11) — Risk-structured methods drafted (branch `stage/s04-method-library`)

- **New** `research/s4/S4_RISK_STRUCTURED.md` (DRAFT): method records for PC-C1 GMV, C2 ERC, C3 HRP, C4 MDP, C5 MinCorr; verified relations (uncorrelated, constant-correlation, equal-volatility and two-asset cases; risk ordering) and the implied expected-return belief of each method; decisions S411-D1 … D5.
- Sources read in full: Clarke, de Silva & Thorley 2006 (scan) and 2011 (supporting), Choueifaty & Coignard 2008, Maillard–Roncalli–Teïletche (working version); Varadi et al.'s comparison section.
- **Register:** EQ-RS-1 … EQ-RS-5.
- **New** `verification/s411_risk_structured.py` (PASS): MRT §4.1 tables reproduced in full; C&C Examples 1–2; CdST 2011 single-index closed form = QP; HRP invariance (V1) and order dependence (V0); MinCorr worked example and degeneracy cases.
- **Issue MCA-4** (MinCorr undefined for N = 2 or constant correlations; MinCorr2 also for equal average correlations). S4_PLAN's S4.11 example equivalence annotated (MD = GMV when volatilities, not correlations, are equal); outline corrected.
- S4.9 matrix: C5 × O2 tested → research lane (S49-D1). S4_PLAN C.2, outline, verification README, HANDOFF. Not pushed.

## 2026-10-18 — RQ-18 discussion record (branch `stage/s04-method-library`)

- RQ-18 annotated at the owner's request: one target across accounts placed by asset location; cross-account rebalancing friction (ASK withdrawal and transfer rules); swing position; measurement at combined level; pre-tax allocation with tax-aware location as baseline; cash outside the ASK. Pushed with `2972c46`, `562e10d`, `3c27e0a` (owner authorisation).

## 2026-10-18 (S4.10 done) — Owner decisions S410-D1 … D6 (branch `stage/s04-method-library`)

- Owner accepted S410-D1 … D6 as recommended. S47-D3 closed: admissible anchors 1/N, 1/σ, market capitalisation (where data permit), `POL.benchmark` (when feasible); default `POL.benchmark` where declared and feasible, otherwise 1/σ; security sleeves by market capitalisation, otherwise 1/N.
- S410-D6 noted on EQ-SPLIT-1 (binds at G4 with B-46 and S49-D3): total-risk constraint inside benchmark-relative candidates; TE only as a constraint; IR with total risk and beta.
- Owner pushback on 60/40: an ASK plus an ordinary account (AF) can hold a combined 60/40 while the AF holds at least 40% of the wealth (household case, EQ-FEAS-1). Recorded on §10 of `S4_ANCHOR_BENCHMARK.md`.
- S4_PLAN C.2 (S4.10 DONE; S4.11 NEXT), outline, HANDOFF. Not pushed.

## 2026-10-18 (S4.10) — Anchors and benchmarks drafted (branch `stage/s04-method-library`)

- Owner reminded of S47-D3 first (anchor for PC-B7: 1/N, 1/σ, market capitalisation, `POL.benchmark`; the 60/40 question).
- **New** `research/s4/S4_ANCHOR_BENCHMARK.md` (DRAFT): six objects (anchor slot, anchor source, benchmark definition, benchmark weights and returns, comparison benchmark, simple control); anchor slots by method; anchor contract AC-1 … AC-7; feasibility (60/40 is not ASK-eligible: bond, high-yield and bond-ETF funds fall below the 80% share rule; household feasibility as a transportation problem); Roll 1992 and Jorion 2003 on tracking error; GRS benchmark efficiency; anchor candidates; roles of 60/40; decisions S410-D1 … D6.
- **Register:** EQ-ANC-1, EQ-FEAS-1, EQ-TEV-1, EQ-TEV-2, EQ-GRS-1.
- **New** `verification/s410_anchor_benchmark.py` (PASS): anchored EPO properties with four anchors; projections; LP = cut condition (300 cases); Roll eqs. (1)–(5), A.4–A.6; Jorion (B3)–(B6), (C6), (C17), Tables 1–3, Theorems 2a–2d; GRS identity, Exhibit 6, null-size simulation.
- **Sources §18:** Roll 1992, Jorion 2003 (owner uploads); Advances ch. 20 read. Issues ROLL-1 (sign slip in A-10), GKA-1 (N = 5 in the 2018 revision should be 4).
- RQ-09 annotated (owner remark on 60/40 in an ASK; registry fact). S4_PLAN C.2, outline, verification README, HANDOFF. Not pushed.

## 2026-10-18 (S4.9 done) — Owner decisions S49-D2 and S49-D5 (branch `stage/s04-method-library`)

- **S49-D2 (= S48-D3), option (a):** momentum sleeves follow R-7. Long-only sleeves (winners, positive-trend set, factor-ETF rotation) are tilts inside the host class (0 ≤ x ≤ e). Zero-investment long–short sleeves only where shorting is permitted, and then they may be units of their own (DGU dataset 7): new R-7a exception, verified (no net class exposure added; gross positions and beta by look-through). Risk by look-through of current holdings. Base case without sleeve-level scaling (EQ-SPLIT-1 only; tilt size x set at S11 within the Policy Statement's active-risk bounds). Constant volatility a registered variant (long–short as published; long-only on the tilt size, derived V1). DM's dynamic weight a timing model for S13c, point-in-time only. ETF sleeves need constituent holdings (S6/S11).
- **S49-D5, option (a):** signal-conditioned heuristics are composition rules for the V/V1 cells (no roster change), typed at S4.20, fixed per run and never agent-selectable, with duplicate detection at S4.16; research-lane constructions excluded.
- `S4_SIGNAL_PC_COMPATIBILITY.md` (status DONE), `S4_MOMENTUM.md` (S48-D3 closed; strategy-level scaling placed), register EQ-SIG-4, `verification/s49_double_counting_dcells.py` (B5 added; PASS), RQ-17 annotated, S4_PLAN C.2 (S4.9 DONE; S4.10 NEXT), outline, HANDOFF. Not pushed.

## 2026-10-18 (S4.9 reviewed) — Owner review: EPO correction, double counting (R-7), D cells tested, Grinold-based alpha mapping (branch `stage/s04-method-library`)

- **Owner decisions:** S49-D1 (V/V1 admissible; M once an S9d mapping is accepted; the seven tested-but-unsourced constructions to the **research lane**, ADR-0024 §1; C5 × O2 and D3 × O2 tested at S4.11/S4.12), S49-D3 (direction rules after the engine-level scaling; noted on EQ-SPLIT-1, binds at G4 with B-46), S49-D4 (register EQ-MAP-1 … 4; choose at S9d). S49-D2 and S49-D5 open.
- **`S4_SIGNAL_PC_COMPATIBILITY.md` revised (REVIEWED):**
  - EPO consumes expected returns (MVO with a shrunk mean and a shrunk covariance; PBL p. 127, eq. 18). The draft's "signal-native" wording was wrong and contradicted ADR-0024 §7. B6/B7 O4 cells V → M;
  - new §3a and rule **R-7** (no double counting): an overlapping sleeve is a tilt inside its host class or a zero-investment active sleeve (long-only 0 ≤ x ≤ e), never a unit beside it; sleeve risk by look-through of current holdings (the draft's "return history enters the risk model" corrected); one channel per signal unless the combined weight is explicit; look-through exposure reports. Data dependency: ETF constituent holdings (S6);
  - new §3b: D cells tested before any decision. A1 × O3, A4 × O2, A4 × O3 → V1 (sign × σ^(k−2) = EPO w = 1 with s ∝ σ^k sign). C1–C4 × O2, D1 × O2, B1 × O2 and signed ERC → R (research lane). C1/C2 × O3 reclassified ("sign × base" breaks correlation-aware methods). C5 × O2, D3 × O2 untested;
  - new §4a: transfer coefficient (diagnostic, EQ-TC-1) with a composition table;
  - R-1, R-2, R-3 bases extended; codes R and D redefined; §6, §7, §9, §10 updated.
- **Register:** EQ-MAP-1 (= Grinold's direction-only form), EQ-MAP-2 (k = 0 is the constant-IC member), **EQ-MAP-3 corrected** (ω = volatility of the return forecast; volatility step for vol-proportional raw forecasts such as momentum; several signals add; governing source Grinold & Kahn *Advances* ch. 3), **EQ-TC-1** added; S49-D3 note on EQ-SPLIT-1.
- **Verification:** `s49_signal_pc_compatibility.py` revised (alpha mapping with the volatility step); **new** `s49_double_counting_dcells.py` and `s49_alpha_sources.py` (Grinold 1994 exhibits and equations; *Advances* ch. 3; CdST 2002 Table 1 and reproduction; Gallego lecture). All PASS.
- **Sources (§17):** Grinold 1994, Clarke, de Silva & Thorley 2002, Grinold & Kahn *Advances in Active Portfolio Management*, Gallego lecture note (secondary; not the Grinold & Kahn book). Issues GRI-1, GRI-2, LEC-1 (rounding and terminology only).
- **OPEN_QUESTIONS:** RQ-28 (owner: "EP" = economic profit; E/P = earnings–price ratio), RQ-32 (combining signals; re-standardising fixed-weight composites), RQ-33 (mapping corrections).
- S4_PLAN C.2, outline, verification README, HANDOFF. **Pushed** with `e32458a`, `31d18c3`, `0f94d14`, `86c1ace` (owner authorisation 2026-10-18).

## 2026-10-15 (S4.9) — Signal × PC compatibility drafted (branch `stage/s04-method-library`)

- **New** `research/s4/S4_SIGNAL_PC_COMPATIBILITY.md` (DRAFT):
  - six objects (O1 evidence; O2 conditioned universe; O3 direction rule; O4 μ mapping; O5 sleeve; O6 tactical overlay);
  - a compatibility matrix for all 23 roster methods (V / V1 / M / D / —);
  - rules R-1 … R-6.
- **Findings:**
  - TSMOM is PC-A3 with a direction rule;
  - signal-conditioned heuristics are literature-supported compositions, not new methods (the §D.1 candidate, resolved);
  - DGU Table 2 supports 1/N across factor portfolios including UMD;
  - Michaud & Michaud ch. 12 grounds R-1 and R-2.
- **Specification issue found:** a direction rule must act after the engine-level scaling (EQ-SPLIT-1), or a risk-off state is re-levered (0.19 vs 0.69).
- **Register:** EQ-MAP-1 … 4 (registered for S9d, not accepted).
- **New** `verification/s49_signal_pc_compatibility.py` (PASS). RQ-33 annotated.
- Owner decisions S49-D1 … D5 open (S49-D2 = S48-D3).
- S4_PLAN C.2, outline, verification README, HANDOFF. Not pushed.

## 2026-10-15 (S4.8 done) — Owner decisions S48-D1 … D6; universe instruction (branch `stage/s04-method-library`)

- **Decided after discussion** (`S4_MOMENTUM.md` §5.1; draft options kept in §5.2):
  - **S48-D1:** both signals in every domain, with the skip by asset type (single stocks 12–1; index ETFs, futures, asset classes 12–0, 12–1 as sensitivity); sign vs magnitude as registered variants; the identity "magnitude TSMOM = XSMOM + common position"; cautions on single-stock TSMOM (always-long control) and on a minimum cross-section.
  - **S48-D2:** MOP EWMA as oracle; production σ from S10; daily or 2–5-day returns by microstructure; units, not frequencies, must match.
  - **S48-D4:** rank-based score; XSMOM serves long-only portfolios as a signal.
  - **S48-D5:** causal filters; grid values at S7.
  - **S48-D6:** residual momentum readings; factor momentum for long-only users as time-varying weights on the composite's factor blend or cross-sectional factor-ETF rotation, with time-series signals on long–short or active returns.
  - **S48-D3:** deferred to S4.9 (it matters only if momentum is held as a sleeve).
- Register EQ-SIG-1, 1F/2F, 2, 4 aligned with the decisions.
- **OPEN_QUESTIONS:** RQ-07 owner instruction (universe: Norwegian, US and global equities, ETFs; allocation unit both; ASK and PRIIPs constraints from the registry); RQ-32 correction (blend fractions are composite-score weights, not portfolio weights); RQ-11 and RQ-32 S48-D6 notes.
- S4_PLAN C.2: S4.8 DONE, S4.9 NEXT; outline tracker; HANDOFF. Not pushed.

## 2026-10-15 (S4.8) — Momentum signals drafted (branch `stage/s04-method-library`)

- **New** `research/s4/S4_MOMENTUM.md` (DRAFT):
  - construction records for SIG-1 XSMOM (JT 1993, AMP 2013, PBL eqs. 24–25, Sørensen) and SIG-2 TSMOM (MOP 2012, HOP 2017, PBL eq. 23);
  - variants per amendment 19: residual momentum (BHM 2011), factor momentum (G&K 2019; E&L NBER 2019), the trend-filter family (Bruder et al. 2011; Paleologo ch. 2: uniform MA = TSMOM, EWMA = Kalman local level, crossovers; two-sided smoothers research-only);
  - strategy-level scaling (B&SC constant volatility; DM dynamic, point-in-time form only);
  - lineage; ANG comparison; owner decisions S48-D1 … D6 with recommendations.
- **Register:** EQ-SIG-1, 1R, 1F/2F, 2, 2T, 3, 4, 5.
- **New verification** (both PASS):
  - `s48_momentum_constructions.py`: MOP eqs. (6)–(7) exact; JT eq. (3); centre of mass 60 d = half-life 41.9 d; BHM factor neutrality, 0.65 → −0.02; DM-1 gap 0.13%;
  - `s48_trend_filters.py`: the filter equivalences; HP and L1 look-ahead; Mann bound; drift-precision limit.
- **Issues:** ANG-23 annotated (constructions specified; uses open); new source issues HOP-1, DM-1, DM-2, BHM-1, GK-1, EL-1, EL-2, BRU-1, BRU-2; PBL-3.
- **Inventory:** governing momentum sources marked read with md5; §16 variants read.
- S4_PLAN C.2 (S4.8 DRAFTED), outline (tracker, decision points), verification README, HANDOFF. Not pushed.

## 2026-10-15 (later) — S4.8 scope accepted (amendment 19); discussion records on ten open questions (branch `stage/s04-method-library`)

- `2135803` pushed (owner authorisation).
- **S4_PLAN amendment 19 (owner decision):**
  - residual momentum, factor momentum and the trend-filter family (EWMA, Kalman, HP, moving-average crossovers; one-sided only for live signals) are S4.8 variants of SIG-1/SIG-2;
  - momentum gap (S9/S13), earnings momentum (S9c) and trends and cycles (S9a) are registered only.
  - §G S4.8 row, C.2, the outline and the tracker are updated; S4.8 in progress.
- **Discussion records (owner decision: record now)** in `research/OPEN_QUESTIONS.md`:
  - RQ-09: 60/40 benchmark;
  - RQ-11: factor-timing candidates, including the reversed dispersion → momentum sign;
  - RQ-14: shrinkage and conditional models compose; short-term volatility updating; losses; asynchronous closes;
  - RQ-15: unconstrained resampling = scaled MV (scratch);
  - RQ-16: no in-sample frontier debates;
  - RQ-28: per-factor measure menus and the positioning family;
  - RQ-31: multi-measure principle;
  - RQ-32: owner-reported 1/3–1/3–1/6–1/6 composite as a fixed-weight candidate;
  - RQ-33: α = IC·σ·score;
  - RQ-35: Kalman inside the trend family.
- HANDOFF: recommended order refreshed; resolved items moved.

## 2026-10-15 — Michaud patent family closed (S47-D7); Paleologo registered; S4.8 sources received; OpenBB decisions OB-1, OB-2 (branch `stage/s04-method-library`)

- **S47-D7 (owner decision):** the Michaud patent family no longer restricts the engine. US 6,003,018, 6,928,418, 7,412,414 and 7,624,060 have lapsed and the monitoring application US 2012/0116994 A1 is abandoned (Google Patents, 2026-10-15). Conditions: generic names, implementation from the published mathematics, components enter as candidates (resampled frontier; simulated sample length as a sensitivity-only parameter; need-to-trade probability for signal-driven target changes at S13b; percentile bands for display; resampling dispersion as a candidate "estimation robustness" measure). `S4_MVO_FAMILY.md` §5, §4 and §7–§8 annotated; ANG-49 and RQ-44 annotated.
- **Paleologo (2025), *The Elements of Quantitative Investing*, registered** (`S4_0_SOURCE_INVENTORY.md` §16). New source-issue section **PAL-1 … PAL-8** in `ANG_ISSUES_REGISTER.md`. The material ones:
  - PAL-1: the mean-reverting Kalman examples omit the time update; the correct filter is the GARCH(1,1) recursion;
  - PAL-6: the printed MSE volatility loss is not robust;
  - PAL-7: the half-life convention.
- **New** `verification/s48_kalman_ewma_paleologo.py` (PASS).
- **S4.8 supporting sources received** (7 of 8 requested; identity checked, not yet read): Ang 2023; Bruder et al. 2011; Huang 2021; Blitz, Huij & Martens 2011; Novy-Marx 2015; Gupta & Kelly 2019; Ehsani & Linnainmaa 2019 (the *JF* 2022 version is newer and requested). Levine & Pedersen 2016 is missing. Michaud & Michaud 2008 is now read in full. S4_PLAN C.2 and the outline are updated; the S4.8 scope proposal awaits the owner.
- **OpenBB (owner decisions):**
  - OB-1: OpenBB's Open Data Platform v5 (Apache-2.0; now `openbq-org/OpenBB`, OpenBQ steward) is admitted as a data-access layer; provider licences still govern.
  - OB-2: the OpenBB Workspace layout and design are the S8 interface reference.
  - Recorded in `research/s6/S6_LEAD_DATA_SOURCES_2026-10-08.md` §4.7; RQ-08 and RQ-10 annotated; DR-11 added (`S4_INPUTS_2026-10-07.md` §8).
- HANDOFF refreshed. Not pushed.

## 2026-10-08 — S4.7 done: S47-D2 parameters and S47-D6 decided; pushed (branch `stage/s04-method-library`)

- **S47-D2 parameters (owner confirmed):** EPO uses the authoritative risk model (θ = 0; 5% pre-shrink sensitivity-only); w chosen past-only on the grid {0, 0.01, 0.03, 0.10, 0.25, 0.50, 0.75, 0.90, 0.97, 0.99, 1}, with a switching margin pre-registered at S7.
- **S47-D6 (owner decision):** one engine-level risk target and leverage rule for every candidate:
  - return-based methods reach the target along their efficient frontier;
  - methods without expected returns are scaled (exposure = min(σ*/σ, L));
  - PC-A5 and methods with absolute risk limits handle the target internally;
  - the CIO ensemble is rescaled to the target.
- New register entry EQ-SPLIT-1; adaptation **B-46** in `S4_ANG_ADAPTATION.md` (binding by ADR at G4); PC-A5 record annotated; the S4.6 open item resolved.
- `S4_MVO_FAMILY.md` REVIEWED; S4_PLAN C.2 (S4.7 DONE, S4.8 NEXT); outline tracker; HANDOFF.
- Pushed together with `f28d116` and `f063e5a` (owner authorisation).

## 2026-10-08 — S4.7 owner decisions (part 1) (branch `stage/s04-method-library`)

- **Decided:** S47-D1 (BL 1992 convention), S47-D2 rule (endogenous w by PBL's past-only trailing-Sharpe rule), S47-D3 (anchor deferred to S4.10, with a reminder to the owner first), S47-D4 (G&I robust maximum Sharpe), S47-D5 (resampled frontier as recommended).
- **D-2 closed for PC-B4 as specified:** US 6,003,018 listed as "Expired – Lifetime" (anticipated expiration 2018-09-09, Google Patents); related rebalancing and derivative-overlay filings are outside B4; the forecast-confidence level is not adopted.
- **Owner note recorded:** both long-only and long/short portfolios are allowed according to user preferences and abilities; per-method consequences in `S4_MVO_FAMILY.md` §5 (gap: Michaud's long-short treatment, ch. 9, not yet read).
- **New** `verification/s47_epo_grid_design_study.py` (synthetic design study, not a ranking): grid size and 5% pre-shrink for the past-only w rule. Basis for the S47-D2 parameter recommendations (θ = 0 on the authoritative risk model; 11-point logit-spaced grid), awaiting owner confirmation.
- ANG-41, ANG-48, ANG-49 resolved; outline S4.10 row carries the S47-D3 reminder. S47-D6 open (explanation requested).

## 2026-10-08 — S4.7 mean–variance family drafted (branch `stage/s04-method-library`)

- **New** `research/s4/S4_MVO_FAMILY.md` (DRAFT): method records for PC-B1 maximum Sharpe, B2 Black–Litterman, B3 robust MV, B4 resampled frontier, B6 simple EPO and B7 anchored EPO; lineage (MVO → estimation error → shrinkage / Bayesian / robust / resampling); owner decisions S47-D1 … S47-D6.
- **Register:** EQ-MVO-3b, EQ-MVO-5, EQ-EPO-1 … 5, EQ-BL-1 … 3, EQ-ROB-1 … 2, EQ-REF-1.
- **New** `verification/s47_*.py` (5 scripts, PASS):
  - constrained maximum Sharpe (caps, group limit, tracking-error cone) as a convex problem = direct maximisation;
  - PBL EPO: eqs. (5)–(22) and Props. 1–3 (Black–Litterman, MVO, reverse MVO, ridge), Prop. 2 in both regimes;
  - BL 1992: limits, the full-confidence formula, the appendix misprint, τ cancellation when Ω ∝ τ;
  - Goldfarb–Iyengar: worst-case formulas against brute force, robust minimum variance and maximum Sharpe, 95% coverage of the regression-calibrated sets;
  - Michaud & Michaud: Tables 5.1 and 6.1 reproduced (MV exactly up to input rounding; RE within 0.7/1.6/3.0 pp at 500 replications), as a specification check under D-2.
- **Issues:** ANG-48 (robust MV unspecified; the ellipsoidal-mean variant equals EPO), ANG-49 (resampled-frontier parameters unspecified; patented); ANG-41 and ANG-47 annotated; source issues BL-2, MCH-1, PBL-1, PBL-2.
- **Updated:** S4_PLAN C.2 and §F, outline tracker, `S4_PC_SOURCE_MAP.md`, `verification/README.md`, HANDOFF. Not pushed.

## 2026-10-08 — S4.6 done: S46-D1 decided; RQ-57 on hold; pushed (branch `stage/s04-method-library`)

- **Owner decision S46-D1** (`S4_MVO_FOUNDATION.md` §5, now REVIEWED):
  - numéraire cash is the riskless asset;
  - the risk-free rate is the after-tax per-period rate on uninvested cash at the best liquid deposit available to the user, otherwise the broker's cash rate from the registry (0% inside an ASK), on the same tax and currency basis as risky returns;
  - cash location is an implementation decision (S13);
  - borrowing is at a separate rate and only if permitted (three-segment efficient set).
- Register EQ-MVO-3 annotated with the r_f definition; ANG-44 resolved for all families.
- **RQ-57 added, ON HOLD (owner):** household-level advice (restricted or subsidised savings such as BSU, debt repayment versus investing, bank product choice). To be revisited after the main objective; existing S1 context fields carry the decision-relevant effects meanwhile.
- **Carried to S4.7:** whether the cash/risky split is set by one engine-level rule or by each method.
- S4_PLAN C.2 (S4.6 DONE, S4.7 NEXT); outline tracker; HANDOFF. Pushed with `389eff4` (owner authorisation).

## 2026-10-08 — S4.6 mean–variance foundation drafted (branch `stage/s04-method-library`)

- **New** `research/s4/S4_MVO_FOUNDATION.md` (DRAFT): the problem in risk and utility form with native Policy Statement constraints; closed forms; the riskless asset (Tobin's separation, Sharpe's CML); GMV; long-only variants; estimation error; inputs, units and parameter authority; owner decision S46-D1.
- **Register** (`S4_EQUATION_REGISTER.md`): EQ-MVO-1 … EQ-MVO-4 with 2a (Markowitz critical lines), 3a (long-only maximum Sharpe), 4a (Jagannathan–Ma shrinkage), and EQ-MVO-E1 (condition-number amplification), E2 (Bayes–Stein).
- **New** `verification/s46_mvo_closed_forms.py` and `s46_estimation_error_jorion.py` (PASS):
  - closed forms = numerical solvers to 1e-6;
  - tangency = numerical maximum Sharpe; Tobin separation; the failure case r_f ≥ m_g;
  - long-only critical lines traced; Jagannathan–Ma verified through KKT and DGNU Proposition 1;
  - κ bound attained; with a cash row in Σ, GMV is 99.1% cash and κ rises from 16 to 1,811;
  - Jorion (1986) Table 1 statistics and Table 2 risk functions reproduced within the paper's Monte Carlo error.
- **ANG issues:** ANG-47 (maximum Sharpe cites Markowitz 1952, which has no riskless asset); ANG-44 extended to all families.
- `S4_RISK_MODEL_CHOICE.md`: the DGU row upgraded to VERIFIED-SOURCE; the Jagannathan–Ma row annotated (DGNU restatement; KKT derivation).
- **Updated:** S4_PLAN C.2 and §F, outline tracker, `verification/README.md`, HANDOFF. Not pushed.

## 2026-10-08 — S4.5 done: owner decisions recorded; CdST 2006 verified; pushed (branch `stage/s04-method-library`)

- **Owner decisions S45-D1 … S45-D4 accepted as recommended** (`S4_HEURISTICS.md` §4, now REVIEWED):
  - D1: PC-A5 = 1/σ scaling of the market-cap portfolio (equal weight as the declared fallback) to its own long-run volatility, capped at min(1, `POL.leverage`), with a cash residual;
  - D2: fixed exponents (A3 = ½, A4 = 1);
  - D3: capitalisation data requirements approved, source chosen at S6;
  - D4: heuristics on risky assets only.
- `S4_EQUATION_REGISTER.md` EQ-H-4: V1 marked decided; σ* reclassified to system-estimated (the draft said user-authorised, which conflicted with the accepted recommendation).
- ANG-14 and ANG-44 resolved; ANG-46 annotated.
- **Clarke, de Silva & Thorley (2006) received and verified:** title page, JPM Fall 2006, pp. 10–24. The scan lacks pp. 11 and 13, but the text runs on across both gaps, so no article content is missing. **All 22 governing PC sources are now in hand.**
- S4_PLAN C.2: S4.5 DONE, S4.6 NEXT; outline tracker; HANDOFF.
- Pushed together with `5aa0e36` and `e3e0acc` (owner authorisation).

## 2026-10-08 — S4.5 heuristic portfolios drafted (branch `stage/s04-method-library`)

- **New** `research/s4/S4_HEURISTICS.md` (DRAFT): method records for PC-A1 equal weight, A2 market cap, A3 inverse volatility, A4 inverse variance and A5 volatility targeting. Each record covers sources and pages, equations, inputs and risk objects, parameter authority, constraints, allocation domains, failure codes (provisional), invariants, verification and an agent-readable summary.
- **New** `research/s4/S4_EQUATION_REGISTER.md` (LIVING): canonical notation; EQ-H-1 … EQ-H-4 with sub-equations (EQ-H-1a/1b, 2a, 3a, 4a) and the shared turnover definition EQ-H-T.
- **New** `research/s4/verification/s45_*.py` (four scripts, all PASS; own code, synthetic data):
  - DGU Proposition 1: all 15 stated critical estimation windows reproduced (e.g. 270/534/1061 vs 270/530/1060 months); Monte Carlo confirmation of the expected-utility terms;
  - cap weights: zero turnover between issuance events; reverse optimisation (tangency = w_m when μ = λΣw_m);
  - Kirby–Ostdiek VT(η): limits, eq. (12) by numerical QP, the eq. (13) example, A3 = ERC iff correlations are equal, turnover with the cash leg; with a 0.5%-volatility cash asset A3/A4 put 80% / 98.5% in cash;
  - Moreira–Muir: ex-post c, the appraisal-ratio identity, no look-ahead; 1/σ scaling holds risk constant and 1/σ² does not.
- **ANG issues:** ANG-14 sharpened; new ANG-43 (Sharpe 1964 has no capitalisation rule), ANG-44 (cash inside the heuristic universe, H), ANG-45 ("dominate" overstates DGU), ANG-46 (overlapping equity classes double-count capitalisation). New cited-source section for Moreira & Muir: MM-1 (eq. 2 as printed is look-ahead), MM-2 (α swapped between Tables IV and V).
- **Owner decisions opened:** S45-D1 … S45-D4 (`S4_HEURISTICS.md` §4).
- **Fifth-round uploads recorded** (`S4_0_SOURCE_INVENTORY.md` §15; `S4_PC_SOURCE_MAP.md`): Goldfarb & Iyengar, Choueifaty & Coignard, Rockafellar & Uryasev (author version) and Treynor & Black are in hand, so 21 of 22 governing sources are now in hand. The file "Minimum-Variance Portfolio Composition" is Clarke, de Silva & Thorley **2011**, not the cited 2006 paper; it is kept as supporting and the 2006 paper is still needed (S4.11).
- **Updated:** `S4_METHODS_OUTLINE.md` (§0, §2, §3, §4, §5), S4_PLAN C.2 and §F, `verification/README.md`, HANDOFF. Not pushed.

## 2026-10-08 — S4.4 done; Section 2 outline (branch `stage/s04-method-library`)

- S4.4 marked **DONE** (owner confirmation).
- **New** `research/s4/S4_METHODS_OUTLINE.md` (LIVING), the orientation document for Section 2 (S4.5–S4.14):
  - where we are across the engine;
  - the nine-stage workflow every method step follows, and a method record template;
  - per-step plan: methods, sources and their status, equations, known issues, expected owner decisions, verification, deliverable, exit;
  - the owner decision points already visible, source acquisitions by step, and a tracker.
- Invariant I-7 annotated for HRP (`S4_GITHUB_IMPL_REVIEW.md`).
- **Updated:** S4_PLAN C.2 (S4.4 DONE; S4.5 NEXT), HANDOFF (four BI papers listed). Not pushed.

## 2026-10-08 — Six SSRN sources reviewed and reproduced (branch `stage/s04-method-library`)

- **New** `research/s4/S4_SOURCE_REVIEWS_2026-10-08.md`: identity, specification, verification and findings for He & Litterman, Idzorek, Spinu, López de Prado, Chekhlov–Uryasev–Zabarankin and Boudt–Carl–Peterson.
- **New** `research/s4/verification/s44_*.py` (six scripts, all PASS), all own code:
  - He & Litterman Tables 2, 4–8 and eq. 17 = eq. 13; Ω convention recovered (ω = τ·pΣp′);
  - Idzorek Tables 4, 6, 7, plus a closed-form confidence Ω replacing the numerical search;
  - Spinu Newton algorithm and the MRT volatility ordering;
  - López de Prado Exhibit 7 exactly, plus the finding that published HRP is order-dependent while a tree-split variant is invariant;
  - Chekhlov–Uryasev–Zabarankin CDD definitions = LP forms; drawdown LP exact, and an infeasible case;
  - Boudt–Carl–Peterson modified-CVaR Iq identity, Gaussian limit, Euler allocation, Prop. 15.
- **New ANG issues** ANG-39 (MCC vs ERC-CVaR), ANG-40 (drawdown definition vs the IPS limit), ANG-41 (BL conventions), ANG-42 (HRP order dependence and variant).
- **Correction:** `S4_GITHUB_IMPL_REVIEW.md` §7's "0.00 for a correct HRP" holds only in particular cases (annotated).
- **Updated:** `S4_PC_SOURCE_MAP.md` (rows, result, §8), `S4_0_SOURCE_INVENTORY.md` §14, `verification/README.md`, S4_PLAN C.2, HANDOFF. Not pushed.

## 2026-10-08 — S4.4 second round: all PC sources located; PC-C5 identity confirmed (branch `stage/s04-method-library`)

- **PC-B4:** Michaud & Michaud, *Efficient Asset Management* (2nd ed., OUP 2008; owner upload) governs the resampling procedure (ch. 6; App. A). The book's statement that the procedure is patented and exclusively licensed confirms the D-2 check before implementation.
- **PC-C5 (owner option 1):** identity confirmed. The owner's file is byte-identical to the mirror; its metadata lists the four authors with a creation date one day before the release post; its page count matches the authors' Scribd upload; and an own Python transcription of the co-author's R code reproduces the paper's worked example. Source issues MCA-1 (swapped example labels), MCA-2 (off-diagonal statistics), MCA-3 (rank direction); ANG-38 annotated. The owner's pasted backtest script was read for its design and not run.
- **Result:** all 22 roster methods SOURCE LOCATED. Remaining acquisitions: six SSRN items (owner download) and four paywalled items (BI).
- **Updated:** `S4_PC_SOURCE_MAP.md` (§1 rows, result, §2, new §7 with the check code), `ANG_ISSUES_REGISTER.md`, `S4_0_SOURCE_INVENTORY.md` §13, HANDOFF.

## 2026-10-08 — S4.4 updated after the owner's uploads and permitted downloads (branch `stage/s04-method-library`)

- **Kirby & Ostdiek** (owner upload; working version of 9 May 2010): ANG-13 resolved. Inverse volatility = VT(½), inverse variance = VT(1) in KO's volatility-timing family; KO test η ∈ {1, 2, 4} only, so ANG's 1/σ is in the family but outside KO's evidence.
- **Michaud 1989** (owner upload; published text copy) read in full: diagnoses error maximisation and non-uniqueness; **does not specify the resampled efficient frontier**. PC-B4's procedure source becomes Michaud & Michaud 2008 (*JOIM* 6(1)). `S4_RISK_MODEL_CHOICE.md` updated (Michaud now `VERIFIED-SOURCE`; p. 38 attributes error maximisation mainly to return errors). RQ-33 lead: the IC adjustment.
- **Maillard, Roncalli & Teïletche** working version (May 2009) downloaded from the author's site with owner permission. The six other permitted items are SSRN-only. SSRN refused scripted access and showed a security check that was not bypassed, so they are listed for manual download.
- **PC-C5:** the authors' release channels were found (release post, Scribd upload, spreadsheet, co-author R code with two variants). New issue ANG-38 (variant unspecified). Options for closing the identity gap are recorded.
- **Updated:** `S4_PC_SOURCE_MAP.md` (§1, §2, new §6), `ANG_ISSUES_REGISTER.md`, `S4_0_SOURCE_INVENTORY.md` §13, `OPEN_QUESTIONS.md` RQ-33, HANDOFF. Not pushed.

## 2026-10-08 — S4.4 PC source map drafted (branch `stage/s04-method-library`)

- **New** `research/s4/S4_PC_SOURCE_MAP.md` (DRAFT for owner review): governing primary, supporting sources and access route for every roster method.
  - 21 of 22 methods SOURCE LOCATED (10 with the governing primary in hand; 4 open working versions; 7 paywalled or book); PC-C5 minimum correlation is a documented gap (identity: third-party mirror only).
  - ANG-vs-source differences known before reading (ANG-02, -07, -10, -13, -14, -15, -16, -17, -18, -22, ABD-5); ANG-35 disposition recorded.
  - Acquisition plan ordered by step; nothing downloaded (D-4). A local BI course note on Treynor–Black-type sizing found and recorded as SECONDARY for PC-D4.
- **Updated:** S4_PLAN C.2; ANG issues register (ANG-35); HANDOFF. Not pushed.

## 2026-10-08 — S4.3 reviewed: owner confirms O-1 … O-4 (branch `stage/s04-method-library`)

- `S4_TAXONOMY.md` status REVIEWED: six kinds (Input added); Researcher typed as a role with roster numbering unchanged; new method-type ID prefixes assigned at their owning stages; specification objects stay in the repository without a separate registry.
- S4_PLAN C.2 and HANDOFF updated. Pushed together with the S4.3 draft commit.

## 2026-10-08 — S4.3 taxonomy drafted (branch `stage/s04-method-library`)

- **New** `research/s4/S4_TAXONOMY.md` (DRAFT for owner review; SYNC-2):
  - six kinds: Method, Artefact, Role, Control, Record, Input (Input added to the five-kind outline; owner confirmation O-1);
  - 18 method types (plugin categories; refining 06 §5 `method_type`), 17 artefact types, role types with mandate/skill/memory/instance specifications, 11 control types, 10 record types, 6 input types;
  - relations for the S4.22 dependency graph; method vs configuration vs parameter vs variant; identity and versioning rules; status ladders by kind;
  - inventory pass: every item has exactly one type. Findings F-1 … F-10, e.g. PC-E1 Researcher is a role (roster unchanged), "anchor" is a relation, decision states are Decision Record fields, two learning objects are role specifications.
- **Updated:** S4_PLAN C.2 (S4.3 DRAFTED); HANDOFF. Not pushed.

## 2026-10-08 — ADR-0027 D3 r3 (Option A); r2 and P-V1/P-V2 withdrawn; risk-model choice record (branch `stage/s04-method-library`)

- **Correction of the previous commit.** The owner had asked for an opinion on per-method risk estimation, not a change. D3 r2 (method-specific construction models plus a reference model) is withdrawn and recorded as such in ADR-0027's revision history.
- **ADR-0027 D3 r3 = Option A (owner decision, 2026-10-08; ADR still PROPOSED as a whole):**
  - one authoritative risk model per problem (universe × horizon × risk object) per run, used by every PC method on that problem, the CRO, limit checks, candidate cards, Portfolio Map and learning records;
  - estimator chosen by the risk role per problem on a pre-registered out-of-sample risk-accuracy test (S7 → S10), never per PC method and never on portfolio returns;
  - method-internal regularisation (EPO, Black–Litterman, resampling, robust sets) stays inside the methods;
  - PC agents never choose or test estimators; the CRO reports sensitivity to alternative estimators.
- **New** `research/s4/S4_RISK_MODEL_CHOICE.md` (owner question: how much the risk model matters; whether one is better; which; when):
  - literature (Michaud 1989; DeMiguel, Garlappi & Uppal 2009; Chopra & Ziemba 1993; Jagannathan & Ma 2003; Chan, Karceski & Lakonishok 1999; Ledoit & Wolf 2004, 2017; Ardia et al. 2017; PBL 2021; Patton 2011; Hansen, Lunde & Nason 2011), each with its verification status;
  - M-1 (synthetic): return-forecast errors dominate mean–variance losses; estimator choice matters greatly unconstrained (1,655 vs 674 bp/yr) and little long-only (≤ 2 bp/yr);
  - M-2: EPO-style regularisation inside the method beats swapping risk models unconstrained, and over-corrects under long-only caps;
  - candidates per problem; selection rule; stage map (original plan; no change).
- **Withdrawn:** P-V1, P-V2 and S4_PLAN §G.1 (the original plan already covers them).
- **Reconciled:** `S4_ANG_ADAPTATION.md` B-7, B-33, B-34, C-12, §4, §5; S4_PLAN C-12 and the S4.3, S4.13, S4.16 rows; decision register; RQ-14; `S4_ANG_BASELINE.md` §13.3; `S4_SCORING_PEER_METHODS.md` §9.6; HANDOFF.

## 2026-10-08 — S4.2 owner-review round: method-specific risk models, RMT by universe size, score table, verification timing (branch `stage/s04-method-library`)

- **ADR-0027 D3 revised (r2; still PROPOSED)** after the owner's question "should the risk estimation depend on the PC method?":
  - construction risk models are **method-specific** (declared per PC method in its contract; produced by the risk role as versioned artefacts);
  - **one common reference risk model per declared horizon per run** serves evaluation: CRO diagnostics, IPS/limit checks (binding), candidate cards, Portfolio Map (PM-1) and learning records. It is a reference-estimator control (ADR-0026 §4.1);
  - dual reporting on candidate cards (risk-model disagreement; sensitivity line);
  - AC-level risk outputs remain evidence; PSD projection kept;
  - title, alternatives, evidence, consequences and revisit triggers updated; revision history added.
- **RMT cleaning by universe size** (`S4_ANG_BASELINE.md` §13.3, Appendix C; synthetic, reproducible, seed 20261008):
  - harmful for 17 asset classes (genuine sub-edge eigenvalues destroyed);
  - best for 100–300 stocks;
  - neutral under long-only 10% caps.
  - Eligibility needs N, q_eff, constraint set and a spectrum diagnostic. No threshold set (S10, RQ-14).
- **Score table spec** (`S4_SCORING_PEER_METHODS.md` §9): separate columns for Sørensen value and momentum and the Greenblatt-type EY and ROC legs; AGG-EYROC only as a labelled aggregation variant; cell contract; null-reason codes NR-1 … NR-6; rules T-1 … T-8; one artefact for dashboard and agents.
- **Verification timing** (S4_PLAN §G.1): mathematical verification per method in S4.5–S4.24 on synthetic data; empirical selection of signals, moments and estimators in S7 → S9/S10/S11. Refinements P-V1 and P-V2 proposed, not applied.
- **Reconciled:** `S4_ANG_ADAPTATION.md` B-7, B-33, B-34, C-12, §4, §5; S4_PLAN C-12 and the S4.3, S4.13 and S4.16 rows; decision register; RQ-14, RQ-32; Sørensen record pointer; HANDOFF. Not pushed.

## 2026-10-08 — S4.2 adaptation map drafted; ADR-0027 proposed (branch `stage/s04-method-library`)

- **New** `research/s4/S4_ANG_ADAPTATION.md` (DRAFT for owner review):
  - every element of the S4.1 baseline classified U/G/A/D/N with reason, binding source and owning stage;
  - B-1 … B-23 retained from S4_PLAN §B; **B-24 … B-45 new**: autonomy via ADR-0017; anatomy and skills; non-equity CMAs; CMA units; one risk model; horizon field; heterogeneous PC inputs; candidate cards; dissent; runtime backtest diagnostics; registry evolution; extended learning objects; per-role promotion; data; determinism; security.
- **Conflicts:** C-7, C-8 resolved (superseded proposals). Proposed resolutions for C-5, C-6 and new C-11 … C-13 via ADR-0027. C-14 resolved by planning.
- **Issues:** ANG-01 … ANG-37 dispositioned. Developer-facing summary for SYNC-1.
- **New ADR-0027 (PROPOSED):**
  - D1: learning adopted as a core component under L-1 … L-7;
  - D2: no automatic culling; retirement by ADR; family-coverage floor;
  - D3: one authoritative risk model per declared horizon; AC-level risk outputs are evidence; PSD projection;
  - D4: runtime backtest diagnostics deterministic, protocol-defined, labelled in-sample, never admission evidence;
  - D5: declared currency, hedging, horizon and return convention; numéraire per RQ-07.
- **Updated:** decision register; S4_PLAN (§B superseded; C.2 status; C-5 … C-14); HANDOFF; CHANGELOG. Not pushed.

## 2026-10-08 — S4.1 settled: owner questions on scoring choice, learning, covariance, FMP/Finviz, external references (branch `stage/s04-method-library`)

- **Sørensen vs Greenblatt** (`S4_SCORING_PEER_METHODS.md` §8):
  - an empirical belief question, not a preference;
  - literature priors: Novy-Marx 2013; Gray & Carlisle; Nordic theses;
  - decision protocol D-1 … D-7 (spanning regressions, HAC IR difference, multiple testing);
  - power table: e.g. 60 years for ΔSR = 0.2 at ρ = 0.7;
  - recommendation: decompose and combine if indistinguishable.
- **Learning** (`S4_ANG_BASELINE.md` §13.1):
  - verified as an ANG pillar;
  - two loops (forecast learning; registry evolution);
  - PC-method evaluation intended but unspecified;
  - tension with correlated errors recorded as **ANG-37 (H)**, quantified by N_eff = N/(1+(N−1)ρ);
  - design rules L-1 … L-7.
- **Volatility and covariance** (§13.2):
  - three ANG risk inputs (ANG-33 extended);
  - estimator inventory extended (CCC-GARCH, EWMA, Higham nearest-correlation, constant correlation; candidates);
  - synthetic simulation (Appendix B, reproducible): the scaled-identity Ledoit–Wolf target is harmful for heterogeneous-volatility classes; long-only constraints regularise; estimator choice is method-dependent;
  - GARCH horizon derivation (3-year deviation share ≈ 0.07).
- **FMP and Finviz** (S6 lead §4.5b): FMP PARTIAL (per-user key; global only at Ultimate; Oslo unconfirmed; not PIT); Finviz DOES NOT FIT (US-only screener).
- **External references** (`S4_EXTERNAL_REVIEWS_2026-10-08.md`):
  - MongoDB agentic-portfolio demo: DOES NOT FIT (no optimiser, risk model or evaluation; LLM recommendations; S8 infrastructure patterns only);
  - Medium article: about a personal website, DOES NOT FIT.
- **Annotated:** RQ-08, RQ-14, RQ-22, RQ-37, RQ-56; S4.0 §6 inventory; ANG register (ANG-37; ANG-33); HANDOFF.

## 2026-10-08 — S4.1 ANG v2 baseline drafted (owner instruction; branch `stage/s04-method-library`)

- **New** `research/s4/S4_ANG_BASELINE.md` (DRAFT for owner review; canonical map, superseding S4_PLAN §A, which is kept as history). It is based on:
  - a full read of all 40 pages;
  - Exhibits 1, 2, 4 and 5 read from rendered images;
  - a lecture cross-check.
- **Contents:** scope; pipeline and stage table (inputs, code vs LLM, outputs, citations, unspecified items); order and information barriers; roster reconciliation (44, itemisation marked as inference); agent anatomy and skill inventory; CMA-judge rules; data and provenance; determinism and model governance; IPS governance and memo contents; stated limitations; illustrative-run facts.
- **Verified exhibit arithmetic:**
  - V-1: Borda total 273;
  - V-3: 40/60 min–max composite reproduced to ≤ 0.0011;
  - V-4: weight sums;
  - V-6: effective N = inverse HHI = 11.2 (resolves the ANG-11 definition);
  - V-7: judge within [min, max].
- **New issues** ANG-28 … ANG-36:
  - non-equity CMA methods;
  - "12 other asset classes";
  - Exhibit 1 vs text;
  - meta-agent PC metrics missing;
  - dissent reports;
  - **two volatility sources (H)**;
  - data provenance and PIT;
  - category counts;
  - review assignment.
- **Correction:** ANG Exh. A.1 names the data skill `apex-data-financial (fmp, finviz)`. The S6 lead (§1, F-1) and RQ-08 are corrected; the earlier "no vendor named" was wrong.
- S4_PLAN §C.2 status and header updated; HANDOFF updated. Nothing pushed.

## 2026-10-08 — Peer scoring methods reviewed (owner request; branch `stage/s04-method-library`)

- **New** `research/s4/S4_SCORING_PEER_METHODS.md` (DRAFT).
- **Investwiser scores** traced from its public front-end definitions:
  - Magic Formula = Greenblatt ROC + EY ranks;
  - O'Shaughnessy = VC2-type composite, but shareholder yield includes debt paydown (IW-1);
  - Quality = ROA, equity ratio, earnings stability;
  - Trend = 3 m, 6 m, 12-1;
  - all percentile ranks against all Nordic stocks.
  - Mislabel found: "Operating Profitability (Novy-Marx)" is actually GP/A (IW-2). Undisclosed rules: IW-3, IW-4.
- **Originals recorded:** Greenblatt and O'Shaughnessy (secondary until the books are obtained); quality primaries listed as candidate sources.
- **Seeking Alpha factor grades** (help-centre FAQ and symbol pages):
  - sector-relative A+–F grades on five factors;
  - overall rating with undisclosed weights optimised for prediction, plus disqualification caps;
  - estimates-dependent; US only.
- **One generic score contract** maps all methods.
  - G-1: rank-sum ≡ mean percentile.
  - G-2: z-then-combine vs rank-then-combine share only 27/50 top names (synthetic).
  - G-3: the missing-data rule is material.
- **Fit verdicts:** EY, ROC, VC-type and primary quality measures FIT as candidates. The Greenblatt composite and the sector-relative concept are PARTIAL. Seeking Alpha's overall rating and Investwiser's totals DO NOT FIT. Estimate-based metrics are DEFERRED.
- RQ-28 … RQ-32, the Sørensen record (§7) and HANDOFF annotated. Nothing adopted.

## 2026-10-08 — S6 data-source lead extended; step 1 complete (owner instruction; branch `stage/s04-method-library`)

- **Seeking Alpha** (§4.4), stated in its help centre:
  - fundamentals, estimates and analyst ratings from S&P Global Market Intelligence;
  - backtests from ClariFI (S&P);
  - prices from Quodd (formerly Xignite): Cboe BZX real-time, Nasdaq UTP delayed;
  - "You may not copy or redistribute".
- **Alpha Picks** is a rules-based, unaudited model portfolio. Its sector-relative quant grades and explicit buy/sell rules are recorded as peer references, not adopted.
- **S&P Global Market Intelligence** (§4.5):
  - Capital IQ Pro: enterprise; no public price; third-party estimates ≈$12–30k per user per year.
  - Capital IQ Financials: point-in-time; from 1985; 180,000+ companies.
  - Capital IQ Estimates **Snapshot**: point-in-time every 2 h since Aug 2016.
  - Kensho MCP connector for Claude.
  - Academic access via university and WRDS.
  - Not free; not suitable for a distributed engine.
- **Data lineage** (§4.6): primary sources for statements, estimates, prices, announcements, classification and FX, with free-access status. **ESEF filings via filings.xbrl.org** were verified: 958 Norwegian filings, public JSON-API, as-filed annual data.
- **Findings:** F-4 updated (PIT consensus exists only at vendor level); new F-8 (consumer platforms are resellers) and F-9 (a free primary route for Nordic fundamentals). Candidate stack and open checks extended.
- RQ-08 and HANDOFF updated. Step 1 of the 2026-10-08 plan is complete; the branch was pushed with owner authorisation.

## 2026-10-08 — S6 data-source lead recorded (owner instruction: step 1; branch `stage/s04-method-library`)

- **New** `research/s6/S6_LEAD_DATA_SOURCES_2026-10-08.md` (DRAFT; lead for S6, not a vendor decision). Contents:
  - what ANG, the lecture and the third-party code say about data: no vendor; FactSet only as a future extension in the third-party README;
  - data requirement map D-A … D-H;
  - a dated source and licence table;
  - findings F-1 … F-7, open S6 checks and a candidate stack (not adopted).
- **Vendor identification:**
  - **Simply Wall St = S&P Global Market Intelligence / Capital IQ** (stated in the help centre, data-sources page and terms; licence personal and non-commercial, no retransmission).
  - **Investwiser = EODHD** (inferred, high confidence), from fingerprints:
    - the translation key `unavailableEohd`;
    - `.INDX`, `.FOREX` and `EUFUND` symbology;
    - logo paths that resolve only on eodhd.com, including a stale ticker.
  - Investwiser also states Quartr (transcripts) and Oslo Børs/Nasdaq (announcements).
- **Norges Bank Datatorg verified:** a keyless test query succeeded; 24 dataflows; reuse with attribution.
- **EODHD disclaimer recorded:** non-exchange VWAP pricing, so research-grade.
- **DR-7 refined:** ISIN/FIGI identity; per-user credentials only in the local layer; licence class per source; provenance stamp; no cross-user sharing.
- **Annotated:** RQ-08, CB-19, S4_PLAN §I DR line and HANDOFF.

## 2026-10-08 — ADR-0026 accepted after the owner's check; branch pushed (owner option (a); branch `stage/s04-method-library`)

- **ADR-0026 ACCEPTED.** All quotations, pages and M-1 … M-4 were re-verified against the sources.
  - **Corrections:**
    - C-1: ANG p. 29;
    - C-2: ADR-0025 status;
    - C-3: Sharpe's alpha case, p. 231;
    - C-4: BCD's Tinbergen paraphrase;
    - C-5: ABD's term "adverse selection";
    - C-6: van Binsbergen–Brandt–Koijen cited in §4.1.
  - **Additions:**
    - S-1: ABD p. 66, rule-based automatic rebalancing;
    - S-2: ANG pp. 27–28 self-modification limits; skills, memory and prompts are not mandate fields;
    - S-3: post-cutoff evidence requirement for the value of discretion, plus the D8 detectability point;
    - S-4: BCD p. 20 on self-selected internal benchmarks.
  - An owner check record is appended to the ADR.
- **Annotations** (dated pointer notes; no rewriting):
  - 05 §2 layer 8: tactical judgement means deviation from w*;
  - 08 S13d: a function inventory, and evidence governed by use.
  - Conflicts C-9 and C-10 resolved in S4_PLAN §B.1.
- **Status lines updated:** decision register, S4_PLAN, S4_ACCOUNTABILITY (F20/F21 stay **candidates** for S4.20), S4_DOWNSTREAM_INVENTORY, S4.0 §10, README, HANDOFF (§3, §4.2, §6).
- **Branch pushed** to origin (owner authorisation; no PR). Developer visibility of SYNC-1 material follows; the binding rule is unchanged (only `ACCEPTED` ADRs and `STABLE` sections are built against).

## 2026-10-07 — Look-ahead contamination and agent-homogeneity literature; handoff refresh (owner approval of plan C; branch `stage/s04-method-library`)

- **New** `research/s4/S4_LIT_LOOKAHEAD_2026-10-07.md` (DRAFT), with paper-by-paper verdicts:
  - Henning et al. **v3** (PARTIAL; newest version, read online);
  - Liang 2026 (PARTIAL);
  - Gao, Jiang & Yan 2026 **v2** plus the authors' procedure file (FITS; read as data, never executed);
  - Didisheim, Fraschini & Somoza 2025 (FITS);
  - the 'Sentiment Analysis 2' upload is a duplicate of Glasserman & Lin.
- **Correction:** the bias-direction statement. Cutoff-based evidence shows inflated in-sample accuracy; 'unknown sign' is limited to named-vs-anonymised designs. Also corrected: S4_INPUTS §3.6 (index-level agents are the worst case for outcome recall). All numbers were re-checked against the texts; P3's 2023 mean LAP is 0.016.
- **New candidates:**
  - a clean-window learning rule (a model upgrade resets it);
  - diagnostics X-1 … X-5;
  - developer requirements DR-9 (model provenance) and DR-10 (log-probabilities or repeated sampling). Interface only; not accepted.
- **Pointers:**
  - RQ-10/22/26/55/56 annotated;
  - S4.0 §12 added and the G&L scope noted;
  - S4_PLAN amendment 18 and §I DR line.
- **HANDOFF refreshed:**
  - commits and decisions;
  - §4.6 scoring and new §4.7 contamination;
  - §6 open decisions, including the ADR-0026 check and its pending corrections C-1 … C-6;
  - sources; key results; tooling note.
- Nothing pushed.

## 2026-10-07 — Sørensen/Storebrand scoring recorded as the reference specification (owner instruction; branch `stage/s04-method-library`)

- **New** `research/s4/S4_SCORING_SORENSEN.md` (DRAFT).
  - Method from both source decks, with page references (re-read in full).
  - Verified properties P-1 … P-5 on synthetic data, with an inline script:
    - P-2: under a capped linear objective only the ordering of scores matters;
    - P-3: TE minimisation with a score-exposure target implies α ∝ score, so it needs an RQ-33 mapping;
    - P-4: one outlier moves the effective metric weights for every other name;
    - P-5: the loss-maker sign issue.
  - Open choices O-1 … O-10; V0 (exact) and V1 (corrected) proposed.
  - Placement: individual-security domain, S9c, R8.
  - Anchored EPO with a rank signal: PBL 2021 p. 133, eq. 21.
- Roster v0 = 23 (ANG v2 Exhibit 3 + PC-B6/B7) confirmed by the owner. No roster change.
- RQ-28/29/30/31/33 annotated. S4_PLAN amendment 17 and tracker entry added. HANDOFF §9 gains the `COURSE` path.
- No μ mapping, no master composite, no evaluation claim.

## 2026-10-07 — Owner decisions D-1 … D-4 applied; ADR-0025 accepted (branch `stage/s04-method-library`)

- **ADR-0025 ACCEPTED** (owner decision D-1). Admission is methodological; empirical evaluation (S7) is a separate axis; "production validated" waits for S15.
  - 06 §1 step (3), 06 §2 rule 4 and 02 §D are **annotated, not rewritten**.
  - ADR-0005's status line records the partial supersession, as 01 §3 allows.
  - Decision register updated; conflict C-4 marked resolved in S4_PLAN §B.1.
- **D-2:** the Michaud resampling IP check happens before PC-B4 is implemented; it does not block the specification.
- **D-3:** open SSRN or author working versions are accepted; the journal version governs.
- **D-4:** unchanged (per-item download permission). Two items were permitted on 2026-10-07.
- **CB-17 … CB-19:** the owner confirmed adoption at G4.
- **`.gitignore`:** `.Rhistory` added. The owner's untracked R history file is untouched.
- **ADR-0026 stays PROPOSED**, pending the owner's verification.

## 2026-10-07 — Combined working handoff (owner-approved; branch `stage/s04-method-library`)

- **New** `HANDOFF.md` (DRAFT, living): the single entry point. Contents: mandate, assistant rules (protocol; standing rules incl. newest-version, code-reuse and learning priority; security; tooling), repository state, architecture summary, stage status and recommended order, consolidated open owner decisions, sources at a glance, key quantitative results, local paths.
- It indexes the authoritative documents and never overrides them. It supersedes the two local handoff files in ENGINE_V1.
- README reading order updated.

## 2026-10-07 — Third-party implementation review (owner request; branch `stage/s04-method-library`)

- **New** `research/s4/S4_GITHUB_IMPL_REVIEW.md` (DRAFT). The chirindaopensource repository is not the authors' code: it implements arXiv v1 (Apr 2026), is MIT-licensed and was never executed.
- **Fidelity:** roster matches neither paper version; ≈ 8 distinct portfolios of 20; late-cycle vote weight contradicts the paper; CIO uses the top 5 only; no learning loop.
- **Verified defects:** HRP not permutation-invariant; clip-and-renormalise breaks the cap; "LW" is not Ledoit–Wolf; returns forward-filled; mixed-unit CMA candidates; inconsistent AdvDiv Sharpe floor; BL without views; review assignment self-assigns a single-member family; LLM-passed weights (R1); IPS soft targets treated as hard; broken tool bindings.
- **Kept:** per-component verdicts; IPS-constraint mathematics (the reverse-convex volatility floor; path-dependent drawdown); ERC explained (PC-C2); invariants I-1 … I-9; port-and-verify candidates (exact projection, CVaR LP, assignment, SCP, Borda/composite, ensembles, drift metrics, provenance).
- **Pointers:** RQ-15 and ANG-08 annotated; S4_PLAN amendment 16 and S4.23 row.
- No method adopted; nothing pushed.

## 2026-10-07 — Lecture and sandbox inputs; agentic learning first; correlated agent errors (owner approval of plan A; branch `stage/s04-method-library`)

- **New memo** `research/s4/S4_INPUTS_2026-10-07.md` (DRAFT):
  - authority and versions (paper v2 governs; lecture secondary; sandbox none);
  - lecture→FinSol conformance map, with a correction to the earlier review;
  - the analysis.md review and candidate skeleton v0;
  - learning as a first-class component (reference design, learning objects, capture from day one, signals and their power, promotion protocol, RQ-22 split);
  - correlated-agent-error research and mitigations M1–M8;
  - generalisable sandbox lessons with derivations D1–D10;
  - what is not transferred;
  - developer requirements DR-1 … DR-8 (interface only).
- **OPEN_QUESTIONS:**
  - RQ-55 (agent output stability and verifiability) and RQ-56 (correlated agent errors) added;
  - RQ-07/08/09/12/16/18/22/26/34/35/44/52/53 annotated;
  - CB-17 … CB-19 proposed for the next gate, with evidence from Nordnet's price list retrieved 2026-10-07.
- **ANG_ISSUES_REGISTER:** type LP; ANG-24 … ANG-27 added; ANG-01/06/09/12/16 annotated.
- **S4_PLAN:** amendment 15; S4.1/S4.3/S4.16/S4.17/S4.20 rows; §I developer list; G4 criterion 24 (learning readiness).
- **S4_ACCOUNTABILITY:** candidate fields F20 (verifiability) and F21 (learning signals).
- **S4_DOWNSTREAM_INVENTORY:** T5/T7/T9 notes; §4 fair-value-gap research lead; §5 candidate simulation conventions.
- **S4_0_SOURCE_INVENTORY:** §11 new sources.
- **README:** current position.
- No accepted document changed; no methodology adopted; nothing pushed.

## 2026-10-07 — ABD 2014 recorded; TPA task restated (owner approval of the five ABD edits and decision D-5; branch `stage/s04-method-library`)

- **Source:** Ang, Brandt & Denison (2014) recorded as AVAILABLE. The owner-supplied file was verified (163 pp., md5 da26aa3090d0; title, date and authors match ANG's reference list). The S4.0 inventory and acquisition checklist are updated: totals 33 confirmed / 38 located / 8 missing; download items 41.
- **Owner decision D-5:** AQR (2026) may substitute for ABD as the specification source for how TPA becomes weights, where more informative. ABD remains ANG's cited source for the concept.
- **`VERIFIED-DERIVATION`:** unconstrained AQR/Treynor–Black sizing equals the tangency portfolio under a factor-structured Σ (numerical check 1.6 × 10⁻¹⁴; SR² additivity). Hence a distinctness test is required for PC-D4.
- **ANG_ISSUES_REGISTER:** ANG-22 updated (ABD's TPA is a funding/benchmarking framework without a weight rule). New section with ABD-1 … ABD-5 (verified against the PDF).
- **S4_PLAN:** amendment 14; §D PC-D4 row; S4.12 restated (own TPA-family specification plus distinctness test; else MERGE/RELOCATE).
- **ADR-0026 (PROPOSED; pre-acceptance amendment):** ABD [SRC] citations added in §4.1 (independent, pre-set controls), §5.1 (rebalancing rule owned upstream) and §5.3 (implementation leeway; transfer to a small investor not established). No decision content changed.
- **OPEN_QUESTIONS:** RQ-52 candidate field "verification horizon". RQ-54 candidates: a not-rebalanced ladder rung, cost-of-constraints reporting, a replicable control in preference to an absolute target.
- No methodology adopted; nothing pushed.

## 2026-10-02 — S4 closure preparation: accountability layer and source closure (owner approval of T-0 … T-8; branch `stage/s04-method-library`)

- **ADR-0026 PROPOSED:** Agent Mandate and Decision Record objects (extends ADR-0023 §5); investment decision ≠ rebalancing determination ≠ implementation discretion ≠ execution; escalation; evidence rights; no container categories. Every statement is labelled [SRC] / [AD] / [GR] / [DEF]; embedded mathematical claims M-1 … M-4 are listed with their conditions. Annotates the reading of ADR-0012 §7, 05 §2 layer 8 and 08 S13d (no body edits). Final acceptance after the owner's mathematical/authority check.
- research/s4/S4_ACCOUNTABILITY.md (S4.2b draft): mandate schema; role taxonomy incl. extensions and services; mandate stubs; responsibility matrix v0; escalation; no-trade concepts (provisional); traceability chain and P0–P5 ladder (definitions only).
- research/s4/S4_DOWNSTREAM_INVENTORY.md (S4.15b draft, inventory only): families T1–T12. The ML trading specification is rejected as a system (owner D-D), with retained components relocated. The z-score rule is a research lead within T3, with family removal criteria declared in advance.
- S4.0 corrections:
  - the ABD 2014 URL was wrong (it served BCD 2022) in the inventory and checklist; corrected candidates listed, none fetched;
  - BCD 2022 and the owner-supplied papers registered with verified identities (§10; checklist Addendum A);
  - two supplied files misidentified (Jones & Wermers 2011; NBIM news page 2014);
  - AQR (2026) TPA paper read in full: it cannot replace ABD 2014 as ANG's cited source, but can serve as a conditional specification lead for a separately labelled TPA-family candidate (Addendum A.3).
- S4_PLAN.md:
  - amendments 11–13;
  - §E.1 source authority and §E.2 selectivity exit states;
  - B-15 updated; B-22/B-23 added; C-9/C-10 added;
  - role ladder with MANDATE STUB DEFINED;
  - S4.2b and S4.15b steps;
  - field additions in S4.3, S4.12, S4.16–S4.18, S4.20, S4.22;
  - SYNC-1/5 additions;
  - G4 criteria 19–23.
- OPEN_QUESTIONS: RQ-52, RQ-53, RQ-54 added; RQ-17 annotated (cross-layer evidence reuse must be traceable); RQ-35 reworded family-first.
- ANG_ISSUES_REGISTER: ANG-22 updated (TPA under-specified; ABD not obtained); ANG-23 added (technical signals under-specified).
- No methodology review, equation extraction or method ranking has begun. Nothing pushed.

## 2026-10-02 — S4 plan approved in principle; S4.0 completed (branch `stage/s04-method-library`)

- research/s4/S4_PLAN.md: S4 plan (ANG baseline) with owner decisions OD-1 … OD-7 and corrections 1–10.
- ADR-0023 ACCEPTED (ANG architectural baseline; role ≠ runtime; R2 preserved; Method ≠ Agent; extensible roster; adopted vs. illustrative; no ANG priors).
- ADR-0024 ACCEPTED (research lane; revision rules; parameter-authority classes; allocation domains; dual contracts; EPO hierarchy; verification area).
- ADR-0025 PROPOSED: OD-4 conflicts with accepted 06 §1(3) / 02 §D definitions of ADMISSIBLE; proposes separate admission and evaluation axes.
- S4.0 outputs: research/s4/S4_0_SOURCE_INVENTORY.md; research/s4/ANG_ISSUES_REGISTER.md (ANG-01 … ANG-22); research/s4/verification/README.md.
- 10_SCOPE_EXCLUSIONS: X-20 (UEPO/SEPO/DEPO), X-21 (ANG rankings/weights as priors), X-22 (LLM weight edits / opportunistic tuning).
- RQ-16 note; 08 S4 entry updated. No mathematical review or method ranking has begun.

## 2026-10-01 — Gate G3 closed

- Owner approved G3 with final amendments: ADR-0019 ACCEPTED; ADR-0020 and ADR-0021 retained; ADR-0022 ACCEPTED (parallel development track after G3; S18 = final handoff/completion).
- Registry v1 accepted: 82 records. The US-ETF interpretation record was removed; the PRIIPs conditional rule was reformulated narrowly; per-instrument attributes deferred to S6.
- Domain-specific jurisdiction support and operation-level support checks (ADR-0019 §10; architecture §9).
- RQ-49 capability gating approved in principle; deterministic user-selected rules not automatically recommendations.
- RQ-03/04/05/06/24/42 resolved; RQ-46 resolved for S3; RQ-45, RQ-49, RQ-51 open.
- Carried gating register CB-01 … CB-16 with gate entry rule (08 §3); carried invariants (unknown ≠ not_offered; domain-specific support; derived eligibility).
- 10_SCOPE_EXCLUSIONS.md established (E / I / D kinds).
- 08_ROADMAP: Track A / Track B diagram; S8 and S18 redefined.
- Fixtures FX3-27, FX3-28 added. S3 documents STABLE.

## 2026-10-01 — S3 G3 package revision 2 (owner corrections at G3 review; G3 not closed)

- **Wealth tax out of scope (ADR-0021, ACCEPTED, owner instruction):** 4 provisional wealth-tax records removed (never accepted, so no registry history affected); `TAX.wealth_tax_position` (S1 10.1) retired; jurisdiction-support domain removed (nine → eight); 00, 03, 08, RQ-03 amended. Total-wealth optimisation scope and outside wealth in risk capacity are unaffected.
- **ASK withholding credit corrected:** Skatte-ABC 2025/2026 A-10-5.4.1 states the credit rules may apply on a taxable withdrawal. The draft's "credit availability unknown" was wrong. Decomposed into seven records (applicability, timing, calculation, tracking, input-value interaction, carry-forward, broker information); unestablished mechanics remain unknown. ASK withdrawal and FX rules added from Skatte-ABC.
- **D3-07 revised:** field 1.7 not retired; inactive, not collected by default; never grants eligibility; never substitutes a broker test.
- **D3-08 revised:** no universal legal-review prerequisite; capability register (capability → evidence → unresolved issue → dependency/safeguard → enablement status); RQ-49 remains open beyond G3; A vs. B analysis recorded.
- **PRIIPs chain:** conditional rule (PRIIP without Norwegian KID → no retail sale) verified; "US ETFs unavailable" kept as interpretation; 5 regulation records added.
- **ESMA citations re-verified** against the PDF; disclaimer point corrected to ¶64–65; ¶16, ¶25, ¶38, ¶40–41, ¶81 added.
- **Unverified EU application dates** (MiFID II, PRIIPs) set to null (U7c).
- **eToro inactivity fee:** second attempt; unresolved; both records kept.
- **Unknown ≠ unsupported:** broker layer `offered · not_offered · unknown`; 3 hidden unknowns split into own records; Nordnet API reopening expressed as verified absence.
- Unresolved items classified A/B/C (no class C). Meaning of registry acceptance stated in ADR-0019, architecture, facts README, and package.
- Fixtures FX3-23 … FX3-26 added; FX3-02/05/06/13/18 revised.
- research/PROJECT_STATUS_2026-10-01.md: S0–S18 status review.

## 2026-10-01 — S3 package prepared for G3 (branch `stage/s03-external-facts`)

- **Consistency correction (D3-a):** 08_ROADMAP previously described G3 as approving the user's account choice. G3 approves the external-fact registries only; no user's account configuration is a gate decision.
- **D3-b:** ADR-0020 ACCEPTED (owner instruction). All pension saving and products are out of scope. 00, 03, and the S1 spec (`INV.outside_assets`) updated.
- **D3-c, D3-d** recorded: logical record contract (YAML provisional); instrument-type level only.
- research/S3_REGISTRY_ARCHITECTURE.md: record contract, point-in-time semantics, uncertainty, admissibility layers, W1–W9, instrument-type schema, RegRule/BrokerImplementation, re-check policy, jurisdiction process, option sources, comparison specification.
- research/S3_FINDINGS.md and facts/*.yaml: registry v1 (72 records, verified 2026-10-01) for Norway tax and wrappers, US→NO withholding, EEA/NO regulation, Nordnet, eToro.
- research/S3_SYNTHETIC_FIXTURES.md: FX3-01 … FX3-22.
- research/S3_G3_PACKAGE.md: findings (A), proposed decisions D3-01 … D3-13 (B), gaps (C).
- ADR-0019 PROPOSED. 02 and 03 annotated (not rewritten). RQ-03/04/05/06/24/42/45/46/49 at gate; RQ-49 reframed; RQ-51 added.

## 2026-10-01 — Gate G2 closed

- Owner approved G2 with amendments; ADR-0015 … ADR-0018 ACCEPTED; S2 documents STABLE.
- D2-01: units/basis/period preserved through derivations.
- D2-04: structured finding-record architecture (ConflictRecord, TradeOffRecord, GoalRoutingRecord, FeasibilityFinding); T1 not resolved in S2; unattainable goals stay visible without modifying the goal.
- D2-06: `supports_ordered_alternatives` metadata with semantic requirements; no closed whitelist; per-field enablement by later stages.
- D2-07: eight grants are the S2 logical representation, refinable by S8/S13; invariant analytical ≠ decision ≠ execution authority.
- D2-09: model parameters scoped to formulation/units/calibration context; never portable investor attributes.
- D2-10: disagreements preserved and exposed; capacity-based hard constraints deferred to S11 (not restricted to informational).
- Fixtures: FX2-03 amended; FX2-17 … FX2-20 added.
- RQ-02 (02b/c), RQ-23, RQ-41 (governance), RQ-47 (policy), RQ-48 (mechanism) resolved. RQ-49 clarified as research only. RQ-02d/RQ-50 note the calibration-vs-selection distinction.
- Research memo accepted with its verification limitations preserved (Pedroni et al., Levy & Markowitz caveats retained).

## 2026-10-01 — S2 package prepared for G2 (branch `stage/s02-configuration-machinery`)

- research/S2_CONFIGURATION_MACHINERY.md: O1 logical schema (immutable versions; typed values with unit/basis/period), O2 methodology-neutral constraint representation, O3 resolution algorithm with invariants, O4 interaction taxonomy and ordered alternatives, O5 dependency graph with incremental recomputation, O6 authority model, O7 calibration interface, O10 schema evolution, option-set governance.
- research/S2_RISK_PREFERENCE_RESEARCH.md: risk ontology; theory of risk-aversion parameters; elicitation evidence and practice; claims tagged TH/EM/IP/AI with source-verification levels.
- research/S2_SYNTHETIC_FIXTURES.md: FX2-01 … FX2-16.
- research/S2_G2_DECISIONS.md: proposed decisions D2-01 … D2-14, separated from findings.
- ADR-0015 … ADR-0018 PROPOSED. RQ-02 (02b/c), RQ-23, RQ-41, RQ-47, RQ-48 at gate; RQ-49 (regulatory status of distribution) and RQ-50 (elicitation validation) added.

## 2026-10-01 — Gate G1 closed

- Owner approved G1: ADR-0014 ACCEPTED; S1_INPUT_SPECIFICATION and S1_SYNTHETIC_FIXTURES STABLE; interaction model, resolution, propagation, fixtures, S1/S2 separation, RQ-43 … RQ-47.
- G1 clarification made explicit: the precedence facts/feasibility → methodology → preferences decides implementability only. Declared values are never rewritten or substituted (ADR-0014 §5, spec §7.1, 07 §8). RQ-48 added (declared ordered alternatives, S2).
- FX-18 added: valid declared preference preserved while methodologically inadmissible (no existing fixture tested this exactly; FX-17 has no user selection, FX-05 is data/universe ineligibility). FX-03 states declared retention explicitly.
- RQ-01 RESOLVED. PROPOSED markers removed from 00, 06, 07.

## 2026-10-01 — S1 refocused on the reusable input specification

- S1 deliverable changed from collecting a personal profile to the reusable Investor Profile & Policy Statement input specification: research/S1_INPUT_SPECIFICATION.md (data classes A–E, field-specification schema, capability vs. activation, value origins, field inventory incl. new rebalancing configuration group, interaction model, Declared → Effective resolution, change propagation, extensibility) and research/S1_SYNTHETIC_FIXTURES.md (17 edge-case fixtures with stub facts and methods).
- ADR-0014 amended (still PROPOSED for G1): data classes, Portfolio State separation, runtime-configuration status of user inputs, capability vs. activation, value origins, parameter authority, portability.
- 06 §5: method contracts gain `required_profile_fields` and parameter authority (proposed, ADR-0014).
- Roadmap: S1/S2 split by layer; S13b note on rebalancing configuration and the drift vs. signal distinction.
- RQ-01 at gate; RQ-18 note; RQ-43 … RQ-47 added.
- S1_QUESTIONNAIRE marked SUPERSEDED (kept as candidate-inventory history).
- No personal data is committed. The owner's Section 1 answers remain local development data only.

## 2026-10-01 — S1 started (branch `stage/s01-investor-context`)

- ADR-0014 (PROPOSED, for G1): reusable engine with a private local user layer; declared vs. effective Policy Statement with conflict records; field metadata; raw preferences preserved with derivation records; privacy boundary; unsupported-jurisdiction rule.
- D-S1-1 resolved by the owner: personal data stays local and git-ignored. `.gitignore` excludes `/local/`.
- research/S1_QUESTIONNAIRE.md (renamed from S1_INVESTOR_INPUTS.md): public template with nature (F/P/R), interface type, need, and later use per question.
- Amended: 00 scope and roles; 07 §8 (proposed); 08 S1, S2, S8; RQ-01 updated; RQ-39 … RQ-42 added.
- Purpose limitation added to ADR-0014 (§8): every personal field declares its decision purpose, exhaustive permitted consumers, and necessity; fields without a purpose are not collected; no silent cross-purpose use. Reflected in RQ-40, RQ-41, 07 §8, and the questionnaire (Necessity and Purpose → permitted consumers columns). Question 1.4 reworded to consumption and liability currencies.

## 2026-10-01 — Gate G0 closed

- Owner accepted ADR-0002, ADR-0003, ADR-0012, ADR-0013 (status lines updated;
  bodies unchanged). All S0 ADRs 0001–0013 now ACCEPTED.
- PROPOSED markers removed from 05 §4, 06 §5, 07 §4, 08 (sections now binding).
- Added research/REF-01_self-driving-portfolio.md: knowledge base of the
  source-of-record version (21 Sep 2026), verified exhibit arithmetic, an
  April-vs-September version-difference table, and version-independent
  arguments from the legacy April-draft review, re-tagged and assigned to RQs.
  The legacy review itself was not moved (it describes the April 1 draft and
  assesses it against superseded ENGINE_V1); it remains untouched locally.

## 2026-10-01 — S0 amendment: signal & scoring research pre-registration (branch `stage/s0-governance`)

Basis: owner-supplied Asness, Moskowitz & Pedersen (2013); Sørensen,
*Constructing value and momentum scores* (2026); Sørensen/Storebrand,
*Factor Investing* (2025); a 5-day z-score mean-reversion description.
No scoring model implemented; no methodological question resolved.

Added:
- ADR-0012 (PROPOSED): descriptor taxonomy, deterministic scoring component, score ≠ belief, rule R8, typed eligibility contracts, S9 restructure.
- ADR-0013 (PROPOSED): clarification of ADR-0009's enforcement test (declared comparison universe).
- RQ-27 … RQ-38; RQ-13 marked refined.

Amended (additions only, marked PROPOSED):
- 05 §4 (scoring placement, R8).
- 06 §5 (typed contracts and signal/tactical fields).
- 07 §4 (known-gap note).
- 08 (S7, S8, S9 restructure, S11, S12, S13d, gates G9–G12).
- Decision register.
- v2 README current position.

No accepted ADR body changed.

## 2026-10-01 — S0: Charter & decision governance (branch `stage/s0-governance`)

Created:
- Index, charter, source-of-truth & Git workflow, evidence & status taxonomy,
  facts-registry policy, reproducibility standard, deterministic-vs-agent
  principles, model-eligibility governance, Policy Statement governance,
  roadmap v2, legacy-superseded record.
- Decision register; ADR template; ADR-0001 … ADR-0011
  (9 ACCEPTED on explicit owner instruction/approval; ADR-0002 and ADR-0003 PROPOSED).
- Open research questions RQ-01 … RQ-26, including RQ-02 (risk preference).
- Empty facts directory.

Changed outside `notes/v2/`:
- Repository-root `README.md`: pointer to v2 and legacy notice.
  Legacy specification files left untouched.

Pending (owner action):
- Gate G0 review: accept/reject ADR-0002, ADR-0003; approve merge to `main`; tag `gate-G0`.
- Decide whether the stage-1 reference-paper knowledge base
  (`ENGINE_V1/notes/agentic-saa/self-driving-portfolio-review.md`, local)
  is added under `research/` after review.

# ADR-0030 — Research lane: terminal states DECLINED and WITHDRAWN

- **Status:** ACCEPTED
- **Date proposed:** 2026-10-29 · **Date decided:** 2026-10-30
- **Decided by:** Owner (repository audit, Section 5, decision C-13, option (a), 2026-10-29); text accepted by the owner on 2026-10-30 after review revisions R3–R8 · **Gate:** — (owner decision; reviewed at G4) · **Stage:** S4
- **Supersedes:** none · **Extends:** ADR-0024 §1 (research-candidate lane)
- **Resolves:** audit finding C-13; supports S4_PLAN G4 criterion 9
- **Spec commit / tag:** acceptance commit on `stage/s04-method-library` (see CHANGELOG 2026-10-30); gate tag at G4

## Context
- ADR-0024 §1 defines the lane `DISCOVERED → RESEARCH CANDIDATE → SPECIFIED → VERIFIED → ADMISSIBILITY REVIEW → ADMITTED`. No state records a candidate that fails or is withdrawn.
- S4_TAXONOMY §9: a variant "counts as a separate trial for multiple-testing control (S7; RQ-37)". Failed trials must be countable too.
- ADR-0025 §2 lists the admission criteria a candidate can fail.
- Removal after admission is already governed: `RETIRED` by ADR (02 §D).
- S4_PLAN G4 criterion 9: "Researcher and Adversarial Diversifier contracts, with the governed candidate lane."
- S4_TAXONOMY §11 lists the lane as a Method status ladder, without exits.
- No existing text covers exits from the lane (repository search, 2026-10-29).

## Decision
1. **Two terminal states**, reachable from any state before `ADMITTED`:
   - `DECLINED`: the admissibility review, or the owner, ends the candidate. A reason code is required.
   - `WITHDRAWN`: the proposer or the owner ends the candidate before a review outcome. A one-line reason is recorded.

   A candidate that fails a step before review (for example, reproduction) goes to the admissibility review with the failure recorded, or the owner declines it.
2. **Initial reason codes for `DECLINED`**, following ADR-0025 §2 and existing rules:
   - `NO_PRIMARY_SOURCE`, `NOT_SPECIFIABLE`, `NOT_DETERMINISTIC`, `NOT_REPRODUCIBLE` (ADR-0025 §2);
   - `NOT_DISTINCT` (a change inside an existing method's declared space is a configuration, parameter or variant, not a new method: S4_TAXONOMY §9; distinctness is tested at admission: S47-D6 consequences in `S4_MVO_FAMILY.md`, ADR-0025);
   - `OUT_OF_SCOPE` (10_SCOPE_EXCLUSIONS; the mandate);
   - `IP_BLOCKED` (an IP check such as D-2 under S47-D5);
   - `INPUTS_UNAVAILABLE` (no admissible data source, S6).

   The code list belongs to the candidate-record schema (S4.20) and is extended there.
3. **Records are append-only.** A declined or withdrawn candidate keeps its record, its reason and the logs of any experimental runs it made (permitted by ADR-0024 §1), so that S7 can count every trial.
4. **Re-entry.** A declined or withdrawn candidate may return only as a new candidate version (S4_TAXONOMY §10), which counts as a new trial (S4_TAXONOMY §9; RQ-37).
5. **Waiting is not a state.** A candidate that is waiting, for example for source data needed to reach `VERIFIED`, stays in its current state with an open item. A failed step is not waiting (decision 1).
6. **Word choice** (tested under ADR-0029 decision 1):
   - `DECLINED` is used nowhere else as a status (case-insensitive search, 2026-10-30); the verb appears only in its ordinary sense (e.g. a user declining a question, S2 fixture FX2-12).
   - `withdrawn` already appears: as a `legal_status` value for commercial facts (ADR-0019 decision 2) and for proposals withdrawn by their proposer (HANDOFF §11.1; ADR-0027 r2). Each use marks an item ended by whoever issued it, the sense here, so the lane state passes.
   - `REJECTED` is avoided. Under 02 §B only the owner moves a decision to `REJECTED`, whereas an admissibility review may decline a candidate, so the word would carry a different meaning.

## Alternatives considered
| Option | For | Against |
|---|---|---|
| **`DECLINED` and `WITHDRAWN` (this ADR)** | Records who ended the candidate and why; complete trial counts | Two states and a code list to maintain |
| One `CLOSED` state with reason codes | Simpler | Loses who ended it (review or proposer) |
| No states; failures logged in the candidate record only | No ADR | Criterion 9 remains arguable; failures are not countable for S7 |
| Reuse `REJECTED` | Familiar word | Different meaning: 02 §B reserves it to the owner, while a review may decline a candidate (ADR-0029 decision 1) |

## Evidence
- `VERIFIED-SOURCE` (repository, 2026-10-29 and 2026-10-30): ADR-0019 decision 2 (`legal_status`); ADR-0024 §1; ADR-0025 §2; `S4_TAXONOMY.md` §9 (method and variant rows), §10 and §11; S47-D6 consequences (`S4_MVO_FAMILY.md`); 02 §B and §D; HANDOFF §11.1; S4_PLAN G4 criterion 9; the case-insensitive word search (2026-10-30).
- `INFERENCE`: without terminal states, failed candidates leave no countable record, so a multiple-testing correction at S7 would understate the number of trials. Premises: S4_TAXONOMY §9 (`VERIFIED-SOURCE`); the S7 design is `OPEN` (RQ-37).

## Consequences
- ADR-0024 §1's lane is read with these exits; ADR-0024's body is unchanged.
- S4.14 (the Researcher contract) and S4.20 (the candidate-record schema) carry the states and codes; S4.21 applies them.
- S4_TAXONOMY §11: a dated note on the Method row names the exits (added at acceptance).
- Decision register: a row for this ADR.

## Revisit trigger
S7's multiple-testing design (RQ-37) needs more about failed trials than these records hold, or a declined candidate's reason fits no code.

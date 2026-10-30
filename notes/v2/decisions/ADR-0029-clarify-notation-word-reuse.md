# ADR-0029 — Clarify ADR-0028 decision 4: a notation may not reuse a word of 02's vocabularies with a different meaning

- **Status:** ACCEPTED
- **Date proposed:** 2026-10-29 · **Date decided:** 2026-10-30
- **Decided by:** Owner (repository audit, Section 5, decision C-18, option (a), 2026-10-29); text accepted by the owner on 2026-10-30 after review revisions R1–R2 · **Gate:** — (owner decision; reviewed at G4) · **Stage:** S4
- **Supersedes:** none · **Clarifies:** ADR-0028 decision 4 (its last clause)
- **Resolves:** none (audit finding C-18)
- **Spec commit / tag:** acceptance commit on `stage/s04-method-library` (see CHANGELOG 2026-10-30); gate tag at G4

## Context
- ADR-0028 decision 4 ends: "No marker or status notation may reuse a word of 02's vocabularies."
- 02 itself reuses words across its vocabularies, each in one consistent sense: `OPEN` ("not yet settled") in §A (evidence), §C (research questions) and §E (facts); `ASSUMED` and `LEGACY-UNVERIFIED` in §A and §E. The senses are not identical: §C's `OPEN` is the first state of a lifecycle and so narrower than §A's (an `IN-RESEARCH` question is still unknown in §A's sense). Read literally, the clause forbids what 02 does.
- The research lane of ADR-0024 §1 (accepted 2026-10-02) has the state `VERIFIED`, which is also a fact status (§E). ADR-0024 does not define the state. Read literally, ADR-0028 would make an accepted ADR non-compliant without saying so.
- What the S4.13 rename removed was a word used with a *different* meaning. `[established: …]` meant "fixed by a decision, record or derivation", whereas §A's `ESTABLISHED` is a standard textbook result whose citation has been checked. 02's preamble names this conflation from the legacy material.
- The clause was drafted too broadly: before acceptance it was not checked against 02's own reuse or against ADR-0024 §1 (audit self-correction, 2026-10-29).
- Precedent: ADR-0013 clarifies ADR-0009 without superseding it.

## Decision
1. ADR-0028 decision 4's last clause is read as: **no marker or status notation may reuse a word of 02's vocabularies with a different meaning.** A reuse passes if a reader who takes the word in its 02 sense draws no false conclusion about the status of the object it marks. 02's own reuse passes: `OPEN` means "not yet settled" in §A, §C and §E.
2. The S4.13 rename stands: both old markers failed the test. Read in §A's sense, `[established: …]` would present an item fixed by a decision as a checked textbook result; read in §D's sense, `[provisional: …]` would present a requirement taken from a PROPOSED decision as a method status (contract thresholds not yet set).
3. The research-lane state `VERIFIED` (ADR-0024 §1) is compatible and is not renamed. ADR-0024 does not define the state. It is read here as "the candidate's implementation has a verified reproduction", from its place in the lane (after `SPECIFIED`, before `ADMISSIBILITY REVIEW`) and from ADR-0025 §2's admission criterion "verified reproduction of the implementation" (`INFERENCE`). Read in §E's sense (checked against an authoritative reference), it leads to no false conclusion. The candidate-record schema (S4.20) fixes the state's entry condition.
4. 02's separate rule is unchanged: a tag of one vocabulary is never applied to another kind of object. A new notation is checked against 02 §A–§E for meaning and object type before use.

## Alternatives considered
| Option | For | Against |
|---|---|---|
| **Clarify by ADR (this ADR)** | ADR-0028 stays intact; matches 02's own design; ADR-0013 precedent | One more ADR |
| Fold the clarification into ADR-0030 (research-lane exits) | One ADR fewer | Mixes two subjects in one decision |
| Keep the strict clause and rename the lane state `VERIFIED` by an ADR superseding part of ADR-0024 | Literal consistency | Churn across S4 documents; 02's own reuse still contradicts the clause |

## Evidence
- `VERIFIED-SOURCE` (repository, 2026-10-29 and 2026-10-30): 02 §A, §C, §D, §E and its preamble; ADR-0024 §1; ADR-0025 §2; ADR-0028 decision 4 and Context; `S4_RISK_DEPENDENCIES.md` §1.1 legend; ADR-0013.
- `INFERENCE`: §C's `OPEN` is narrower than §A's. Premise: 02 §C lifecycle (`VERIFIED-SOURCE`).
- `INFERENCE`: decision 3's reading of the lane state `VERIFIED`. Premises: the lane sequence in ADR-0024 §1 and the admission criterion in ADR-0025 §2 (both `VERIFIED-SOURCE`).

## Consequences
- 02 §A: the ADR-0028 annotation's notation bullet is read per decision 1 (an annotation line is added).
- Decision register: a row for this ADR; the ADR-0028 row notes the clarification.
- S4.20: the candidate-record schema states the entry condition of `VERIFIED`.
- No document or state is renamed.

## Revisit trigger
A notation to which the test in decision 1 cannot be applied without an owner ruling.

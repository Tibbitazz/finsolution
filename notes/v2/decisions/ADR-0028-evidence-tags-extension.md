# ADR-0028 — Evidence tags: VERIFIED-SECONDARY and INFERENCE added; three working labels retired; S4.13 status markers renamed

- **Status:** ACCEPTED
- **Date proposed:** 2026-10-29 · **Date decided:** 2026-10-29
- **Decided by:** Owner (repository audit, Section 1, decision C-04, 2026-10-29: (i) option a2, add two tags and map three labels; (ii) rename the S4.13 markers; (iii) the handoff claim-label rule points to 02 §A; decision 7: option (a)); text accepted as written after the owner's review, 2026-10-29 · **Gate:** — (owner decision; reviewed at G4) · **Stage:** S4
- **Supersedes (in part):** ADR-0003, for the `OPEN` accompaniment in 02 §A (decision 7) · **Extends:** ADR-0003 (evidence tags, 02 §A)
- **Resolves:** none (audit finding C-04)
- **Spec commit / tag:** acceptance commit on `stage/s04-method-library` (see CHANGELOG 2026-10-29); gate tag at G4

## Context
- 02 §A (STABLE; ADR-0003) defines eight evidence tags. 02's preamble: "A tag from one vocabulary is never used for another."
- S4 work used labels outside 02 §A, from two lists: HANDOFF §2.2 "Claim labels" and S4_PLAN §E.1 (amendment 12). Lines using them at `0bd9bd5` (2026-10-29): `VERIFIED-SECONDARY` 41, `INFERENCE` 23, `UNVERIFIED` 15, `HYPOTHESIS` 4, `VERIFIED-REPO` 2. `main` (`dcce874`) uses none of them.
- Under 01 §2 the STABLE 02 governs. The handoff is a DRAFT index that never overrides the documents it points to (README).
- ADR-0003's revisit trigger is "If a status cannot be expressed in the vocabulary." Two of the labels carry meanings that no 02 §A tag expresses:
  - a claim known only from a secondary account. `ESTABLISHED` requires a checked citation, and `VERIFIED-SOURCE` requires the source itself;
  - a claim reasoned from tagged premises, neither checked against a source nor derived formally.
- The other three labels duplicate existing meanings: `VERIFIED-REPO` is `VERIFIED-SOURCE` with the repository as the source; `HYPOTHESIS` is `ASSUMED` or `OPEN`; `UNVERIFIED` is `OPEN` or a candidate source (02 citation rule).
- The S4.13 inventory's markers `[established: <basis>]` ("Fixed by an accepted ADR …, an owner decision …") and `[provisional: <basis>]` reuse words of 02 §A (`ESTABLISHED`) and §D (`PROVISIONAL`) with different meanings. The established marker means *fixed by a decision, record or derivation*: a binding status, written with the word 02 reserves for a checked textbook result. That is the kind of conflation 02's preamble cites from the legacy material (`[CONFIRMED]` meant decided, not verified).
- Precedent: ADR-0019 extended ADR-0003's fact-status vocabulary (E).

## Decision
1. **Two evidence tags are added to 02 §A** (by annotation):

   | Tag | Meaning | Must accompany it |
   |---|---|---|
   | `VERIFIED-SECONDARY` | Known only from a secondary account (another author's description, or an abstract) of a source not read in full here | The secondary citation, the original's citation, what was read, date |
   | `INFERENCE` | Reasoned from tagged premises; not checked against a source or derived formally | Each premise, with its tag |

2. **Use limits.**
   - `VERIFIED-SECONDARY` never supports a decision on its own. It may motivate work, flag a lead or corroborate other evidence. (03 §1 is stricter for registry facts: there, secondary sources are leads only.)
   - `INFERENCE` may support a decision only as far as each of its premises may. A premise tagged `OPEN` or `LEGACY-UNVERIFIED`, or a `VERIFIED-SECONDARY` premise standing alone, bars it; an `ASSUMED` premise makes the conclusion conditional on that assumption.
   - A formal proof of the reasoning step makes that step `VERIFIED-DERIVATION`; the conclusion still rests on its premises.
3. **Retired labels and their mapping.** Each existing use is re-tagged individually, not by text replacement:
   - `VERIFIED-REPO` → `VERIFIED-SOURCE`, citing path and commit (the repository is the authoritative source for its own decisions, 01 §2), or "(code read)" for third-party code;
   - `HYPOTHESIS` → `ASSUMED` (why it is plausible; what would falsify it) when used as a working assumption, otherwise `OPEN`;
   - `UNVERIFIED` → a labelled candidate source when it concerns a reference (02 citation rule), otherwise `OPEN`.
4. **S4.13 status markers renamed.**
   - `[established: …]` → `[settled: …]` and `[provisional: …]` → `[contingent: …]`; the Binding values are renamed likewise. `[unresolved → …]` and `[object: …]` are unchanged. Meanings are unchanged.
   - These markers are the inventory's binding-status notation, not evidence tags.
   - No marker or status notation may reuse a word of 02's vocabularies. "fixed" (an ADR-0024 §3 parameter-authority class) and `pending` (an S1 per-field outcome, `S1_INPUT_SPECIFICATION.md`) were rejected for this reason.
5. **Claim-label lists point to 02 §A.** HANDOFF §2.2 is replaced by a pointer; S4_PLAN §E.1 gets a dated note and keeps its list as history.
6. **Scope.**
   - The 64 existing `VERIFIED-SECONDARY` and `INFERENCE` lines are checked against the "Must accompany it" column in the G4 evidence sweep. Records written after acceptance comply when written.
   - Dated text (CHANGELOG entries, dated sections and notes) keeps the words in use at the time.
7. **`OPEN` accompaniment (owner decision 7, option (a), 2026-10-29).** `OPEN` is accompanied by an RQ-id, **or by the stage or open item that will settle it**. This matches the owner-accepted S4.13 marker `[unresolved → <stage or RQ>]`.
   - Found while implementing: of the six retired-label uses that were unknowns (five `UNVERIFIED`, one `HYPOTHESIS`), two have an RQ (RQ-35; RQ-08 through O-5) and four only a stage (S6 three times; S8 once).

## Alternatives considered
| Option | For | Against |
|---|---|---|
| Adopt all seven handoff labels | Matches the handoff rule as written | Three duplicate existing tags; synonyms bring back the ambiguity 02 exists to prevent |
| **Add two, map three (this ADR)** | Adds only meanings no existing tag expresses | Changes the owner's handoff rule; 21 lines re-tagged by hand |
| No ADR; re-tag everything onto the existing eight | No governance change | `VERIFIED-SECONDARY` has no faithful target; information lost on 41 lines |
| `OPEN` for unknowns without an RQ: a new RQ for each, or plain words with no tag (decision 7 options b, c) | No change to `OPEN`; or no tag needed | Six minor RQs add noise to the register; untagged unknowns lose the routing that 02 exists to enforce |
| Declare the S4.13 markers a sixth vocabulary instead of renaming | No edits to an accepted inventory | Keeps a word of 02 §A meaning something else, against 02's preamble |

## Evidence
- `VERIFIED-SOURCE` (repository, 2026-10-29):
  - 02 preamble and §A; ADR-0003 revisit trigger; ADR-0019 header ("Extends: ADR-0003 (fact-status vocabulary E)");
  - HANDOFF §2.2; S4_PLAN §E.1; 03 §1 (secondary sources are leads only);
  - `S4_RISK_DEPENDENCIES.md` §1.1 legend; ADR-0024 §3; S1 per-field outcomes; ADR-0005 status line (precedent for "superseded in part");
  - label and marker counts by `git grep` at `0bd9bd5` and `dcce874`.
- `VERIFIED-DERIVATION`: the rename keeps every binding. After mapping old marker names to new, `verification/s413_risk_dependencies.py` gives the same output as before the rename (Binding: 7 settled, 34 unresolved), except one count: decision IDs found elsewhere, 31 → 32, because the inventory now cites ADR-0028 (run 2026-10-29). All 32 S4 verification scripts pass.

## Consequences
- 02 annotated: status line and §A. Decision register: a row for this ADR. On acceptance, ADR-0003's status line and register row record "Superseded in part by ADR-0028" (01 §4 allows status-line changes; precedent ADR-0005 and ADR-0025).
- HANDOFF §2.2 replaced by a pointer; S4_PLAN §E.1 dated note.
- Re-tagged: `ANG_ISSUES_REGISTER.md`, `S4_0_SOURCE_INVENTORY.md`, `S4_INPUTS_2026-10-07.md`, `S4_MVO_FAMILY.md`, `S4_GITHUB_IMPL_REVIEW.md` (legend), `research/s6/S6_LEAD_DATA_SOURCES_2026-10-08.md`; and, under decision 7, `S4_SCORING_PEER_METHODS.md` (1), `S4_DOWNSTREAM_INVENTORY.md` (1) and the S6 lead (4 more).
- `S4_RISK_DEPENDENCIES.md` (§1.1 and live tables) and its checker renamed. The checker now rejects a leftover `[established: …]` or `[provisional: …]` marker in a table cell.
- No developer-facing change beyond the checker.

## Revisit trigger
A claim status that 02 §A, as extended, cannot express; or evidence that `VERIFIED-SECONDARY` is being used to support decisions on its own.

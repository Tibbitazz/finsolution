# 02 — Evidence and Status Taxonomy

**Document status:** STABLE (S0) · **Decision basis:** ADR-0003 · **Annotated by:** ADR-0025 (2026-10-07; §D); ADR-0028 (2026-10-29; §A); ADR-0029 (2026-10-30; §A)

## Why separate vocabularies

The legacy material used one tag set for different things — `[CONFIRMED]`
meant "decided", not "verified", so methods were tagged confirmed without the
out-of-sample evidence its own principles required. v2 uses **five separate
vocabularies**, one per object type. A tag from one vocabulary is never used
for another.

## A. Evidence tags — for claims

| Tag | Meaning | Must accompany it |
|---|---|---|
| `VERIFIED-SOURCE` | Checked against a primary/authoritative source in this project | Citation (with page/section/equation or URL), date checked |
| `VERIFIED-DERIVATION` | Proven or computed mathematically, reproducibly | The derivation or the script, inline or linked |
| `VERIFIED-EMPIRICAL` | Shown on data under the pre-registered evaluation protocol | Run manifest ID, protocol version |
| `ESTABLISHED` | Standard textbook result, not re-derived here | A citation that has itself been checked (`VERIFIED-SOURCE` on the reference) before the claim is used in a decision |
| `CONTESTED` | Credible sources disagree | Both sides, cited |
| `ASSUMED` | Working assumption, not tested | Why it is plausible; what would falsify it |
| `OPEN` | Unknown | Assigned research question (RQ-id) |
| `LEGACY-UNVERIFIED` | Appeared in legacy material; not re-verified in v2 | Treated as `OPEN`; never used as an input |

> **Annotation (ADR-0028, ACCEPTED 2026-10-29).** Two evidence tags are added to the table above:
>
> | Tag | Meaning | Must accompany it |
> |---|---|---|
> | `VERIFIED-SECONDARY` | Known only from a secondary account (another author's description, or an abstract) of a source not read in full here | The secondary citation, the original's citation, what was read, date |
> | `INFERENCE` | Reasoned from tagged premises; not checked against a source or derived formally | Each premise, with its tag |
>
> - `VERIFIED-SECONDARY` never supports a decision on its own; it may motivate work, flag a lead or corroborate other evidence (03 §1 is stricter for registry facts: leads only).
> - `INFERENCE` may support a decision only as far as each premise may: an `OPEN` or `LEGACY-UNVERIFIED` premise, or a lone `VERIFIED-SECONDARY` one, bars it; an `ASSUMED` premise makes the conclusion conditional. A formal proof of the step makes the step `VERIFIED-DERIVATION`; the conclusion still rests on its premises.
> - `OPEN` is accompanied by an RQ-id, or by the stage or open item that will settle it (as the S4.13 marker `[unresolved → <stage or RQ>]`).
> - Retired working labels: `VERIFIED-REPO` → `VERIFIED-SOURCE` (path and commit, or "code read"); `HYPOTHESIS` → `ASSUMED` or `OPEN`; `UNVERIFIED` → a labelled candidate source (references) or `OPEN`.
> - Status markers and other notations never reuse a word of these vocabularies (the S4.13 markers are `[settled: …]`, `[contingent: …]`, `[unresolved → …]`).
>
> **Annotation (ADR-0029, ACCEPTED 2026-10-30).** The last bullet above is read as: no notation reuses a word of these vocabularies *with a different meaning*. A reuse passes if a reader who takes the word in its sense here draws no false conclusion about the status of the object it marks. 02's own reuse of `OPEN` and `ASSUMED` passes; so does the research-lane state `VERIFIED` (ADR-0024 §1).

**Citation rule.** A reference may be cited as support only if its existence
and the cited content have been checked. Unchecked references may be listed as
*candidate sources* and must be labelled so.

**Significance rule.** Statistical significance, economic significance, and
causal interpretation are reported separately and never inferred from one
another.

## B. Decision status — for ADRs

`PROPOSED` → `ACCEPTED` → (`SUPERSEDED` | `DEPRECATED`); or `PROPOSED` → `REJECTED`.
Only the owner moves a decision to `ACCEPTED` or `REJECTED`.

## C. Research-question status — for RQs

`OPEN` → `IN-RESEARCH` → `AT-GATE` → `RESOLVED` (links the ADR) | `DEFERRED` (with reason and revisit trigger).

## D. Method lifecycle — for methods in the Method Library

| Status | Meaning |
|---|---|
| `REGISTERED` | In the library with an eligibility contract |
| `PROVISIONAL` | One or more contract thresholds not yet established; may enter empirical evaluation only |
| `INFEASIBLE` / `INELIGIBLE` | Excluded **for a given problem context** (context-specific, recomputed point-in-time) |
| `ELIGIBLE` | Passes feasibility and eligibility for the context |
| `ADMISSIBLE` | Passed empirical evaluation against the control under the protocol |
| `PRODUCTION` | Admissible and enabled by an accepted ADR |
| `RETIRED` | Removed by ADR; history retained |

> **Annotation (ADR-0025, ACCEPTED 2026-10-07).** The `ADMISSIBLE` and `PRODUCTION` rows above are superseded and kept as history.
> - **`ADMISSIBLE`** = methodologically admitted for its declared role. The criteria are in ADR-0025 §2; admission is granted at G4 or later, by ADR or library manifest.
> - **`PRODUCTION`** = admitted, deliberable in context, and enabled by an accepted ADR. Its empirical-evaluation status is displayed alongside.
> - **Empirical evaluation status** is a separate axis: `UNEVALUATED` → `EVALUATED (protocol vN)`, under the S7 protocol. It is not a lifecycle step.
> - **"Production validated"** is reserved for the integrated system after S15.
>
> The `PROVISIONAL` row is read the same way: "may enter empirical evaluation only" means the S7 axis. A PROVISIONAL method is still not deliberable.

## E. Fact status — for registry facts

`VERIFIED` · `LEGACY-UNVERIFIED` · `ASSUMED` · `OPEN` · `EXPIRED` (past `reverify_by`).
See [03](03_FACTS_REGISTRY_POLICY.md).
*Extension (ADR-0019, accepted at G3):* separate `legal_status` and
`verification_status` axes with a mapping from this vocabulary; see
[ADR-0019](decisions/ADR-0019-external-fact-registry.md).

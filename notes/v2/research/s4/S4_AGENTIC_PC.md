# S4.14 Agentic PC roles: Researcher (PC-E1) and Adversarial Diversifier (PC-E2)

**Document status:** REVIEWED · *[2026-12-06]* **S4.14 DONE: accepted by the owner 2026-12-06 (S414-OD-17)** (a specification with a reduced verification: nothing is admitted, CERTIFIED or ready for implementation; no test of record has run; the lane is not SPECIFIED; the open choices go to the destinations listed in §4 and 7.5) · **Section 6 decided by the owner, 2026-11-16 … 22 (S414-D1 … D16; S414-OD-1 … OD-14; follow-ups in §2); derivations in Appendix D; recorded 2026-11-22 under S414-OD-15** · no test of record has run · Section 7 (the worked example, Option A), the scratch verification V-1 … V-11 and `verification/s414_adversarial_diversifier.py` are pending · **not ready for implementation; nothing is admitted** (ADR-0025) · **Basis:** audit Section 6, revision 7 (2026-10-31), as amended by the Phase 2 consolidation and the four corrections of the same day, and the owner's answers; repository checked at `9c15703` · **Plan:** [S4_PLAN.md](S4_PLAN.md) S4.14 · *[2026-12-02]* Section 7 recorded (§3A, Option A); exit and remaining scope decided (S414-OD-16, 2026-12-01). Remaining: the reduced scratch verification and, on the owner's Step C approval, `verification/s414_adversarial_diversifier.py`. BP-3 deferred · *[2026-12-06]* Step B run and reviewed; on the owner's approval, `verification/s414_adversarial_diversifier.py` added; it reproduces the reviewed Step B values (§4, §5). S4.14 DONE is the owner's decision (E-0)

**What this record is.** The specification of the two agentic roles in the PC roster (ADR-0023; roster v0): the **Researcher** (PC-E1), a role that proposes published portfolio-construction methods to the research lane, and the **Adversarial Diversifier** (PC-E2), a method that proposes the risky mix farthest from the other proposals' centroid in risk terms, subject to a Sharpe floor. **What it is not.** It sets no value for k or τ_P, selects no solver, admits nothing, and runs nothing. A decided specification is not a verified implementation (the SPECIFIED → VERIFIED ladder, ADR-0024 §1).

---

## 1. Status, provenance and conventions

1. **Provenance.** Section 6 was drafted in the previous main chat (revisions 1–7, 2026-10-30/31), consolidated (Phase 1 verification, Phase 2 amendments, four corrections) and decided by the owner one item at a time on 2026-11-16 and 2026-11-17. The verbatim exports of revision 7 and its amendments are kept outside the repository with the owner's drafts; they are not part of this record. This record supersedes, in content, the S4.14 decision list of 2026-10-30 (D1 … D16 with recommendations and alternatives), which was presented to the owner before the per-item answers and is not in a committed record.
2. **How §3 was built.** Revision 7 §6.1–§6.9, with every amendment and then every owner answer applied as an exact text replacement asserted to match once (`build_record.py`, kept outside the repository with the drafts). Subsection numbers 6.1–6.9 are kept, because other records cite them. Every claim §3 tags `VERIFIED-DERIVATION` is proved inline or in Appendix D (written 2026-11-20, corrected 2026-11-22).
3. **Numbering.** References of the form 6.x or §6.x point into §3, which keeps the audit's Section 6 numbers; §6 is this record's change log; D.x is a subsection of Appendix D (Derivations), named so that it cannot collide with the audit's Section 7, the worked example (6.8), when Section 7 is recorded (owner choice, 2026-11-22). The scratch checks of `derivation_checks.py` keep their own labels 7.1–7.11, always cited with the script's name. *[2026-12-02]* 7.x points into §3A (Section 7).
4. **Tags.** Claim labels follow 02 §A as amended by ADR-0028 and clarified by ADR-0029. "Scratch" means a numerical illustration kept outside the repository; it carries no 02 §A tag and is never a verification. CERTIFIED is used only as defined in D8(j) and the 6.3 status terms.
5. **Naming.** S414-D1 (building W) is not D₁, the degeneracy bound of D8(c). The decision IDs S414-OD-1 … OD-15 are this step's own; they are unrelated to the OD-labels inside ADR-0024's text. *[2026-12-02]* S414-OD-16 (2026-12-01) is likewise this step's own.
6. **Words.** The status terms CERTIFIED, NOT_CERTIFIED, "prototype enclosure (scratch)" and "prototype refusal (scratch)" occur nowhere else in 02 or the repository's notes, and "permitted" (the exact form deciding actual runs) occurs in none of 02, ADR-0024, ADR-0025 or ADR-0029 (searched 2026-10-31; CERTIFIED and "permitted" rechecked 2026-11-17), so they pass ADR-0029 decision 1. Final code names are set at S4.20.

---

## 2. Owner decisions

| ID | Subject | Decision | Amendments made by the owner's answer |
|---|---|---|---|
| S414-D1 | Building W | (a), 2026-11-16 | Run-time support checked against the eligibility contract's computation field (06 §3), with an exclusion record (06 §2 rule 7); ADR-0024 §8 cited only for keeping every conic class. Citation range for S2 O2 corrected to `S2_CONFIGURATION_MACHINERY.md` l. 57–76 |
| S414-D2 | Sharpe definition | (a), 2026-11-17 | S46-D1 cited for r_f; "the same μₑ and Σ, identified by ID, that every other consumer of the problem uses in that run" (owner: every PC and every part of the engine uses the same estimate) |
| S414-D3 | Floor multiplier k | (a), 2026-11-17 | — |
| S414-OD-6 | Who sets k | The owner or an ADR, with a rationale independent of ANG; no value now; required before implementation admission | Declined: an S7 backtest (a trial), an EPO-style past-only rule (the owner's question, D2 discussion), the investor, SR_max's sampling error |
| S414-D4 | SR_max, validity, floor value | As specified, with the absolute-spread correction | A signed spread let a bad dual estimate collapse the level-2 floor (revision 7's own R3 numbers); now \|ŜR_hi − ŜR_lo\|/ŜR_lo ≤ τ_SR in the check, in code 9 and in T-24 |
| S414-OD-13 | Floor rule | (a): k·SR_U at level 3 (a guarantee), k·ŜR_hi at level 2 (a numerical safeguard) | Production inputs are binary64, so production runs at level 2 |
| S414-D5 | Centroid | (a) | — |
| S414-OD-7 | Duplicate grouping and threshold | Decided after S4.16 *[2026-12-07, S416-D2]* Scope: the grouping algorithm, representative, weighting, grouping metric (from those declared at S4.16), τ and its authority class. Specified before S4.23 and before the S12 deliberation specification needs it. Empirical calibration and evaluation: S7. A fixture parameter is not a production default. *[2026-12-07, S416-D4]* When S414-OD-7 is decided, it states τ's ADR-0024 §3 class and whether τ is a 07 §3 category-6 default, with reasons. No class is inferred from τ being a threshold, from its effect on outputs or from its discontinuity. A production threshold that enters PC-E2's construction cannot be sensitivity-only. τ's roles are recorded in `S4_CRO_CONTRACT.md` §9.3. | Options then include average or complete linkage (SCH-18) |
| S414-D6 | What is compared | (a), with a clarification | PC-A5 enters with its base mix b (S45-D1); any other proposal containing cash enters rescaled to 1′w = 1, or is excluded with an I-2 record |
| S414-D7 | Scaling | (a), as written | — |
| S414-D8 | Solver, core design | (a), as consolidated | The owner asked why not one start, as in ANG's reference code; answered from ANG-16, the code review (`S4_GITHUB_IMPL_REVIEW.md` l. 176, l. 250) and a scratch illustration (§5) |
| S414-OD-1 | Assurance model of the positive-variance test | (a) two forms | — |
| S414-OD-2 | Meanings of codes 5 and 9 | (a) as proposed | — |
| S414-OD-3 | τ_P | Role (a): `fixed`, set by the owner or an ADR; value later, from its economic meaning | Guidance in §4 |
| S414-OD-4 | Downstream use of v_s | (a) the lower value at the pass, for every use | — |
| S414-OD-5 | Scope of exact-input certification | (a) narrow | — |
| S414-OD-8 | T-15 parameters | p₁ = 0.99; p₂ = 0.95; ε_f = 10⁻⁶ relative; M the smallest value that passes, from a pre-registered grid; M_max from the compute budget | ε_f is T-15's tolerance only; D8(f)'s de-duplication gets its own category-6 tolerance ε_dup (name final at S4.20); n₁, n₂, λ_max, η_rep, η_feas and the M grid are fixed before T-15 runs (06 §2 rule 5) |
| S414-OD-10 | Separate numerical safety margin | Decided after T-6(viii) reports margins and errors | — |
| S414-OD-14 | Output rule for ties | Minimum norm within a flat family, then lexicographic | Lexicographic in canonical identifier order (S4.20), so asset order cannot change the output (I-7) |
| S414-D9 | Researcher scope | (a), with a pointer sentence | Published signals, including text-derived measures, enter through S9 under ADR-0025; engine-discovered signals wait for E-3 |
| S414-D10 | Trial accounting | (a) two independent counts | — |
| S414-OD-12 | Candidate version → contract version | Every version is MAJOR | T-20b specified accordingly |
| S414-D11 | Candidate origin | Settled earlier by C-14 (published methods only until S4.21/G4) | — |
| S414-D12 | Worked example | Option A, with a lead line | The statistical-equivalence step of Bera & Park registered as a lead for S4.16, charter P7 and S13 (not adopted) |
| S414-D13 | What EQ-AG-4 is | (a) | — |
| S414-D14 | Implementing research candidates | As written | — |
| S414-OD-9 | Pre-admission implementation authority | (a) | The developer implements research candidates as ordinary engine code (AI-assisted development allowed, under the normal review and tests); the owner authorises each lane run; the Researcher never writes code that runs. Users never write code |
| S414-D15 | Research-lane terminal states | Settled earlier by ADR-0030 | — |
| S414-D16 | S4.13 cross-reference | (a), with the location corrected to S4.13 §0 item 1 | — |
| S414-OD-11 | RO-2 row | (a), as a dated correction note (accepted documents are annotated, never rewritten) | — |
| S414-D10 (follow-up) | Reading of ADR-0030 decision 4 ("counts as a new trial") | I1, 2026-11-17: a re-entered version is a new research entry; only the variants registered under it are statistical trials | Recorded in D10; dated note on `S4_TAXONOMY.md` l. 231; ADR-0030 unchanged |
| S414-D8 (corrections) | Two statements of D8(i) | Accepted, 2026-11-20: class condition c′Σc > 0 for C₃; step 7 treats an identically zero edge polynomial | Found while writing Appendix D.8–D.9; neither changes the chosen method or production |
| S414-D8 (audit corrections) | D8(h) and (i) after the read-only audit of 2026-11-21 | Accepted, 2026-11-22 (owner instruction to implement the audit's corrections): step 7 keeps only edge roots with μₑ′w > 0 and classifies an identically zero edge by the sign of μₑ′w; (A4) is stated in C₂ and C₃, decided exactly in step 2, otherwise NOT_CERTIFIED(OUT_OF_CLASS); Lemma C closes the singular-point case of Lemma B and of the completeness proof; 1′c = 1 and c′Σc > 0 are checked at step 1, c′Σc > 0 being sufficient, not necessary; no valid α gives NOT_CERTIFIED(NO_VALID_BOUND), logged; step 6 handles rational roots exactly, as step 7 does | None changes the chosen method or production (production runs at level 2 and never uses D8(h) or (i)); Appendix D.2(e), D.8 and D.9 (Findings 3 and 4) |
| Record conventions | Numbering; references to the handoff | Owner instruction, 2026-11-22: the derivations become Appendix D; references to uncommitted handoff content are replaced by references to committed material or omitted, so that the committed record does not depend on the uncommitted handoff refresh | — |
| S414-OD-15 | Repository changes | Authorised as a package, drafted first and applied after review (2026-11-22); derivations written in full before applying (option (a), 2026-11-20) | — |
| S414-OD-16 | S4.14 exit and remaining scope | E-0 … E-10, option A for each, 2026-12-01, taken together in one session (owner: "All recommended") | Listed in §4. Steps A, B and C each need separate approval; the Step C script is created only with approval at the Step B review and contains nothing on EQ-AG-4. BP-3 deferred (§3A 7.4). Recommendations remain recommendations; deferrals are dispositions, not resolutions |
| S414-OD-17 | S4.14 exit check (E-0) | 2026-12-06: (1) destinations for the two open choices that had none: the authority of r (7.5) is decided together with BP-3 and the D12 question (S9 and S10/S11, then the owner); ε_Σ in D8(f) (§4) is settled at S4.16, with the duplicate grouping rule and metric (S414-OD-7). (2) S4.14 DONE. Owner: "Add destinations (Recommended)"; "Mark DONE (Recommended)" *[2026-12-07, S416-D2]* ε_Σ is settled at S4.16 as its own item (agenda D-5), independently of S414-OD-7. | The four E-0 items were checked against S4_PLAN's S4.14 row: Section 7 in §3A; every open choice listed with its destination; Step B's exit V-list passing on C0/C1 fixtures (§5); the script reproducing the reviewed values (§5). The exit check is kept outside the repository. DONE admits nothing and certifies nothing |

---

## 3. Specification: audit Section 6 as decided

### 6.1 Standing assumptions
Each failure produces a typed record (6.3).

**(A0-O) Operational inputs.** These are numerical estimates, usually binary64.
- **Declared metadata:** every input object (μₑ, Σ, W's constraint objects, and each proposal entering c) declares:
  - an ordered list of instrument identifiers (scheme `OPEN`: DR-7 is registered, not accepted; asset-class unit IDs apply for P-STRAT);
  - the return period;
  - arithmetic or geometric returns;
  - currency basis, hedging basis, and nominal or real (ADR-0027 D5, PROPOSED);
  - the excess basis (excess over numéraire cash, S46-D1);
  - the snapshot hash (04 §1).
- **Identifiers:** unique within each object, and the identifier sets are identical across objects. Objects are permuted into Σ's order by identifier, never by position.
- **Period and basis:** the fields must be present and equal across objects. PC-E2 performs no conversion (ADR-0027 D5 point 2).
- **Dimensions:** μₑ ∈ ℝᴺ and Σ ∈ ℝᴺˣᴺ, both finite, where N is the length of the identifier list.
- **No inference:** nothing is inferred from numerical values.

**(A0-X) Exact-certification inputs.** A certified computation (D4 level 3, D8(c) code 11, D8(h), D8(i), and the exact form of the positive-variance test in 6.3) is attempted only when every number it uses is supplied as an exact rational: an integer pair, or a finite decimal string, in an object that declares its values exact (field name `OPEN`, S4.20).
- **Covered numbers:** μₑ, Σ, c, k, τ_P, W's constraint data (including G, lᵢ and uᵢ), the enclosure tolerance ε and the precision P.
- **binary64 inputs** are not a supported exact representation in this specification. They are never converted into rationals for certification, and certifying them "as stored" is excluded (scratch R1).
- **Otherwise:** the computation reports NOT_CERTIFIED(INPUT_REPRESENTATION), and the operational result stands, uncertified.
- **What a certificate covers:** the supplied exact values only, never the estimation targets.

**(A1)** W is nonempty, compact and convex.

**(A2)** Σ is symmetric and positive semidefinite; singular is allowed.

**(A3)** v_min := min over W of w′Σw > 0, equivalently W ∩ null(Σ) = ∅.

(A3) is the mathematical condition v_min > 0. It is established only by exact computations: D8(h) and (i), step 1, or a pass decided by the exact form of the positive-variance test (6.3). The test compares its estimates with t = τ_P·tr(Σ)/N. Code 1a requires τ_P to be finite and > 0; code 1b requires N ≥ 1; and step 0 ensures that t is finite and > 0 wherever it is compared.
- **A pass decided by the exact form** gives v_L > t > 0. It establishes v_min > t > 0, that is, positive minimum variance, and hence (A3).
- **A pass decided by the operational form** (v̂_L > t, from binary64 estimates) is numerical evidence consistent with (A3). It establishes neither v_min > t nor (A3), even when the run's inputs were exact.
- **Code 5 at step 3**, decided by the exact form, establishes v_min ≤ t; decided by the operational form, it is numerical evidence of v_min ≤ t. In neither case does it establish v_min = 0, so it does not establish that (A3) fails.
- **Code 5 at step 0a**, decided by the exact form, establishes Σ = 0 and hence v_min = 0. Decided by the operational form, it is a refusal because the computed trace is 0, and it establishes nothing about Σ or v_min.

**(A4)** SR_max > 0.

**Not assumed:** that Σ is nonsingular; that Σ is positive definite on 1^⊥; any regularisation.

### 6.2 Definitions

| Symbol | Definition | Basis |
|---|---|---|
| w | Risky mix on the problem's universe, numéraire cash excluded, 1′w = 1, taken before EQ-SPLIT-1 | S47-D6 |
| c | Equal-weight mean of the representatives of the eligible proposal groups (D5) | ADR-0025; 05 R5; I-3; S2 O5 |
| Σ, μₑ | The problem's authoritative risk object (RO-1 or RO-2) and S9's expected excess returns, aligned under (A0-O) | ADR-0027 D3 (PROPOSED); S46-D1; I-5 |
| W | Built under D1 | S2 O2; 06 §3 |
| SR(w) | μₑ′w / √(w′Σw) | I-5 |
| (H) | Minimise y′Σy subject to μₑ′y = 1 and y ∈ cone(W); v* = 1/SR_max² | D4 |
| SR_max | max of SR over W. The value is unique; the maximiser may not be | D4 |
| ŜR; [ŜR_lo, ŜR_hi]; [SR_L, SR_U] | Level 1, the solver's point estimate. Level 2, a numerical estimate range whose endpoints are not bounds. Level 3, a certified interval known to contain SR_max (D4) | D4 |
| s; F_s; F | s is the operational floor value (D4 floor rule). F_s = {w ∈ W : μₑ′w ≥ s‖L′w‖₂}, with Σ = LL′. F := F_{k·SR_max} is the exact-floor set | D4; D8(j) |
| f, ∇f | f(w) = (w − c)′Σ(w − c); ∇f(w) = 2Σ(w − c) | ANG p. 10 (ANG-16) |
| g(w) | max over v ∈ F_s of ∇f(w)′(v − w) ≥ 0, the Frank–Wolfe gap | D8 |
| Z | c + (null(Σ) ∩ 1^⊥) = {w : 1′w = 1, f(w) = 0} = {w : 1′w = 1, ∇f(w) = 0} | D8 |
| v_min; v_U, v_L; v̂_U, v̂_L | **True quantity:** v_min = min over W of w′Σw. **Mathematical bounds** (`VERIFIED-DERIVATION`, Appendix D.1): for any x̂ exactly in W, v_U := x̂′Σx̂ ≥ v_min. For any x̂ ∈ ℝᴺ, any θ ∈ ℝ and any multipliers λ_k in the dual cones K_k* of W's constraints written A_k w − b_k ∈ K_k, v_L := v_W − G_W‖g‖_∞ ≤ v_min. Here v_W = f(x̂) − ∇f(x̂)′x̂ + Σ_k λ_k′b_k + θ, g = ∇f(x̂) − Σ_k A_k′λ_k − θ1, and f(w) = w′Σw. Validity requires Σ ⪰ 0, x̂ exactly in W (for v_U only), exact cone membership of each λ_k, and a valid G_W. **Numerical estimates:** v̂_U and v̂_L are the same formulas evaluated in binary64 by the operational form (6.3), from the minimum-variance solver's returned point and its multipliers projected onto their cones. They are not established bounds (A0-X). **Exact form (6.3):** the same formulas evaluated in ℚ, with x̂ repaired and verified exactly in W and Σ verified positive semidefinite in ℚ, give v_L ≤ v_min ≤ v_U. This is specified for linear W only. x̂, the multipliers, and the values used are recorded in the manifest. | (A3); D4 |
| v_s | The recorded variance scale. At a pass of the positive-variance test it is set to the lower value used at step 4: v_s := v_L when the exact form decided the pass, or v_s := v̂_L when the operational form decided it (including exact-input runs in which the exact form returned NOT_CERTIFIED). At a pass, v_s > t > 0. It is used for τ_T, τ_F, ε_dup and T-15's exclusion threshold. It is a recorded number, not v_min. v_s ≤ v_min is established only when the exact form decided the pass. Otherwise every threshold built on v_s is a classification against a recorded binary64 number, with no certified meaning. The deciding form is recorded in the manifest. | 6.3 |
| G; lᵢ, uᵢ; G_W | G is a declared constant with ‖w‖₁ ≤ G for every w ∈ W. If W's constraints include w ≥ 0, then every w ∈ W satisfies w ≥ 0 and 1′w = 1, so G = 1; the existence of some long-only portfolio in W does not suffice. lᵢ and uᵢ are declared constants with lᵢ ≤ wᵢ ≤ uᵢ for every w ∈ W. G_W := G if declared; otherwise Σᵢ max(\|lᵢ\|, \|uᵢ\|) if all lᵢ and uᵢ are declared; otherwise G_W is unavailable. In exact-input runs these constants belong to W's constraint data and are exact under A0-X. They are not the L of D7, or of Σ = LL′. | D8(c); 6.3 |
| r, r̄, D₁ | r = max over w ∈ F_s and over j of \|eⱼ′Σ(w − c)\|. r̄ is a valid upper bound on r. D₁ is a valid upper bound on max over F_s of ‖w − c‖₁ | D8(c) |
| k | In (0, 1); `OPEN` (D3) | ADR-0023 §8; X-21 |

### 6.3 Failure taxonomy, start outcomes and status terms

| # | Condition | Class | Treatment | Name |
|---|---|---|---|---|
| 1a | μₑ or Σ non-finite, or dimension ≠ N; or τ_P missing, non-finite, or ≤ 0 | Invalid input (A0-O) | Failure | `OPEN` (nearest precedent `INVALID_RISK_INPUT`) |
| 1b | Identifier list missing or empty (N = 0), duplicated, or sets differ across objects | Invalid input (A0-O) | Failure | `OPEN` |
| 1c | Period or basis metadata missing or unequal | Invalid input (A0-O) | Failure | `OPEN` |
| 2 | max\|Σ − Σ′\| > τ_sym · max\|Σ\| | Invalid input (A2) | Failure | `OPEN` |
| 3 | λ_min(Σ) < −τ_psd · λ_max(Σ) | Invalid covariance object (A2) | Failure | `OPEN` |
| 4 | Σ singular but positive semidefinite | Condition | Report rank, λ_min, condition number and dim(null(Σ) ∩ 1^⊥) | — (`SINGULAR_RISK_MODEL` is not reused) |
| 5 | Positive-variance test, step 0a (trace = 0) or step 3 (upper value ≤ t) | **Decided by the exact form:** step 0a establishes Σ = 0; step 3 establishes v_min ≤ t, not v_min = 0. **Decided by the operational form:** step 0a is a refusal because the computed trace is 0, establishing nothing about Σ; step 3 is numerical evidence that v_min ≤ t | Failure (refusal) | `OPEN` |
| 6 | W empty | Infeasible (A1) | Failure | `INFEASIBLE_CONSTRAINTS` (S411-D5) |
| 7 | SR_max ≤ 0: SR_U ≤ 0 at level 3 (established), or ŜR_hi ≤ 0 at level 2 (a numerical determination, recorded as such) | Mathematical (A4) | Failure | `NO_POSITIVE_EXCESS_RETURN` |
| 8 | Uniqueness of the maximum-Sharpe portfolio not established | Condition | Reported; the canonical start is used | `OPEN` |
| 9 | Solver failure with 5–7 excluded. At level 2: ŜR_lo ≤ 0 < ŜR_hi, absolute relative spread above τ_SR, ŵ* not numerically in F_s, or F_s numerically empty. At level 3: SR_L < s. Or no level the floor rule accepts; the positive-variance test ends at step 0b, 1, 2 or 5 (reasons: computed trace or threshold unusable; solver output unusable; estimates inconsistent; test inconclusive; names `OPEN`) | Numerical | Failure | `OPEN` |
| 10 | No start CONVERGED, at least one NOT_CONVERGED, code 11 not issued | Non-convergence | Failure | `OPEN` |
| 11 | D8(c) certified: B = D₁·r̄ ≤ τ_F·v_s with valid r̄ and D₁, issued only when the exact form decided the positive-variance test | Negligible risk distance on F_s | Failure, reported as "exact degeneracy" or "degenerate within tolerance (bound B)" | `OPEN` |
| 12 | Every start TRAPPED and code 11 not issued, including when no valid bound exists | Inconclusive | Failure; numerical r̂ and D₁·r̂ reported as diagnostics | `OPEN` |
| — | `NOT_POSITIVE_DEFINITE` | — | Not used for PC-E2 | — |

**Positive-variance test.** It runs after codes 1a–4 and before D4, on a minimum-variance solve over W (never over F_s). A solver report of infeasibility is classified by the existing code 6 and code 9 rules, which this test does not change. Here t = τ_P·tr(Σ)/N. The test has two forms.

**Exact form.** A certified computation (A0-X). Its preconditions:
- **(E0)** the run's inputs meet A0-X;
- **(E1)** W is linear, with exact data;
- **(E2)** Σ is verified positive semidefinite in ℚ;
- **(E3)** a candidate from the solver is repaired by a specified exact procedure (for the long-only simplex, clipping at 0 and rescaling to the exact budget) and verified exactly to lie in W;
- **(E4)** Multipliers are in an exact representation, with cone membership verified exactly. Every multiplier used in v_L (θ and each λ_k) is a rational number, and each λ_k is verified in ℚ to lie in its dual cone K_k*.
  - **The solver's binary64 multipliers serve only as candidates.** Each is read as the rational it denotes, projected onto its cone by a specified exact procedure, and the result is verified exactly. For an inequality constraint of a linear W the procedure is clipping at 0; for an equality constraint the dual cone is ℝ and no projection is needed.
  - **Availability alone does not satisfy (E4).** The bound's validity rests on the exact rationals actually used and on their exactly verified cone membership, never on the accuracy of the solver's dual solution.
  - **(E4) fails** if a multiplier is missing or non-finite, if no exact projection is specified for its cone, or if exact cone membership cannot be verified. The exact form then returns NOT_CERTIFIED (NO_VALID_BOUND), and the operational form runs independently.
- **(E5)** G_W is available.

(E0)–(E2) are checked first, then step 0a, then (E3)–(E5). If a precondition fails, the exact form returns NOT_CERTIFIED with reason INPUT_REPRESENTATION (E0), OUT_OF_CLASS (E1, E2), or NO_VALID_BOUND (E3–E5, including a W with no specified exact repair). No candidate that fails the exact check in (E3) is ever used for v_U. When the preconditions hold, the exact form applies steps 0a and 2–5, with v_U and v_L computed in exact arithmetic. In an actual run, its outcome decides the test, with mathematical meaning, only once the exact form is permitted to decide (6.3, status terms); before that, actual runs are decided by the operational form. In a verification execution (6.3, status terms), its outcome decides nothing. Step 2 cannot occur when the preconditions hold; if it does, the exact form returns NOT_CERTIFIED (NO_VALID_BOUND) and the event is logged as an implementation defect. An exact form that completes inconclusive (step 5) decides the test as code 9.

**Operational form.** It uses the binary64 estimates v̂_U and v̂_L (6.2) and the steps below. Its outcomes are numerical classifications.

**NOT_CERTIFIED is not a run failure.** When the exact form returns NOT_CERTIFIED, the operational form runs independently on the same inputs, and its outcome decides the test. That outcome is operational only: it never inherits exact-input certification, even when the run's inputs were exact. An operational outcome of code 5 or code 9 is a run outcome, not a certification status. The manifest records the exact form's status (decided; NOT_CERTIFIED with its reason; or not permitted to decide, 6.3 status terms) and which form decided.

| Step | Condition | Outcome |
|---|---|---|
| 0a | tr(Σ) = 0 (exact form: the exact trace, after (E2); operational form: the computed trace) | Code 5 |
| 0b | Operational form only: the computed tr(Σ) < 0, or the computed t is non-finite or ≤ 0 | Code 9 |
| 1 | Operational form only: x̂ missing or non-finite; x̂ fails the numerical feasibility check (residuals ≤ η_feas); multipliers missing or non-finite; G_W unavailable. In the exact form these conditions are the preconditions (E3)–(E5) | Code 9 |
| 2 | Operational form: the lower or upper estimate is non-finite, or the lower exceeds the upper | Code 9 |
| 3 | Upper value ≤ t | Code 5 |
| 4 | Lower value > t | Pass; v_s := the lower value |
| 5 | Otherwise | Code 9 |

In the exact form, (E2) gives tr(Σ) ≥ 0, so step 0b cannot apply, and after step 0a t is an exact positive rational.

**Assurance.** Outcomes decided by the exact form hold mathematically; the exact form decides actual runs only once it is permitted to (6.3, status terms). Outcomes decided by the operational form are numerical classifications. The operational form never passes on estimates that are inconclusive or inconsistent. But its estimates are not guaranteed bounds, so a false pass or a false code 5 remains possible when rounding, η_feas or τ_psd is comparable to the margin between an estimate and t.

**Start outcomes** (per start; not run failures):

| Outcome | Rule |
|---|---|
| TRAPPED | f(w₁) ≤ τ_T·v_s. The start is not iterated and is excluded |
| CONVERGED | g(w_t) ≤ ε·f(w_t) at some t ≤ I_max, with f(w_t) > τ_T·v_s |
| NOT_CONVERGED | I_max reached, or an inner solve failed |

A start outcome says nothing about F_s as a whole.

**Status terms:**
- **CERTIFIED / NOT_CERTIFIED(reason)** are statuses of the committed implementation's certified computations, only once D8(j) holds. The reasons are INPUT_REPRESENTATION, OUT_OF_CLASS, ND1, ND2, PRECISION and NO_VALID_BOUND.
- For the exact form of the positive-variance test, two uses are distinguished.
  - **Verification execution.** The committed implementation of the exact form is executed in the T-6 verification harness on the fixtures of 6.7, never on an actual run. Each execution reports:
    - the exact form's status (decided, or NOT_CERTIFIED with its reason);
    - the step reached and the outcome;
    - the exact values v_L, v_U and t.

    These are compared with expected results established independently of the implementation under test: the fixture table's KKT-certified values and expected outcomes, the analytic brackets of check (v), and the expected NOT_CERTIFIED reasons. A verification execution decides no run, sets no v_s used downstream, and carries no CERTIFIED status; its results are test results.
  - **Decision use.** The exact form is permitted to decide actual runs, and its outcomes may carry CERTIFIED, only when all of the following hold:
    1. its procedure is written into the S4.14 record;
    2. it is implemented in the committed verification script;
    3. the exact-input version of T-6's positive-variance tests, run as verification executions of that committed implementation, has been recorded as a test of record and has passed.
  - **Until all three hold,** actual runs are decided by the operational form, the manifest records that the exact form was not permitted to decide, and code 11 is unavailable.
- **Prototype enclosure (scratch) / prototype refusal (scratch)** are the only terms for outputs of an unreviewed prototype.
- A NOT_CERTIFIED computation never blocks the operational result; it removes any claim beyond it.
- None of these words occurs in 02 or in the repository (searched 2026-10-31; rechecked 2026-11-17), so they pass ADR-0029 decision 1. Final names are set at S4.20.

**Ineligibility** produces an exclusion record (06 §2 rule 7), not a run failure.

**Tolerances:**
- τ_sym, τ_psd, τ_T, τ_F, ε, ε_dup, δ, τ_SR, η_feas and I_max are 07 §3 category-6 defaults (l. 46), recorded in the manifest; their values are `OPEN`. τ_P is not a category-6 default. It is a methodological parameter: authority class `fixed` (ADR-0024 §3; owner decision S414-OD-3, 2026-11-17), set by the owner or an ADR and recorded in the manifest; its value is `OPEN` until set. Mathematically, the threshold classification is invariant under Σ → aΣ for any a > 0: v_min, t and v_s all scale by a. Operational classifications are not guaranteed to be invariant: rounding, absolute tolerances such as η_feas, underflow and overflow can change a binary64 outcome under rescaling.
- τ_P is a methodological parameter: it decides which covariance matrices are accepted, and it is not set to compensate for floating-point error. An operational classification is reliable only when the margin between the computed estimate and t is large relative to the estimates' numerical error. Scratch V3b measured that error at no more than 1.7 × 10⁻¹⁸ (about 7 × 10⁻⁹ of t at τ_P = 10⁻⁸) in 88 cases on one environment; that is not a general bound. Whether a separate numerical safety margin is needed is `OPEN`, to be settled by T-6, which reports the margins and the errors.
- ε_f, λ_max and η_rep are T-15 parameters (S414-OD-8); ε_f is T-15's acceptance tolerance only.
- All the defaults are relative except I_max and η_feas. The classifications they define are therefore mathematically invariant under Σ → aΣ with μₑ scaled consistently; operational classifications are not guaranteed to be, for the reasons given for τ_P. η_feas is a residual tolerance tied to the solver.

### 6.4 Decisions

**D1: building W** (S414-D1 (a), with the run-time correction, 2026-11-16). W is built from the Effective S2 O2 constraint objects of PC-E2's problem.
1. Membership constraints fix the universe before optimisation and are logged.
2. A hard constraint on the risky mix enters W only if it declares:
   - (a) its convexity class;
   - (b) a documented conic representation;
   - (c) a fixture-verified perspective form;
   - (d) a cone class that the deployed implementation supports.

   Support is checked at run time against the eligibility contract's computation field (06 §3); otherwise PC-E2 is ineligible for that run, with an exclusion record (06 §2 rule 7). Consistent with ADR-0024 §8, the specification keeps every conic class; the implementation the developer deploys decides only run-time support, and a missing capability never changes the specification.
3. Final-portfolio constraints are checked after EQ-SPLIT-1 as R3 predicates. Their mapping onto risky mixes is `OPEN` (S4.20).
4. A hard non-convex constraint, or an unbounded W, makes PC-E2 ineligible.
5. Soft constraints are reported (`OPEN`, S4.20). Trigger constraints are for monitoring only.

No restriction is dropped silently.

**D2: Sharpe definition** (S414-D2 (a), 2026-11-17). Ex-ante, in excess of r_f (S46-D1), using S9's μₑ and the authoritative Σ (I-5): the same μₑ and Σ, identified by ID, that every other consumer of the problem uses in that run.

**D3: the floor multiplier k** (S414-D3 (a) and S414-OD-6, 2026-11-17):
- k is a `fixed` parameter (ADR-0024 §3) with no default. Its value is `OPEN` until the owner or an ADR sets it (S414-OD-6), with a rationale independent of ANG.
- The card shows sensitivity over a declared grid (`sensitivity-only`).
- PC-E2 is not admissible until k is set (ADR-0025 §2).

**D4: SR_max, validity and the floor value** (S414-D4, with the absolute-spread correction, and S414-OD-13 (a), 2026-11-17).
- **Mathematics:**
  - Under (A1)–(A3) and SR_max > 0, the Sharpe maximisers correspond one-to-one to (H)'s minimisers through y = w/μₑ′w.
  - Σ positive definite on μₑ^⊥ ∩ span(W) is sufficient for uniqueness (flag 8 otherwise).
  - The canonical start is the minimum-norm portfolio in W ∩ {SR ≥ SR_L} at level 3, or in W ∩ {SR ≥ ŜR_lo} at level 2, computed numerically.
  - If (H) cannot be formed, PC-E2 is ineligible.
- **Formulations for linear W** = {w : 1′w = 1, Aw ≤ b} (`VERIFIED-DERIVATION`, Appendix D.2):
  - **Primal:** minimise y′Σy over (y, τ) subject to μₑ′y = 1, 1′y = τ, Ay ≤ τb and τ ≥ 0. Every exactly feasible (y, τ) has value v_P ≥ v*.
  - **Dual,** for Σ positive definite: maximise λ − ¼u′Σ⁻¹u, with u = λμₑ + θ1 − A′ν, subject to ν ≥ 0 and θ ≥ b′ν. Every exactly feasible (λ, θ, ν) has value v_D ≤ v*.
- **Three levels:**
  1. **Point estimate ŜR:** the solver's value. It is labelled "solver estimate" and never called exact or a bound.
  2. **Numerical estimate range [ŜR_lo, ŜR_hi]:**
     - ŜR_lo = SR(ŵ*), for the solver's primal point, which is feasible only within the solver's tolerance;
     - ŜR_hi = 1/√v̂_D, from the solver's reported dual objective.

     Neither endpoint is a bound. A point feasible only within tolerance can lie outside W, and a dual point with residuals can give v̂_D > v* (scratch R3: 1.1 × 10⁹ against v_P = 4.8). The range estimates where SR_max lies; it is not an interval known to contain it. Its absolute relative spread |ŜR_hi − ŜR_lo|/ŜR_lo is a numerical diagnostic, not an error bound; a dual estimate far below the primal estimate fails the level-2 check below (code 9). Corrections for approximate duals (candidate sources: Neumaier & Shcherbina 2004; Jansson 2004; not checked) are not used.
  3. **Certified interval [SR_L, SR_U].** Requires A0-X, Σ positive definite (exact check), and W linear and given exactly.
     - **Primal:** repaired to exact feasibility and verified in ℚ, giving SR_L² = 1/v_P.
     - **Dual:** repaired by setting ν := max(ν, 0) and θ := max(θ, b′ν), verified in ℚ, with v_D > 0, giving SR_U² = 1/v_D.
     - Then s² = k²/v_D is exact. If the primal repair fails, SR_L is unavailable but SR_U still bounds the floor (scratch R3).
     - **Not available:** for singular Σ, curved W, or inputs that are not exact.
- **Floor rule (owner decision S414-OD-13 (a)):**
  - **Decided:**
    - level 3: s = k·SR_U. A guarantee: every point of F_s satisfies SR ≥ k·SR_max.
    - level 2: s = k·ŜR_hi. A numerical safeguard, not a guarantee.
    - level 1 only: no production floor, so code 9.
  - **Alternatives declined:** the lower value at the available level, k·SR_L or k·ŜR_lo, where outputs may violate the exact floor. Or k·ŜR, with no guarantee either way.
- **Checks:**
  - level 3: SR_L ≥ s, checked by exact comparison of squares;
  - level 2: absolute relative spread |ŜR_hi − ŜR_lo|/ŜR_lo ≤ τ_SR, ŜR_lo ≥ s, and ŵ* numerically in F_s;
  - otherwise code 9.
- **Manifest:** the level; solver and version; tolerances; residuals; duality gap; ŜR_lo and ŜR_hi, or SR_L and SR_U; the floor rule; s. At level 3, the hashes of the exact primal and dual points.
- **The certification procedures D8(h) and (i)** compute SR_max² exactly and use the exact floor (set F). They never use D4's levels.

**D5: the centroid** (S414-D5 (a); S414-OD-7 decided after S4.16; 2026-11-17). c is the equal-weight mean over I-3 groups of the eligible proposals.
- **Eligible:** in the run's deliberable PC set (current status, not origin); addressing PC-E2's problem; a valid round-0 proposal (S2 O5); not PC-E2 itself.
- **Grouping:**
  - under exact identity, the representative is the common vector;
  - under a threshold τ > 0 (revision 7's proposal, one option under S414-OD-7, not chosen), groups are connected components, with the group mean as representative, the diameter recorded and chaining flagged. Member weight is 1/(G·n_g).
- **Never included:** research candidates.
- **Failures:** excluded with I-2 records, never imputed.
- **Output artefact records:** the expected population, the valid proposals, the exclusions with reason codes, the groups and the set hash.
- **`OPEN`:** τ and the metric (S4.16). The grouping rule is S414-OD-7, decided after S4.16; its options include connected components with the group mean, and average or complete linkage (SCH-18). Until then, grouping is by exact identity only. *[2026-12-07, S416-D2]* At S4.16 the distance information and the group-membership interface are specified in `S4_CRO_CONTRACT.md`; the flag means co-membership under the declared rule, not pairwise equivalence. S414-OD-7 keeps the grouping algorithm, representative, weighting, grouping metric, τ and its class. Before S4.23 and before S12 needs it, OD-7 specifies these enough for computational verification; S4.23 verifies the exact and τ cases with fixture parameters; empirical calibration and evaluation are S7's. Interim: exact identity.

**D6: what is compared** (S414-D6 (a), with the clarification, 2026-11-17). The risky mixes, before EQ-SPLIT-1. Each proposal enters as its risky weights with 1′w = 1: PC-A5 with its base mix b (S45-D1); any other proposal whose output contains cash, with its risky part rescaled to sum to one, and excluded with an I-2 record if that part sums to zero or less.

**D7: scaling** (S414-D7 (a), 2026-11-17). e = min(σ*/σ(w), L), with σ* a typed input (C-09).
- **Unchanged Sharpe:** the Sharpe ratio is unchanged when e ≤ 1 or r_b = r_f.
- **Financing drag:** for e > 1, SR(e) = SR(w) − (1 − 1/e)(r_b − r_f)/σ(w).
- **Floor:** it constrains the unscaled mix and is not re-imposed after scaling.
- **The card reports:**
  - r_f, with its source and its after-tax and currency basis;
  - r_b, with its source; its tax basis is `OPEN` (S13);
  - L, σ*, σ(w) and e, with an under-target flag;
  - SR(w) before scaling, s, and D4's level;
  - whether leverage is used, the drag, and the post-financing Sharpe ratio;
  - the statement that the floor is not re-imposed.
- Binds at G4 with B-46.

**D8: solver** (S414-D8 (a), with S414-OD-1 … OD-5, OD-8, OD-10 and OD-14, 2026-11-17).

*(a) Iteration.* SCP: w_{t+1} ∈ argmax over F_s of ∇f(w_t)′w.
- Ties go to the maximiser nearest w_t (Euclidean).
- For w_t ∈ F_s and exact solves, f(w_{t+1}) ≥ f(w_t) + g(w_t) ≥ f(w_t).
- With inexact solves, ascent holds only up to the recorded subproblem accuracy.

*(b) Starts.*
1. **2N directions ±eⱼ,** not projected.
2. **M seeded directions in 1^⊥:**
   - **Generator version:** "PC-E2-DIR-v1".
   - **Seed:** s₀ = the first 16 bytes of SHA-256("PC-E2-DIR-v1|" ‖ the configuration hash of taxonomy §10).
   - **Draw:** for asset identifier a and redraw counter ρ, take SHA-256(s₀ ‖ "|" ‖ a ‖ "|" ‖ m ‖ "|" ‖ ρ). Set u₁, u₂ = (first or second 8 bytes as an integer + 0.5)/2⁶⁴. Then g = √(−2 ln u₁)·cos(2πu₂).
   - **Projection:** d̃ᵢ = gᵢ − fsum(g)/N for each i, where fsum(x) is Python's `math.fsum` over the components of x (a sum, not a matrix product).
   - **Normalisation:** d = d̃ / √(fsum(d̃ᵢ²)), the fsum running over i.
   - **Degenerate draws:** if √(fsum(d̃ᵢ²)) ≤ δ√N (the same sum as the normalisation), redraw with ρ + 1, up to 8 times; if all fail, drop direction m. Both events are recorded.
3. **One portfolio start:** the canonical maximum-Sharpe portfolio (D4).

A direction d maps to w₁(d) = argmax over F_s of (Σd)′w, with ties going to the point nearest c + d. The product is computed per component, (Σd)ᵢ = fsum over j of Σᵢⱼ·dⱼ, so that its summation does not depend on a BLAS library, version or thread count.

- **Count:** 2N + M_eff + 1, where M_eff ≤ M ≤ M_max. M is the smallest value that passes T-15, from a pre-registered grid, and M_max comes from the compute budget (S414-OD-8; 6.7.1). Vertex enumeration is excluded.
- **Configuration-hash canonicalisation** (proposal for S4.20; `OPEN`):
  - **Gap in the sources:** neither taxonomy §10 (l. 209: "Hash of method ID + contract version + bindings + parameter values") nor S2 (l. 35–36: "hash of canonical content") defines a canonical form, so neither makes the hash invariant to asset order.
  - **Proposed canonical form:** universe and other identifier sets serialised as identifier lists sorted by byte-wise lexicographic order of their UTF-8 encoding; asset-indexed bindings and parameter values serialised as maps keyed by identifier, in that same order.
  - **Effect** (scratch H1): with input-order serialisation, reordering changes s₀ and the starts are not a permutation of the original; with the canonical form, s₀ is unchanged and the starts permute bitwise.
- **Reproducibility:**
  - **Deterministic under IEEE 754 binary64 with round-to-nearest:** SHA-256; integer arithmetic; int-to-float conversion; +, −, ×, ÷ and √; `math.fsum`. The CPython documentation (3.9 and current) describes it as an accurate floating-point sum and warns that on some non-Windows builds extended-precision addition may occasionally double-round an intermediate sum, leaving the last bit off; the statement that the final result is correctly rounded (round-half-to-even) is in the CPython 3.9 source comment (`Modules/mathmodule.c`), which also states that volatile doubles are used to prevent double rounding (`VERIFIED-SOURCE`, read 2026-11-21). Determinism within one environment does not depend on correct rounding; agreement across builds does.
  - **Platform-dependent:** `math.log` and `math.cos` (libm); the conic solver, including its version, settings and thread count.
  - **Claim:** within one environment (same OS, CPU architecture, Python implementation and version, libm, and lockfile hash), the directions d and the products Σd are bit-identical across reruns for a given configuration hash. The start points w₁(d) also depend on the conic solver, so their bit-identity additionally requires the same solver, version, settings and thread count; no evidence for that yet.
  - **Reordering:** with the configuration hash held fixed, reordering assets with unchanged identifiers permutes the starts bit-identically. Reordering leaves the hash itself unchanged only once the canonical form above is adopted. Until then, the reordering claim is conditional.
  - **Across environments:** D8 outputs agree within a per-computation tolerance (04 §2 l. 32), whose value is `OPEN`.
  - **Evidence:** a single environment (macOS 26.5.1, arm64, CPython 3.9.6; scratch Q4 and H1).
  - **Manifest** (04 §1 l. 20–21): generator version, configuration hash, s₀, M, M_eff, redraws and drops, OS, CPU architecture, Python implementation and version, lockfile hash, and solver name, version, settings and thread count.
- **No coverage claim:** the start design is accepted only through T-15. Until then it is a verification blocker, and PC-E2 is not admitted (ADR-0025 §2, l. 31).

*(c) Degeneracy test (code 11).*
- **Bounds** (`VERIFIED-DERIVATION`, Appendix D.3):
  - for every w ∈ F_s, f(w) ≤ ‖w − c‖₁·‖Σ(w − c)‖_∞ ≤ D₁·r;
  - max over F_s of f ≥ r²/λ_max(Σ);
  - in exact arithmetic, r = 0 if and only if F_s ⊆ Z.
- **Valid r̄:** the relaxation r_W := max over w ∈ W and j of |eⱼ′Σ(w − c)|, which is ≥ r. For exact data and linear W it is computed exactly:
  - for the simplex, r_W = maxⱼ maxᵢ |eⱼ′Σ(eᵢ − c)|;
  - for W given by a vertex list, the maximum over the vertices;
  - otherwise, from exactly verified LP solutions.
- **Solver values cannot bound r from above.** The extrema subproblems' returned objectives are primal values, so they bound r from below only.
- **D₁** is the smaller of the available bounds G + ‖c‖₁ and Σᵢ max(uᵢ − cᵢ, cᵢ − lᵢ), with G, lᵢ and uᵢ as defined in 6.2. It is computed in ℚ, because code 11 requires A0-X, which makes W's constraint data and c exact. If neither bound is declared, D₁ is unavailable and code 11 is not issued.
- **Decision rule:** code 11 is issued if and only if A0-X holds, r̄ and D₁ are valid, the exact form decided the positive-variance test, and B := D₁·r̄ ≤ τ_F·v_s.
  - **What is certified:** max over F_s of f ≤ B. The threshold comparison classifies B against a recorded scale. Because the exact form decided the test, v_s = v_L ≤ v_min holds mathematically (6.2), so B ≤ τ_F·v_s implies B ≤ τ_F·v_min.
  - **Reporting:** "exact degeneracy" when r̄ = 0 exactly; otherwise "degenerate within tolerance (bound B)" (scratch R4).
- **The relaxation never asserts a false degeneracy,** but it can miss one.
- Runs whose positive-variance test was decided by the operational form, including exact-input runs in which the exact form returned NOT_CERTIFIED, report r̂ and D₁·r̂ as diagnostics and never issue code 11.
- **Start outcomes never imply code 11.**

*(d) Start outcomes.* As defined in 6.3. The rationale:
- on Z, ∇f = 0 and g = 0;
- near Z, g(w) ≤ 2√f(w)·max over v ∈ F_s of ‖v − w‖_Σ;
- by ascent, a start above τ_T·v_s never reaches Z;
- distance to c is not used (scratch M1).

*(e) Run outcome.*
- Code 11 if (c) holds.
- Otherwise, the best f among CONVERGED starts.
- If no start converged: code 12 if every start is TRAPPED, otherwise code 10.

*(f) Flat families and reporting.*
- f(w + d) = f(w) for d ∈ null(Σ) ∩ 1^⊥.
- Stationary points are de-duplicated on f (within ε_dup·v_s; S414-OD-8) and on Σ-distance, and the Euclidean spread within each group is reported.
- Also reported: starts by outcome, distinct stationary points, how many starts reached the best value, and the certification status. These are diagnostics only.
- *[2026-12-07, S416-D5]* D8(f)'s diagnostic grouping does not determine the selected PC-E2 weights. D8(l)'s operational tie and flat-family criteria must be separately specified and verified. Any proposed use of D8(f)'s grouping or its diagnostic tolerances in solution selection requires an explicit owner-approved methodological decision and reassessment of their authority and verification requirements. Both operational specifications are made at S4.20 and verified at S4.23, separately (`S4_CRO_CONTRACT.md` §11.3).

*(g) Global optimality.* Never claimed from the start set. A global claim exists only as a CERTIFIED result of (h) or (i) under (j), for the exact-floor problem F and exact inputs.

*(h) N = 2 certification (procedure specified; not certified until (j) holds).*
- **Covered class C₂:**
  - N = 2;
  - W = {w : 1′w = 1, Aw ≤ b}, bounded;
  - A0-X, with k ∈ ℚ ∩ (0, 1);
  - (A2) and (A3) verified exactly;
  - (A4) SR_max > 0, established in step 2 (Appendix D.2(e)).
- **Steps:**
  1. Parametrise w(t) = (t, 1 − t). Then W = [t_lo, t_hi], with rational endpoints computed exactly.
  2. Compute SR_max² exactly. The candidates are:
     - each endpoint w_e with μₑ′w_e > 0, with value (μₑ′w_e)²/(w_e′Σw_e);
     - if Σ is nonsingular, z = Σ⁻¹μₑ, provided 1′z > 0 and w_z = z/1′z lies strictly inside W, with value μₑ′z (derivation in Appendix D.2(e)). z > 0 is not required (scratch R5).

     If Σ is singular, the interior candidate is skipped (SR is then monotone along W). The maximiser t* is rational. A candidate exists if and only if SR_max > 0 (Appendix D.2(e)); if there is none, (A4) fails and the computation returns NOT_CERTIFIED(OUT_OF_CLASS).
  3. s² = k²·SR_max² ∈ ℚ. q(t) = (μₑ′w(t))² − s²·w(t)′Σw(t) has degree ≤ 2 and is not identically zero (that would mean SR ≡ s on W, so SR_max = s < SR_max).
  4. F = W ∩ {q ≥ 0, μₑ′w > 0} is one interval containing t*. Its endpoints are rational endpoints of W, or roots of q at which μₑ′w > 0 (a root with μₑ′w < 0 lies on the reflected cone μₑ′w = −s‖L′w‖₂ and is not in F): rational ones handled exactly, irrational ones by refinement. Every comparison resolves.
  5. f is convex along the segment, so the maximum is at an endpoint. Output the enclosure [f_L, f_U].
- **Excluded** (NOT_CERTIFIED, with its reason): curved constraints (scratch Q3b) and (A2), (A3) or (A4) failing (OUT_OF_CLASS); inputs that are not exact (INPUT_REPRESENTATION).

*(i) N = 3 certification (procedure specified; completeness and the shear bound proved in Appendix D.8–D.9; not certified until (j) holds).*
- **Covered class C₃:**
  - N = 3;
  - W = Δ, the long-only simplex;
  - A0-X, with k ∈ ℚ ∩ (0, 1);
  - (A2), (A3) and (A4), verified exactly (steps 1–2);
  - the conditions ND1, ND2 and ND4;
  - 1′c = 1 (the definition of c, D5–D6) and c′Σc > 0, verified exactly at step 1. c′Σc > 0 is a sufficient condition, not a necessary one (owner correction, 2026-11-20; Appendix D.8, Finding 1).
- **Steps:**
  1. **Validity and class in ℚ:** symmetry; all seven principal minors ≥ 0; (A3) by exact null-space feasibility; 1′c = 1; c′Σc > 0. If any fails: NOT_CERTIFIED(OUT_OF_CLASS).
  2. **SR_max² exactly.** For each support I with Σ_II nonsingular, set z_I = Σ_II⁻¹μ_I. If z_I > 0, the candidate portfolio is w_I = z_I/(1′z_I) on I and 0 elsewhere. Its value is SR(w_I)² = μ_I′z_I, because:
     - SR is invariant to positive scaling, so SR(w_I) = SR(z_I);
     - Σ_II z_I = μ_I gives z_I′Σ_II z_I = μ_I′z_I;
     - so SR² = (μ_I′z_I)²/μ_I′z_I = μ_I′z_I, which is > 0.

     SR_max² is the largest candidate value; singular faces are skipped. A candidate exists if and only if SR_max > 0; if there is none, (A4) fails and the computation stops with NOT_CERTIFIED(OUT_OF_CLASS).

     *Lemma* (`VERIFIED-DERIVATION`, Appendix D.2(e)): if SR_max > 0, an extreme point w° of the maximiser set, with support I, is stationary on the face, and Euler's identity gives Σ_II w°_I = (v/μ_I′w°_I)·μ_I with v = w°′Σw°. Σ_II is nonsingular: if Σ_II d = 0 with d ≠ 0, then μ_I′d = 0, and w° + t(d − (1′d)w°) is, for small t, a non-zero segment of maximisers through w° inside the face (μₑ′w and the variance scale by 1 − (1′d)t and its square), against extremality. So w°_I = (v/μₑ′w°)·z_I with z_I > 0, and support I gives the candidate with value SR_max².
  3. Form q = (μₑ′w)² − k²·SR_max²·w′Σw in the chart w = (x, y, 1 − x − y).
     - **(ND1)** det Q_s ≠ 0, where Q_s = B′(μₑμₑ′ − s²Σ)B.
  4. Form h = det[∇f, ∇q].
     - **(ND2)** h ∉ span(q).
     - Under ND1 and ND2, h = q = 0 has at most 4 distinct common points (Appendix D.8, Lemma A).
  5. **Shear.** For α = 0, …, 12, substitute x = x′ + αy. Accept the first α for which:
     - the y²-coefficient a₂ of q is a nonzero constant; and
     - gcd(sqf(R), S₁₁) = 1, where R = Res_y(q, h), S₁₁ = a₂b₁ − b₂a₁ and S₁₀ = a₂b₀ − b₂a₀.

     At most 12 values fail, so a valid α always exists (`VERIFIED-DERIVATION`, Appendix D.8 Lemma B; this needs k ∈ (0, 1), (A4), 1′c = 1 and c′Σc > 0). The shear serves only these two conditions. If no α passes, a class condition was missed or the implementation is defective: NOT_CERTIFIED(NO_VALID_BOUND), logged as a possible implementation defect for investigation (as for the exact form's step 2 in 6.3).
  6. **Arc candidates:**
     - isolate the real roots x′₀ of sqf(R) exactly; rational roots are handled exactly, irrational ones by refinement (as in step 7);
     - set y₀ = −S₁₀(x′₀)/S₁₁(x′₀) and x₀ = x′₀ + αy₀;
     - decide membership of Δ and μₑ′w > 0 by interval refinement; a point outside Δ or with μₑ′w ≤ 0 is discarded.
  7. **Edge candidates:** the roots of q on each edge (a polynomial over ℚ of degree ≤ 2) at which μₑ′w > 0, decided as in step 6. A root of q on an edge is a candidate only if it is on the positive nappe: a root with μₑ′w < 0 lies on the reflected cone μₑ′w = −s‖L′w‖₂, is not in F, and is discarded; q = 0 alone is not feasibility (owner instruction, 2026-11-22; Appendix D.9, Finding 3). If the edge polynomial is identically zero (possible only for singular Σ; Appendix D.9, Finding 2), μₑ′w has one sign along the edge (A3): if positive, the edge lies on the floor boundary; if negative, it lies outside F. Either way it contributes no candidates beyond its endpoints, which step 8 handles (owner corrections, 2026-11-20 and 2026-11-22). Rational roots are handled exactly, irrational ones by refinement.
  8. **Vertex candidates:** eᵢ with μᵢ > 0 and q(eᵢ) ≥ 0.
  9. **Enclosure:** [f_L, f_U] = [max of lower ends, max of upper ends], refined until f_U − f_L ≤ ε. The candidate maximisers are the candidates whose upper end is ≥ f_L. They need not include every maximiser: a maximiser that is not an extreme point of F (for example in a flat family along null(Σ) ∩ 1^⊥) is not a candidate, so S414-OD-14's tie rule cannot be applied to this list alone (Appendix D.9).
  10. **(ND4)** Every sign decision resolves within 2^−P; otherwise NOT_CERTIFIED(PRECISION).
- **Completeness within C₃** (`VERIFIED-DERIVATION`, Appendix D.9): the boundary decomposition, first derived in revision 6 of the previous main chat and written out in Appendix D.9. It relies on (A4), on step 7's positive-nappe filter and its treatment of an identically zero edge polynomial, and on the class condition c′Σc > 0 (owner corrections, 2026-11-20 and 2026-11-22). It establishes the maximum value and at least one maximiser among the candidates, not every maximiser.
  - Edge pieces have their maximum at endpoints (steps 7–8).
  - Arcs have their maximum at endpoints (edge roots or vertices), or at h = 0 points (step 6), including closed arcs.
  - F is two-dimensional.
  - No rational point on the curve is needed.
- **Excluded** (NOT_CERTIFIED, with its reason): inputs that are not exact (INPUT_REPRESENTATION); W ≠ Δ, N ≠ 3, (A2), (A3) or (A4) failing, 1′c ≠ 1, or c′Σc = 0 (OUT_OF_CLASS); ND1 (ND1); ND2 (ND2); ND4 (PRECISION); no valid α (NO_VALID_BOUND, logged as a possible implementation defect).
- **Implementation check only:** the Lipschitz route, with L ≤ 2‖γ − c‖_Σ‖γ′‖_Σ and max over the arc of ‖w − c‖₂ ≤ maxᵢ ‖eᵢ − c‖₂.
- **Prototype evidence:** scratch R2, rerun as P2, gives a prototype enclosure (scratch) on two fixtures and a prototype refusal (scratch) on one. See (j).

*(j) Certification requirements.* A result of (h) or (i) may carry the status CERTIFIED only when all of the following hold:
1. the procedure is written into the S4.14 record;
2. it is implemented in the committed verification script;
3. T-10 (for N = 2), or T-11 and T-12 (for N = 3), have run as tests of record and passed;
4. the run meets A0-X and the class conditions of (h) or (i).

CERTIFIED then means: for the exact supplied inputs and the exact-floor problem F, max over F of f lies in the reported enclosure. It says nothing about estimation error, or about the operational problem F_s.

Before conditions 1–3 hold, no output may be called CERTIFIED. An unreviewed prototype's outputs are "prototype enclosure (scratch)" or "prototype refusal (scratch)". They carry no 02 §A tag, and they support no claim beyond the illustration they record. Agreement with another numerical procedure, or with a dense sweep, is not certification.

*(k) k → 1.* Under (A1), (A3) and SR_max > 0:
- F_k decreases to M*, the maximum-Sharpe set;
- limit points of global maximisers lie in argmax over M* of f, and the maximisers converge to w* when w* is unique;
- this concerns global maximisers, not SCP outputs.

The √(1−k) bound holds only for Σ positive definite with a unique interior w*. No rate is specified.

*(l)* No post-processing. **Output rule for ties (S414-OD-14):** minimum Euclidean norm within a flat family; between families, lexicographic on the weights in canonical identifier order (S4.20). Until S4.20 adopts the canonical form, the reordering claim stays conditional, as (b) states.

**D9: Researcher scope** (S414-D9 (a), 2026-11-17). Portfolio-construction methods only; signals stay with E-3. Published signal candidates, including text-derived measures, enter through S9 (S9a, RQ-11; S9c, RQ-28) under ADR-0025; signals discovered inside the engine wait for the E-3 decision (S4.21/G4).

**D10: trial accounting** (S414-D10 (a) and S414-OD-12, 2026-11-17).
- **Source-supported rules** (`VERIFIED-SOURCE`):
  - a variant is "a named, pre-registered configuration plus parameter set", and it "Counts as a separate trial for multiple-testing control (S7; RQ-37)" (taxonomy l. 195);
  - a configuration's identity is the "Hash of method ID + contract version + bindings + parameter values" (l. 209);
  - re-entry is allowed "only as a new candidate version (S4_TAXONOMY §10), which counts as a new trial" (ADR-0030 l. 34);
  - records are kept "so that S7 can count every trial" (l. 33).
- **Interpretation (S414-D10 (a))** (two independent counts):
  - **Research-entry count:** +1 per candidate version whose lane record is created, including first entries and versions never run. This is part of the owner's decision S414-D10; the sources state no such rule, so its basis is an inference from S4_TAXONOMY §9–§10 and ADR-0030 decisions 3–4 (`INFERENCE` describes that basis, not the decision's status).
  - **Statistical-trial count:** +1 per pre-registered variant, identified by name and configuration hash.
  - The counts are neither added nor substituted for each other. Their use in the correction is S7's decision (RQ-09; RQ-37 for signals).
- **Runs and looks** are recorded events and increment neither count.
- **Mapping (S414-OD-12):** every candidate version is a MAJOR contract version (over-counting trials is the conservative error).
- **Re-entry under ADR-0030 decision 4** (owner clarification, 2026-11-17): a re-entered candidate version is counted afresh, never merged into the declined or withdrawn version's counts. It is one new research entry when its lane record is created; it adds statistical trials only through the variants registered under it, each a new statistical trial because the new version is a new MAJOR contract version with a new configuration hash (S414-OD-12; T-20a, T-20b). ADR-0030 cites S4_TAXONOMY §9, where a trial is a pre-registered variant; ADR-0030's text is unchanged.

| Record | Minimum fields |
|---|---|
| Candidate version | ID; version; contract version (MAJOR per candidate version, S414-OD-12); lineage; proposer; source with version and as-of date (DR-1); claimed gap; registration time; state history (time, actor, ADR-0030 reason code) |
| Variant | Name; configuration hash; candidate version or method ID; parameters with authority classes (ADR-0024 §3); problem; registration time before the first run |
| Run | Manifest ID; variant; sample windows; universe; snapshot hashes; purpose; output hashes |
| Look | Time; actor; runs inspected; what was computed; the decision informed |

- **What S7 can derive:** families, overlap, dependence, re-entries and both counts.
- **RQ-09 note:** recorded in `OPEN_QUESTIONS.md` (S414-OD-15).
- **Cap and cadence:** S8 parameters that only throttle.

**D11: candidate origin.** Settled by C-14.

**D12: worked example** (S414-D12, 2026-11-17). Option A (6.8), with one added line:
- **Lead (not adopted):** Bera & Park's statistical-equivalence step (is an optimised portfolio's utility distinguishable from the optimum's resampled distribution, and does the simple or anchor portfolio lie inside that region?) is registered as a lead for the CRO estimation-sensitivity diagnostics (S4.16), charter P7's simple-baseline question (00_CHARTER P7) and a rebalancing no-trade test (S13; SCH-19). It needs its own specification there, with μ uncertainty taken from a declared S9 forecast-error model rather than from bootstrapping history (S9; F-3; BP-3).

**D13: what EQ-AG-4 is** (S414-D13 (a), 2026-11-17).
- EQ-AG-4 is Bera & Park's (21)–(22): cross-entropy to a prior q under a mean–variance *utility* floor (p. 496). Its q = 1/N case is Shannon entropy (eq. (1), p. 485; the p. 491 constant is BP-6).
- ANG's Sharpe-ratio floor (p. 10) is a different constraint form, with a separate method ID (taxonomy §9), recorded as a research object.
- Bera & Park's nearest form is the preliminary (12)–(13), which they set aside (p. 493).
- Only these two sources were examined.

**D14: implementing research candidates (B′)** (S414-D14 and S414-OD-9 (a), 2026-11-17).
- **Researcher output:** specifications only; it never outputs weights and never admits.
- **Lane runs:** deterministic and logged (ADR-0030). They never enter the production centroid or the CIO. Code written by the Researcher agent does not run (S414-OD-9); if a later decision allows it, it runs only in isolation. Code the developer writes with AI assistance is ordinary engine code under the normal review and tests.
- **Lane `VERIFIED`** means a verified reproduction (ADR-0029); its entry condition is set at S4.20.
- **Admission** (ADR-0025 §2) makes the candidate an admitted method:
  - deliberable only where FEASIBLE and ELIGIBLE and not PROVISIONAL;
  - in production only when an accepted ADR enables it (ADR-0025 §7);
  - its S7 evaluation informs CIO weighting but is not a precondition (ADR-0025 §3).
- **Admission alone confers neither production status nor CIO weight.**
- **Implementation authority (S414-OD-9 (a)):** the developer implements research candidates as ordinary engine code, under the normal review and tests (AI-assisted development allowed), and the owner authorises each lane run. The Researcher agent never writes code that runs. Isolation of agent-written code only becomes relevant if a later decision allows such code; it would then be set up by the developer and approved by the owner.

**D16: S4.13 cross-reference** (S414-D16 (a) and S414-OD-11 (a), 2026-11-17).
- **Dated line in S4.13 §0, item 1** (recorded with this record; `s413_risk_dependencies.py` rerun):

  > PC-E2 (S4.14) consumes its problem's authoritative risk object (RO-1 for P-STRAT, RO-2 for P-SEC [contingent: ADR-0027 D3]) and S9's μ for its Sharpe floor; it adds no risk object. It needs Σ finite, symmetric and positive semidefinite, and positive variance for every portfolio of its feasible set W; it needs neither a nonsingular nor a regularised Σ. Whether a given RO-2 instance meets the positive-variance condition on a given W is checked at run time, not assumed. Portfolios mixing asset-class units and securities inherit F-11 [unresolved → S5, S10]. PC-E1 (the Researcher) is a role, not a method (taxonomy F-1), and consumes no risk object; a research candidate declares its risk inputs in its own record.

- **The RO-2 row is not corrected by D16.** Its regularisation clause (`S4_RISK_DEPENDENCIES.md`@`0402ec4` l. 81) cites 06 §4, which supports only the singularity (l. 99).
  - Corrected by S414-OD-11 (a): a dated correction note in the RO-2 row narrows the clause to the singularity; whether a regularising construction is needed depends on the consuming method [unresolved → S10, RQ-14].
  - PC-E2 does not rely on the clause.

**D15: lane terminal states.** Governed by ADR-0030.

### 6.5 Strongest objections
- **Estimation error.** PC-E2 moves as far from consensus as the floor allows, which is where S9's μ is most optimistic.
- **Distance is not diversification:**
  - **Set-up:** p(α) = (1 − α)p₀ + αw, so V(α) = σ²(p₀) + 2αa + α²b, with a = p₀′Σ(w − p₀) and b = (w − p₀)′Σ(w − p₀).
  - **Finite change:** V(α) − V(0) = 2αa + α²b.
  - **Local derivative:** V′(0) = 2[Cov(p₀, w) − σ²(p₀)]. The beta reading requires σ²(p₀) > 0.
  - **Best reduction over α ∈ [0, 1]:**
    - 0 if a ≥ 0 or b = 0;
    - a²/b if 0 < −a/b ≤ 1;
    - σ²(p₀) − σ²(w) if −a/b > 1.
  - **With p₀ = c:** b = f(w).
  - **f and the sign:** f does not determine the sign of a.
  - **Status:** the economic case is unproven until a pre-registered, out-of-sample S7 comparison is made. The diagnostics are never imposed as constraints.
- **Power.** It may be low. As an illustration under D9's assumptions, an expected t of 2 for ΔSR = 0.04 at ρ = 0.99 needs about 50 years, which is roughly 52% power; 80% power needs about 98 years. ρ and ΔSR are not estimated for PC-E2.
- **Global optimality.** Only in the narrow certified classes, once D8(j) holds. They are verification tools.
- **The Researcher.** It recalls rather than discovers. It is judged on process measures, and its value is untested.

### 6.6 Researcher contract and evaluation
- **Contract:**
  - a role, not a method (taxonomy F-1);
  - output `A.RESEARCH_CANDIDATE`: source with version, equations, inputs, parameters with authority classes, the claimed gap and its relation to the roster;
  - identity per taxonomy §9–§10;
  - "not spanned" tested by mathematical relation plus I-3 distance;
  - ADR-0026 mandate fields.
- **Evaluation (RQ-55; DR-3):**
  - **Duplicate detection:** precision and recall, measured separately.
  - **Severity tiers:** S1 citation or version error; S2 missing parameter or assumption; S3 mathematical reconstruction error; S4 governance breach.
  - **Reviewer correction rate:** read against reviewer recall measured on seeded faults.
  - **Rates per candidate:** never volume, admissions or lane outcomes.

### 6.7 Verification plan
**No test below has been run.** Scratch checks illustrate some fixtures; they are not runs of these tests.

| Test | Establishes | Does not establish | Expected | Fixture | Depends on |
|---|---|---|---|---|---|
| T-1 Ascent | f(w_{t+1}) ≥ f(w_t) + g(w_t) − accuracy | Optimality | Holds at every step | N6; M1 | Inner solver |
| T-2 Direction map | Starts lie in F_s; the tie rule | Start quality | w₁(d) ∈ F_s | ±eⱼ and null directions on M1 | — |
| T-3 Stop rule | The relative gap | Local optimality | A near-trap point continues; a stationary point stops | M2; N6 | ε, τ_T |
| T-4 Trap | Detection independent of distance to c | — | w_T and the d/2 start are TRAPPED | M1; N2a | τ_T |
| T-5 Degeneracy | Code 11 only with valid bounds; code 12 otherwise | Coverage | Exact Σ: code 11 "exact". Perturbed: B = 2.4 × 10⁻¹⁴ against the threshold. Float inputs: never code 11 | R4; Q1 | τ_F, τ_T |
| T-6 Validity | Rows 1a–9 kept separate, by level; the positive-variance test (§6.7.3) | — | Each fixture triggers only its own row | The revision 5 fixtures (previous main chat's transcript; to be restated when T-6 is written, §4 of this record), plus level-2 and level-3 variants of rows 7 and 9 | Names; metadata |
| T-7 Uniqueness | The flag and the canonical start | — | N5 flagged | N5 | — |
| T-8 Homogenisation | (H) per declared cone class | Other classes | Equals direct maximisation | Per class; `s47_max_sharpe.py` | Supported classes |
| T-9 k → 1 | Set convergence of global maximisers | Rates; SCP outputs | Distance falls as k rises | Common problem; N5 | — |
| T-10 N = 2 | D8(h) | Curved W; float inputs | Enclosure; NOT_CERTIFIED for a cap and for float inputs; NOT_CERTIFIED(OUT_OF_CLASS) when step 2 finds no candidate ((A4)); a root of q with μₑ′w < 0 is not an endpoint of F | Q3a; R5; singular Σ in N = 2; Q3b; audit fixtures T11-4 and T11-6 (N = 2 parts) | Exact arithmetic |
| T-11 N = 3 | D8(i) | W ≠ Δ; N ≥ 4 | Enclosures on common and M1; NOT_CERTIFIED for ND1 (N5), ND2 (constructed h ∝ q) and OUT_OF_CLASS; a non-zero shear case; a closed-ellipse case; NOT_CERTIFIED(OUT_OF_CLASS) for c′Σc = 0; a correct enclosure on Appendix D.9's identically zero edge example (on the floor boundary) and on its negative-nappe counterpart (the edge outside F); a double-root case (the conic tangent to an edge); a repeated root of R; NOT_CERTIFIED(PRECISION) for an arc candidate exactly on an edge at irrational coordinates (ND4); NOT_CERTIFIED(OUT_OF_CLASS) when step 2 finds no candidate ((A4)); a correct enclosure where step 7 discards a negative-nappe edge root and keeps a positive-nappe one; NOT_CERTIFIED(NO_VALID_BOUND), logged, when fault injection bypasses the class check on a c′Σc = 0 instance | P2 fixtures, plus constructed ones (audit fixtures X1–X6 and T11-1 … T11-9) | T-12; Appendix D.8–D.9 |
| T-12 Exact SR_max | The nonsingular-face rule and normalisation | General faces | Equals an independent exact value | Q2's four fixtures | — |
| T-13 Enclosure | Monotonicity in s | Width | Holds | M5 | — |
| T-14 Reordering | Bitwise reproducibility within one environment; bitwise permutation for a fixed configuration hash; hash invariance once the canonical form is adopted | Cross-environment bit equality | 0 mismatches; agreement within tolerance across environments | Q4; H1; N6 | S4.20 canonical form; cross-environment tolerance |
| T-15 Start adequacy | §6.7.1 | §6.7.1 | §6.7.1 | §6.7.1 | Owner parameters; D8(j) for Tier 1 |
| T-16 Domains | Bounds; unbounded W | — | Ineligibility record | — | D1 |
| T-17 Scaling | D7 identity and card | Economic merit | Drag exact; all fields present, including D4's level | N1 | r_b fact |
| T-18 Groups | D5 | — | Exact and τ cases | — | I-3 (S4.16) |
| T-19 Routing | D1 | — | Each class routed or excluded with a record | — | S4.20 |
| T-20a / T-20b | §6.7.2 | §6.7.2 | §6.7.2 | §6.7.2 | 20b: S4.20 mapping |
| T-21 Checker | S4.13 structure after D16 | Validity | Counts unchanged | — | Authorisation |
| T-22 Bera & Park | D13; BP-6 | Admission | BP-6 recorded | Option A record | D12 |
| T-23 Scale invariance | Relative thresholds | — | Classifications unchanged under Σ → aΣ | Q1c; M1; N6 | Tolerances |
| T-24 SR_max levels | D4 terminology and rules | — | Level 3 only for exact inputs with positive definite Σ and linear W, with SR_L ≤ exact ≤ SR_U; otherwise level 2, never reported as bounds; an infeasible dual is rejected for level 3; code 9 conditions by level, including an R3-type dual far below the primal estimate at level 2 (S414-D4 correction) | R3; Q6 | Floor rule |
| T-25 Ensemble diagnostics | 6.5 formulas | Economic value | Matches the closed form; β flagged undefined when σ²(p₀) ≤ tolerance | Q5 | — |
| T-26 Input representation | A0-X | — | Float inputs give NOT_CERTIFIED(INPUT_REPRESENTATION) and are never converted | R1 | Exactness flag (S4.20) |

#### 6.7.1 T-15: start-set adequacy
- **Purpose:**
  - **Tier 1:** on exact-input fixtures, measure how close production's output comes to the maximum of the exact-floor problem F, once the output is mapped to an exactly feasible point of F.
  - **Tier 2:** compare production's best observed value with a heavier search from independent starts on the same operational problem.
  - **Out of scope:** coverage, global optimality in production, and performance outside the fixture distribution.
  - **Calibration, not validation:** T-15 selects the operational value of M on the specified fixture population (S414-OD-8). Passing T-15 establishes performance only on that population and under those test conditions; it does not establish generalisation, out-of-sample coverage or validity beyond them.
- **Inputs:**
  - **Tier 1:**
    - fixtures with dyadic data exactly representable in binary64, so the operational inputs equal the exact inputs: at least n₁ instances each of N = 2 with linear W, and N = 3 on Δ;
    - Σ = LL′ with dyadic L, including rank-deficient L with null(Σ) ⊂ 1^⊥, and near-singular L;
    - dyadic μₑ; c supplied as a dyadic vector;
    - k ∈ {1/2, 3/4, 7/8, 15/16, 31/32};
    - the enclosure [f_L, f_U] and the exact maximum-Sharpe portfolio p from the committed D8(h) or (i) implementation, with status CERTIFIED under D8(j).

    Instances that are NOT_CERTIFIED are listed and excluded before production runs, on certification status alone. Exactly degenerate instances go to T-5.
  - **Tier 2:**
    - N ∈ {4, 6, 8, 12}, on Δ and on capped simplices (caps 1/2 and 1/4), at least n₂ instances per cell, with binary64 data;
    - the reference search is D8's SCP from M_ref = 10⁴ directions under the generator tag "PC-E2-DIR-REF-v1". Its starts are independent of production's and exclude them, but it shares D8's SCP algorithm, inner solver and the operational floor s_op with production: Tier 2 detects start inadequacy and regressions, not errors common to both searches. Tier 1, on exact fixtures, is the check independent of the algorithm (N ≤ 3).
  - **Parameters** (S414-OD-8): p₁ = 0.99; p₂ = 0.95; ε_f = 10⁻⁶ relative; M the smallest value that passes, from a pre-registered grid; M_max from the compute budget. n₁, n₂, λ_max, η_rep and η_feas are fixed before T-15 runs (06 §2 rule 5). Generator seeds are recorded.
- **Procedure:**
  1. Run production D8 with its operational floor s_op (D4 floor rule). The result is an output w_P in binary64, or a failure code.
  2. **Tier 1: the exact feasibility determination.** This one determination serves both A1 and A2.
     - **(R-0)** Read each binary64 coordinate of w_P as the exact rational it denotes, with no rounding and no tolerance. A budget that is 1 only within floating-point tolerance is not taken as exactly 1 (scratch F1).
     - **(R-1)** Map into W exactly:
       - N = 3: set w⁺ = max(w, 0) componentwise. If 1′w⁺ = 0, the output is not evaluable. Otherwise w̃ = w⁺/1′w⁺, which lies in Δ exactly.
       - N = 2: set t to the first coordinate, clamp it to [t_lo, t_hi] exactly, and take w̃ = (t, 1 − t), which lies in W exactly.
     - **(R-2)** Map into the exact floor. For λ = 0, 2⁻⁶⁰, 2⁻⁵⁹, …, 2⁻¹, 1, in that order, set w_λ = (1 − λ)w̃ + λp. The evaluation point w_E is the first w_λ that passes the exact membership test for F: W membership, μₑ′w > 0, and (μₑ′w)² ≥ k²·SR_max²·w′Σw, all in ℚ.
       - The procedure terminates by λ = 1 at the latest, because p ∈ F (SR(p) = SR_max > k·SR_max).
       - w_λ ∈ W throughout, because W is convex.
       - The operational floor s_op is never used here.
     - **(R-3) Evaluable** means: an output exists, λ ≤ λ_max, and ‖w_E − w_P‖_∞ ≤ η_rep (computed exactly). Otherwise the output is not evaluable, with the reason recorded: no output; too large a displacement, as can happen under a non-conservative floor rule or with solver infeasibility.
     - **Validity** (`VERIFIED-DERIVATION`): w_E ∈ F is established by exact arithmetic, and f(w_E) is evaluated exactly. So f(w_E) ≤ max over F of f ≤ f_U. The repair replaces w_P with an exactly feasible point; it never credits an infeasible one (scratch F2, F3).
  3. **Tier 2: numerical feasibility.** Check each returned point (production and reference) against the same W and the same s_op, computed once per instance by D4 and given to both searches. The residuals are |1′w − 1|, bound violations, and max(0, s_op·√(w′Σw) − μₑ′w), each ≤ η_feas. f_P and f_R are the observed objective values of the numerically feasible returned points; f_B is the larger of those available.
- **Expected result:** A1 and A2 hold; Tier 2 shortfalls are concentrated at 0.
- **Acceptance criteria:**
  - **Tier 1, (A1) proximity:** among CERTIFIED instances with f_U > 0, the share whose output is evaluable and satisfies f(w_E) ≥ f_L − ε_f·f_U is at least p₁. Non-evaluable instances count as not passing; they are never excluded after the run.
  - **Tier 1, (A2) consistency:** for every evaluable instance, f(w_E) ≤ f_U, with zero tolerance. Any violation is a defect in the certification implementation or the exact evaluation, and the test fails regardless of A1.
  - **Tier 2:** among instances with f_B > τ_T·v_s, δᵢ = (f_B − f_P)/f_B ≤ ε_f on at least p₂.
    - When a reference value exists, a production failure counts as δᵢ = 1. A production failure is a failure code, or an output that is not numerically feasible.
    - Two kinds of instance are excluded from the statistic and reported with counts and reasons: those with no numerically feasible result from either search, and those with f_B ≤ τ_T·v_s, including f_B = 0.
- **What Tier 1 establishes** (given CERTIFIED enclosures): for each passing instance, max over F of f − f(w_E) ≤ (f_U − f_L) + ε_f·f_U. This is proximity for an exactly feasible point derived from production's output.
- **What Tier 1 does not establish:** anything about the operational problem F_{s_op}, about estimated binary64 production inputs, or about N ≥ 4. Nor does it say anything about the raw output's own feasibility beyond the displacement bound η_rep.
- **What Tier 2 establishes:** an observed-value comparison with a heavier search from independent starts on the same operational problem; detection of regressions; diminishing returns in M.
- **What Tier 2 does not establish:** lower bounds (numerical feasibility within tolerance is not exact feasibility, scratch F1–F2), global optimality, any distance to the optimum, or coverage. f_B is the best observed value, not an estimate of the optimum.
- **When production exceeds the reference:** the best observed value improves (f_B = f_P, δᵢ = 0). This is recorded as an exceedance and is never a failure.
- **Executable now?** Deferred. It needs the D8 reference implementation; Tier 1 also needs D8(h) and (i) to satisfy D8(j), meaning T-10, T-11 and T-12 pass; and the parameters need owner decisions.

#### 6.7.2 T-20: trial accounting
**T-20a.** Executable now in the sense that it is fully specified and independent of S4.20. It has not been written or run.
- **Purpose.** Verify the research-entry and statistical-trial counts, and that runs and looks increment neither.
- **Inputs:** a fixture ledger with D10's minimum fields:
  - C v1 with variants V1a and V1b;
  - runs R1 (V1a), R2 (V1a) and R3 (V1b);
  - looks L1 (R1) and L2 (R1, R3);
  - v1 DECLINED (`NOT_REPRODUCIBLE`);
  - re-entry v2, with no variants;
  - D v1, never run.
- **Procedure:** compute both counts; add one run and one look; recompute.
- **Expected result:** 3 research entries; 2 statistical trials (the re-entry v2, with no variants, adds a research entry but no statistical trial: D10, re-entry under ADR-0030 decision 4); counts unchanged by the extra run and look.
- **Acceptance criteria:**
  - exact equality of the counts;
  - every run linked to exactly one variant;
  - every look linked to at least one run;
  - the DECLINED record retained.

  The count for un-run versions follows D10 (owner decision S414-D10; its basis is `INFERENCE`, as stated in D10).

**T-20b.** Specified by S414-OD-12; to be written with the S4.20 contract schema.
- **Purpose.** Determine whether V1a's parameters, re-registered under v2, form a new statistical trial.
- **Expected result and acceptance criterion:** under S414-OD-12, v2 is a new MAJOR contract version, so V1a's parameters re-registered under v2 form one new statistical trial (a new configuration hash).

Section 6's verification status does not depend on T-20b.

#### 6.7.3 T-6: positive-variance tests
**Configurations:** the S8 solver at its default settings, and at relative gap tolerances 10⁻⁶, 10⁻⁸ and 10⁻¹⁰ (or the nearest values it accepts). W ∈ {long-only simplex; simplex with caps 0.25; a linear W with one group limit; a W with one second-order cone constraint}. Results hold for the listed configurations only.

**Fixtures:** N = 3; long-only simplex unless stated; τ_P = 10⁻⁸ as a fixture parameter, not a proposed default. All values are exact; v_min is certified by KKT conditions and also equals (Σᵢ 1/σᵢ²)⁻¹ for the diagonal fixtures.

| Fixture | Σ | v_min | t | v_min/t | Exact form | Operational form |
|---|---|---|---|---|---|---|
| F1 | diag(1/100, 1/25, 9/100) | 9/1225, at (36/49, 9/49, 4/49) | 7/15,000,000,000 | 1.574 × 10⁷ | **Must pass** at the default configuration (establishes v_min > t > 0); any other outcome fails T-6 | **Must pass** at the default configuration; any other outcome fails T-6 |
| F2 | diag(10⁻¹², 1, 1) | 1/(10¹² + 2) | 666,666,666,667/10²⁰ | 1.5 × 10⁻⁴ | Code 5 (establishes v_min ≤ t, although v_min > 0); never a pass | Code 5 or code 9; never a pass |
| F3 | 0.01(I − 11′/3); eigenvalues 0, 0.01, 0.01 | 0, at (1/3, 1/3, 1/3) | 1/15,000,000,000 | 0 | Code 5 or code 9; never a pass | Code 5 or code 9; never a pass; counts reported |
| F3′ | Random T < N sample covariances (N = 30, T = 12; seed and population defined in the test; draws filtered by LP for a strictly positive zero-variance portfolio) | 0 | Per draw | 0 | Not applicable (binary64 data) | Never a pass; code 5 and code 9 counts reported |
| F4 | M1: [[0.0225, 0.0225, 0.0024], [0.0225, 0.0225, 0.0024], [0.0024, 0.0024, 0.0064]] | 864/150625, at (20/241, 20/241, 201/241) | 257/1,500,000,000,000 | 3.348 × 10⁷ | **Must pass** at the default configuration; any other outcome fails T-6 | **Must pass** at the default configuration; any other outcome fails T-6 |
| F5 | 0 | 0 | — (step 0a) | — | Code 5 at step 0a (establishes Σ = 0) | Code 5 at step 0a (a refusal on the computed trace) |
| F6 | Fault injection: a computed trace of −10⁻²⁰; τ_P = 10⁻³⁰⁰ with Σ = 10⁻³⁰I (t underflows); τ_P = 10³⁰⁰ with Σ = 10¹⁰I (t overflows) | — | — | — | Exact-form fault injection: a non-finite candidate multiplier gives NOT_CERTIFIED (NO_VALID_BOUND), and the operational form decides. | Code 9 at step 0b |
| F7 | F1's data as exact inputs; W = simplex ∩ {w′Σw ≤ 1} (a second-order cone constraint, inactive) | 9/1225 | As F1 | As F1 | NOT_CERTIFIED (OUT_OF_CLASS) | **Must pass** at the default configuration, recorded as decided by the operational form; v_s = v̂_L; code 11 not issued |

**Threshold validity (mathematical):** F1 and F4 satisfy v_min ≥ 100·t for any τ_P ≤ 1.574 × 10⁻³, and F2 satisfies 0 < v_min ≤ t for any τ_P ≥ 1.5 × 10⁻¹². These ranges establish only on which side of t each fixture lies, mathematically. They do not establish operational outcomes or operational liveness anywhere within them.

**Liveness:** at the fixture parameter τ_P = 10⁻⁸ and the default configuration, F1, F4 and F7 must pass on the operational form, and F1 and F4 must also pass on the exact form (as verification executions, 6.3 status terms). An implementation that always returns code 9 therefore fails T-6. No liveness requirement is stated for any other value of τ_P.

**Further checks, across the configurations:**
- (i) the lower-bound inequality in exact arithmetic, for random and near-optimal points and cone multipliers, on fixtures with independently known v_min;
- (v) S + δI with the analytic bracket δ/N ≤ v_min ≤ w₀′(S + δI)w₀: no pass where the bracket shows v_min ≤ t; no code 5 where it shows v_min > t;
- (vii) the solver's own multipliers: sign conventions, cone membership after projection, and step-1 handling;
- (viii) code 9 rates, the margins |estimate − t|, and the evaluation errors, reported per configuration and W.

**Exact-input version:** F1–F5 and F7, with checks (i) and (v), plus the exact-form fault injection in F6, executed as verification executions of the committed exact form (6.3, status terms) and compared with the independently established values and outcomes in the fixture table. The outcomes must hold without exception, and F7 must return NOT_CERTIFIED (OUT_OF_CLASS). Recording this as a test of record that passed is condition 3 of the exact form's decision use (6.3, status terms).

### 6.8 Section 7: the worked example (S414-D12)

| Option | Content | Assessment |
|---|---|---|
| **A (chosen, S414-D12)** | A paper-based walk through the research lane: the candidate record with its verified identity; ANG-10 resolved; BP-1 to BP-6 and the relation to (12)–(13) recorded; derivations inline as `VERIFIED-DERIVATION` (convexity and uniqueness; a slack threshold returns q; interior weights; shift invariance; the MV limit); the relation to B7, B4 and B3. Lane state SPECIFIED (ADR-0024 §1) once the owner picks the resampling scheme (BP-3); lane state VERIFIED blocked on source data. Open items: λ (S11; S2 O7, ADR-0018); the authority of r; S9 as the only μ source. No admission, evaluation or new script | Covers ANG-10 and EQ-AG-4 at minimum scope |
| B | A, plus an oracle script, a numeric distinctness screen and a Figure 2 reproduction (Michaud 1998 p. 14) | Only if Bera & Park is taken toward admission |
| C | An admission-ready record | Not viable (S11, S9, ADR-0025, lane discipline) |

### 6.9 Bera & Park (2008): source facts
**Bibliographic identity:** *Econometric Reviews* 27(4–6): 484–512, DOI 10.1080/07474930801960394; publisher PDF of 2008-06-24, the version of record. No erratum was found by standard search; the Taylor & Francis page was not checked.

**The method:** minimise Σπ ln(π/q) subject to π′m̂ − (λ/2)π′Σ̂π ≥ Ĝ⁻¹(r), π ≥ 0 and 1′π = 1.
- Ĝ is the empirical distribution of resampled optimal utilities (eqs. 19–20, B = 500).
  - *[2026-12-02]* Read against page images (2026-11-24): eq. (19) computes each resample's optimum with the resampled moments; eq. (20) evaluates it with the original m̂, Σ̂ (p. 496). "500" is the count the illustration reports (p. 497, Figure 2; p. 498). The paper writes no "B = 500" and states no B, scheme or T for it (§3A 7.1).
- q = 1/N (CE1) or the minimum-variance portfolio (CE2).

**Conflicts the record must show:**
- μ comes only from S9;
- the Monte Carlo alternative inherits F-3;
  - *[2026-12-02]* The paper names Monte Carlo methods but does not define them. The parametric option (B3-3) is an interpretation (§3A 7.4).
- λ is calibrated at S11;
- q maps onto the anchor slot (S4.10), and an asset with qᵢ = 0 is excluded permanently.

| ID | Where | Issue |
|---|---|---|
| BP-1 | p. 487 | The MV solution is printed without the budget constraint (the printed weights sum to 1.32); "(1)" should read "(2)" |
| BP-2 | eq. (5) | Jorion's shrinkage intensity lacks the factor T |
| BP-3 | pp. 489, 496 | The bootstrap is "without replacement"; rows versus cells unspecified *[2026-12-02]* Pages re-read against page images 2026-11-24; deferred (S414-OD-16, E-6; §3A 7.4). |
| BP-4 | eq. (8) | The second-order term lacks ½ (ratio 0.502) |
| BP-5 | §5, p. 510 | "Superior" is unsupported: no standard errors; r chosen after the fact (`INFERENCE`; Memmel is a candidate source, not checked) |
| BP-6 | p. 491 | Printed "− ln N"; the algebra under eq. (1) gives "+ ln N". The optimiser is unchanged |
| BP-7 (candidate, `INFERENCE`) | Figure 2, p. 497 | Point C (equal weight) reproduces exactly from Michaud's Table 2.1 means and standard deviations and Table 2.4 correlations (1997 manuscript; source inventory §27): σ 3.459, mean 1.1675. Point A (MV, λ = 0.06) does not reproduce under long-only, budget-only or unconstrained MV; the long-only optimum (σ 2.725, mean 1.152, CE 0.9290) dominates the printed A (2.599, 1.131; CE 0.928). Either A is not optimal on these inputs or it used unstated constraints (scratch, 2026-11-17). Pursued only under Option B |

---

## 3A. Section 7: the worked example (S414-D12, Option A)

*Recorded 2026-12-02 under S414-D12 (Option A) and S414-OD-16 (2026-12-01). A paper-based walk through the research lane: no admission, evaluation or new script (6.8).*

### 7.1 The candidate record

- **Candidate:** EQ-AG-4 (S414-D13). Bera & Park (2008), eqs. (21)–(22), p. 496: minimise Σᵢ πᵢ ln(πᵢ/qᵢ) subject to π′m̂ − (λ/2)π′Σ̂π ≥ Ĝ⁻¹(r), π ≥ 0 and 1′π = 1. The paper defines Ĝ as the empirical distribution function of the resampled utilities ξ (p. 497).
- **Identity, re-verified** (`VERIFIED-SOURCE`, read on 2026-11-24 against page images of the owner's PDF, sha256 06ccf9f46738cdb5…):
  - eq. (19) computes each resample's optimum with the resampled moments m̃(b), Σ̃(b);
  - eq. (20) evaluates it with the original m̂, Σ̂;
  - eqs. (21)–(22) are the problem above (p. 496).
- **Lane:** the research lane (ADR-0024 §1). The method-library status is EXTRACTED (`S4_EQUATION_REGISTER.md` EQ-AG-4). Lane state: see 7.5.
- **ANG-10:** resolved by S414-D13 (`ANG_ISSUES_REGISTER.md` ANG-10). ANG's Shannon-entropy form with a Sharpe floor (p. 10) is a different method with its own ID; EQ-AG-4 is Bera & Park's form. Nothing further changes here.
- **Relation to (12)–(13):** Bera & Park's preliminary (12)–(13) is their nearest form to ANG's, and they set it aside (p. 493; D13, as recorded 2026-11-17; p. 493 was not re-read in this step).
- **BP-1 … BP-6:** as recorded in 6.9 and in `ANG_ISSUES_REGISTER.md`, with their handling unchanged.
  - BP-3's pages (489 and 496) were re-read against the page images on 2026-11-24 (7.4).
  - BP-1, BP-2, BP-4, BP-5 and BP-6 stand as recorded on 2026-11-22; they were not re-read in this step.
  - BP-7 is pursued only under Option B, which was not chosen.
- **Further source facts** (`VERIFIED-SOURCE`, page images, 2026-11-24):
  - The paper's §2.3 (pp. 489–490) reviews Michaud's resampled efficient portfolio. The paper does not say that its own method builds on it.
  - "Monte Carlo" is named (pp. 486, 496) but not defined. The only procedure specified draws from the empirical distribution F̂(R) (pp. 495–496).
  - The illustration reports 500 statistically equivalent portfolios (Figure 2, p. 497) and a kernel density of ξ from 500 data points (p. 498).
  - The paper never writes "B = 500", and it states no B, resampling scheme or sample length T for the illustration. Reading 500 as the number of resamples is an `INFERENCE`.

### 7.2 Derivations

**Setting:**
- U(π) := π′m̂ − (λ/2)π′Σ̂π on the long-only simplex Δ, with λ > 0 and Σ̂ ⪰ 0, and U* := max over Δ of U;
- u(b) := U(π̂(b)), the utility at the original moments of resample b's optimum (eqs. (19)–(20)), and ū := max over b of u(b);
- C(θ) := {π ∈ Δ : U(π) ≥ θ}, and π*(θ) := the minimiser of CE(π, q) := Σᵢ πᵢ ln(πᵢ/qᵢ) over C(θ), with 0 ln 0 = 0;
- F_q := {π ∈ Δ : πᵢ = 0 for every i ∉ supp(q)}, and U_q* := max over F_q of U.

**Assumptions:**
- **A-1.** d′Σ̂d > 0 for every nonzero d with 1′d = 0. Then U is strictly concave on Δ and its maximiser π_MV is unique.
- **A-2.** supp(π_MV) ⊆ supp(q). Then U_q* = U*.
- **A-3 (Slater).** For the θ in question, some π° ∈ F_q has U(π°) > θ.

Each derivation states which assumptions it uses.

1. **Convexity and uniqueness** (uses Σ̂ ⪰ 0 only).
   - CE is +∞ at every π ∈ Δ \ F_q, because πᵢ > 0 with qᵢ = 0. It is finite, continuous and strictly convex on F_q, since x ↦ x ln x is strictly convex.
   - U is concave, so C(θ) is convex and compact.
   - Hence π*(θ) exists and is unique if and only if C(θ) ∩ F_q ≠ ∅, that is, if and only if θ ≤ U_q*. Under A-2 this is θ ≤ U*. ∎
2. **A non-binding threshold returns q.** If U(q) ≥ θ, then π*(θ) = q.
   - q ∈ C(θ), and CE(π, q) ≥ 0 with equality only at π = q (Gibbs' inequality). ∎
3. **Interior weights** (uses A-3).
   - **Every weight on supp(q) is positive.** Suppose π*ᵢ = 0 for some i ∈ supp(q).
     - Let π_ε := (1 − ε)π° + εq. For small ε > 0 it lies in F_q, has full support on supp(q), and satisfies U(π_ε) > θ, by continuity.
     - Along π(t) := π* + t(π_ε − π*), every point is feasible, by convexity.
     - The one-sided derivative of CE at t = 0 contains the term (π_ε,ᵢ − 0)(ln 0 − ln qᵢ + 1) = −∞. So CE decreases for small t > 0, contradicting optimality.
     - Hence π*ᵢ > 0 for every i ∈ supp(q).
   - **The weights are an exponential tilting of q.** On the relative interior of F_q, CE is differentiable. Slater's condition gives multipliers η ≥ 0 and ν with
     ln(π*ᵢ/qᵢ) + 1 = η(m̂ − λΣ̂π*)ᵢ + ν for i ∈ supp(q), and η(U(π*) − θ) = 0.
     So π*ᵢ = qᵢ·exp(η(m̂ − λΣ̂π*)ᵢ)/Z, with Z normalising.
   - The tilt is implicit, because π* appears on both sides. η = 0 exactly when the threshold does not bind, which is derivation 2. ∎
4. **Shift invariance.** Replace every return by Rₜ + a·1 (a scalar a), keep the same resample draws, and use a scheme under which each resample's mean shifts by a and its covariance is unchanged. Resampling dates or cells of the shifted data, or a parametric scheme located at the shifted mean with the same draws, all qualify.
   - On Δ, π′(m + a1) = π′m + a, so each π̂(b) is unchanged and each u(b) shifts by a.
   - Hence Ĝ⁻¹(r) shifts by a.
   - U shifts by a on Δ, so C(θ), and with it π*, are unchanged. ∎
   - This holds for identical draws only; it is not a statement about distributions.
5. **The MV limit** (uses A-1 and A-2).
   - (i) **u(b) ≤ U* for every b,** because π̂(b) ∈ Δ.
   - (ii) **The θ-limit.** Take θ ↑ U*. Each π*(θ) exists (derivation 1 with A-2) and lies in C(θ). Any limit point π̄ has U(π̄) ≥ U*, by continuity, so π̄ = π_MV under A-1. By compactness, π*(θ) → π_MV.
   - (iii) **The limit in terms of r.**
     - With the generalised inverse Ĝ⁻¹(r) := min{x : Ĝ(x) ≥ r}, Ĝ⁻¹(r) = ū for every r > (B − 1)/B. So the limit as r → 1 is **π*(ū), not π_MV**.
     - The two coincide if and only if ū = U*, that is, by A-1, if and only if some π̂(b) = π_MV. Whether that happens depends on the run.
     - Under literal resampling "without replacement" every resample is a permutation of the sample. Then m̃(b) = m̂, Σ̃(b) = Σ̂, every u(b) = U*, θ = U* for every r, and π* = π_MV: the method collapses to MV (§4, row "Section 7, Option A").
   - (iv) **If A-2 fails** (possible for CE2, whose q may have zero weights): for θ ∈ (U_q*, U*], C(θ) ∩ F_q = ∅, and the problem has no finite solution. ∎

### 7.3 Relations to PC-B7, PC-B4 and PC-B3

**Penalty form** (`VERIFIED-DERIVATION`, from derivation 3).
- If η > 0, the KKT conditions of derivation 3 are those of maximising U(π) − (1/η)·CE(π, q) over F_q.
- By D.7, CE(π, q) = ½(π − q)′Q⁻¹(π − q) + O(‖π − q‖³) with Q := diag(q), for qᵢ > 0.
- So, locally, EQ-AG-4 is MV utility with a quadratic penalty toward q in the Q⁻¹ metric.

**PC-B7 (anchored EPO; EQ-EPO-3 and EQ-ANC-1 in `S4_EQUATION_REGISTER.md`).**
- **Derivation** (`VERIFIED-DERIVATION`, algebra): EPO^a(w) = Σ_w⁻¹μ̃/γ maximises x′μ̃ − (γ/2)x′Σ_w x, which equals (1 − w)[x′s − (γ/2)x′Σ̃x] − (wγ/2)(x − a)′V(x − a) + (wγ/2)a′Va. That is MV utility with a penalty toward the anchor in the V metric.
- **Connection:** both shrink an MV solution toward an anchor, and q maps onto the anchor slot (6.9).
- **Differences:**
  - the metric is Q⁻¹ = diag(1/qᵢ) against V = diag(σᵢ²);
  - CE is not quadratic beyond second order, and it keeps πᵢ > 0 on supp(q);
  - EQ-AG-4's strength is set by θ, against B7's w from S47-D2;
  - B7 also shrinks correlations in Σ_w.
- **Classification:** overlapping, not conflicting (`INFERENCE`).
- **Implications:**
  - An anchor with zero weights narrows EQ-AG-4's universe (qᵢ = 0 excludes asset i permanently, 6.9) but not B7's.
  - Near-duplicate proposals would both count in the centroid until S414-OD-7 is decided after S4.16.

**PC-B4 (resampled efficient frontier; `S4_MVO_FAMILY.md` l. 206–231; EQ-REF-1).**
- **Shared ingredient:** resampled optima evaluated with the original inputs. The paper reviews this in §2.3 (pp. 489–490), and its own eqs. (19)–(20) use it.
- **Differences:**
  - B4 averages rank-associated portfolios, whereas EQ-AG-4 uses only the distribution of the resampled utilities to set θ;
  - B4 optimises along a frontier, whereas EQ-AG-4 uses a single λ.
- **Under B3-3**, EQ-AG-4's simulation step coincides with EQ-REF-1's step 1 (`INFERENCE`).
- **Large-T limit** (`VERIFIED-DERIVATION`, given B3-3 with i.i.d. draws, B fixed, A-1 and A-2; it uses the strong law of large numbers and Berge's maximum theorem, standard results whose candidate sources are not checked):
  - m̃(b) → μₑ and Σ̃(b) → Σ almost surely, so π̂(b) → π_MV and u(b) → U*;
  - hence θ → U* for every r, and π* → π_MV, by derivation 5(ii).
  - B4 shows the same limit numerically: long simulated samples approach MV (`S4_EQUATION_REGISTER.md` l. 458).
- **Classification:** complementary, with shared infrastructure (`INFERENCE`).

**PC-B3 (robust mean–variance; `S4_MVO_FAMILY.md` l. 178–204).** Four distinctions are kept apart:
1. **Decision mechanism.** B3 takes the worst case over its uncertainty sets. EQ-AG-4 evaluates at point estimates, with uncertainty entering only through θ.
2. **Declared risk objects.** B3 declares RO-8 (`S4_RISK_DEPENDENCIES.md` l. 106). EQ-AG-4 would declare the run's μₑ and Σ by ID, that is RO-1 or RO-2 (D2, D16).
3. **Upstream data the specifications permit to be shared:**
   - μ as CMA-based means (`S4_MVO_FAMILY.md` l. 187);
   - RO-8 on excess returns "as RO-1" (`S4_RISK_DEPENDENCIES.md` l. 87);
   - COV-7, which can feed RO-8, RO-1 and RO-2 (l. 174).

   Sharing is permitted, not required.
4. **Whether a particular implementation uses identical realised inputs:** not established (`OPEN`).

No equivalence between EQ-AG-4 and B3 is known, and none is claimed (`OPEN`).
- **Classification:** complementary in mechanism (`INFERENCE`).
- **Grouping:** the same point as for B7 applies, for S4.16.

### 7.4 BP-3: the resampling scheme (deferred)

**What the paper states** (`VERIFIED-SOURCE`, page images, 2026-11-24):
- p. 489 (in its review, §2.3): T observations drawn B times "without replacement", using bootstrap;
- p. 495: a random sample of size T from F̂(R);
- p. 496: "T × N" samples drawn B times from F̂(R), by bootstrap or Monte Carlo methods.

Whether rows or cells are drawn is unspecified, and Monte Carlo is not defined.

**Consequence:** the literal reading collapses the method to MV (7.2, derivation 5(iii)).

**Alternatives, recorded and not chosen:**

| Option | Generating distribution | Consequence |
|---|---|---|
| B3-0 | The literal "without replacement" (p. 489); cell-wise draws (a literal reading of p. 496's "T × N") | Not viable: either every u(b) = U* and the method collapses to MV, or the cross-asset covariance is destroyed |
| B3-1 | Dates with replacement under EQ-SCN-1 (S412-D6): rows of the standardised history, scaled by S10's σ and located at S9's μ | T is defined. μ uncertainty comes from bootstrapping history, contrary to the D12 line if that line governs |
| B3-2 | Block bootstrap of the same | As B3-1. The block length has S10 as its authority |
| B3-3 | Parametric: R ~ N(μₑ, Σ) i.i.d., T rows, the moments re-estimated | Matches PC-B4's convention (S47-D5). Treating it as one of the paper's "Monte Carlo" methods is an `INFERENCE`. It inherits F-3: T is undefined for EWMA or shrinkage Σ until S10/S11 define T_eff |
| B3-4 | μ uncertainty from S9's declared forecast-error model; Σ̃ held or re-estimated | Follows the D12 line. No S9 model exists yet |

**The D12 question.** Does the S414-D12 lead line (record l. 481: μ uncertainty from a declared S9 forecast-error model rather than from bootstrapping history) govern EQ-AG-4, and so require B3-4? `OPEN`.

**Disposition** (S414-OD-16, E-6, 2026-12-01):
- BP-3 and the D12 question are deferred: first to S9 (the forecast-error model) and S10/S11 (T_eff, block length; λ at S11), then to the owner.
- A deferral is a disposition, not a resolution.
- Whichever scheme is chosen will interpret or depart from the paper's text, and that departure will be recorded when BP-3 is decided.

**B, the number of resamples:** a declared parameter, with the owner or an ADR as its authority (`OPEN`). The paper states none (7.1).

### 7.5 Lane state and open items

- **Lane state:** not SPECIFIED. SPECIFIED waits for BP-3 (6.8). VERIFIED is blocked on source data (6.8).
- **Method-library status:** EXTRACTED, unchanged.
- **Scope:** no admission, evaluation or new script (6.8).
- **Open items, each with its destination:**
  - λ: S11 (S2 O7; ADR-0018);
  - the authority of r: `OPEN` *[2026-12-06]* (destination, S414-OD-17: decided together with BP-3 and the D12 question, S9 and S10/S11, then the owner; this r is Bera & Park's level in Ĝ⁻¹(r), not D8(c)'s computed r in 6.2);
  - μ only from S9;
  - BP-3 and the D12 question: deferred to S9 and S10/S11, then the owner (7.4);
  - B's authority: the owner or an ADR;
  - T_eff: S10, S11;
  - q in the anchor slot, with the permanent exclusion when qᵢ = 0: S4.10 (6.9);
  - A-2 under CE2: checked per run (derivation 5(iv)).

---

## 4. Open items and carry-forwards

| Item | Where it is settled | Note |
|---|---|---|
| Value of k | The owner or an ADR, before PC-E2's implementation admission (S414-OD-6) | A value may equal 0.75 only with a rationale independent of ANG (X-21); one form is a stated tolerance ("PC-E2 may give up at most X% of expected Sharpe") with its reasoning |
| Value of τ_P | The owner or an ADR, before admission (S414-OD-3) | Guidance (`INFERENCE`, illustrative arithmetic): the ratio of minimum variance to average asset variance is about 0.01 for 100 uncorrelated equal-volatility assets, about 0.21 at correlation 0.2, about 0.0068 for a universe whose least volatile instrument is a 1%-volatility fund among assets at 4–20%; it is 0 for a T < N sample covariance and tiny for nearly singular matrices. τ_P should sit well below the ratio set by the least volatile admissible instrument and well above numerical noise. Above 1.574 × 10⁻³, fixtures F1 and F4 need adjusting |
| Category-6 tolerances; cross-environment tolerance; M, M_max | 07 §3 defaults; T-15 (S414-OD-8) | ε (SCP convergence) is set together with ε_f, no looser than ε_f allows (`INFERENCE`) |
| T-15 parameters n₁, n₂, λ_max, η_rep, η_feas and the M grid | Fixed before T-15 runs (06 §2 rule 5) | — |
| Numerical safety margin for the positive-variance test | After T-6(viii) (S414-OD-10) | — *[2026-12-06]* F-2 from the Step B review, noted here by the owner's ruling of 2026-12-06 (D-B6-2 (a)): on the fixture R5, the operational test finds the lower estimate above the upper by 1.7 × 10⁻¹⁸ in binary64, so the declared runs stop at code 9 at operational step 2, although the exact form passes, and the exact form decides nothing (both §6.3). An instance for T-6(viii)'s margins and errors (§6.7.3). No change in Step B |
| Duplicate grouping rule and metric | After S4.16 (S414-OD-7) *[2026-12-07, S416-D2]* Scope: the grouping algorithm, representative, weighting, grouping metric (from those declared at S4.16), τ and its authority class. Specified before S4.23 and before the S12 deliberation specification needs it. Empirical calibration and evaluation: S7. A fixture parameter is not a production default. | SCH-18 (linkage), SCH-19 (distance measures) |
| Canonical configuration form; exactness flag; code names; ε_dup's name; contract versions | S4.20 | Until the canonical form is adopted, D8(b)'s reordering claim and S414-OD-14's tie rule stay conditional |
| Mapping of final-portfolio constraints onto risky mixes; reporting of soft constraints | S4.20 (D1) | `INFERENCE`: minimum-position and lot-size rules are non-convex; written as hard risky-mix constraints, they exclude PC-E2. S4_PLAN's S4.20 row lists their support as a candidate contract field |
| Lane `VERIFIED` entry condition; reason codes | S4.20 (ADR-0029; ADR-0030) | — |
| Section 7, Option A | Next S4.14 step | The owner picks the resampling scheme (BP-3): dates with replacement, a block bootstrap, or a parametric simulation (inherits F-3). "Without replacement" only permutes dates, leaves the sample moments unchanged and makes every resampled utility identical (`VERIFIED-DERIVATION`). BP-7 is pursued only under Option B *[2026-12-02]* Recorded in §3A. BP-3 deferred to S9 and S10/S11, then the owner (S414-OD-16, E-6). |
| T-6 validity fixtures | Before T-6 is written | The fixtures for rows 1a–9 (revision 5) exist only in the previous main chat's transcript, kept outside the repository; the derivations once pending are written in Appendix D |
| Verification | After Section 7 | Scratch V-1 … V-11, then `verification/s414_adversarial_diversifier.py`; tests of record T-1 … T-26 and the T-6 positive-variance tests (§6.7.3); none has run *[2026-12-02]* Reduced by S414-OD-16 (E-1 … E-5, E-8): the scratch V-list on C0/C1 fixtures. The tests of record T-1 … T-26 and the T-6 positive-variance tests go to S4.23 (E-9). The script is created only with the owner's Step C approval. *[2026-12-06]* Step B ran on the C0/C1 fixtures (run 2, 2026-12-04, after the owner's corrections C-1 … C-3 of that day, with V-8's report amended on 2026-12-06 by the owner's ruling D-B6-3 (b); scripts, outputs and report kept outside the repository), on E-8's exit V-list, which adds V-12 (D8(f), multiple stationary points; defined in the S4.14 technical supplement §6, 2026-11-23, also kept outside the repository): V-1 … V-5 and V-7 … V-12 PASS, V-6 EXCLUDED (E-3, E-8). On the owner's approval at the Step B review (2026-12-05), `verification/s414_adversarial_diversifier.py` reproduces the reviewed Step B values; any difference is a FAIL. One environment; the cross-environment tolerance stays `OPEN`. None of the tests of record has run. |
| S4.14 exit (S414-OD-16, E-0) | The owner, after Steps A–C | DONE when Section 7 is recorded (§3A); every open choice is listed with its destination; the reduced scratch check passes; and `verification/s414_adversarial_diversifier.py` reproduces its reviewed numbers. Basis: S4_PLAN's S4.14 Exit, "Contracts defined; open choices listed" *[2026-12-06]* Step A: §3A (2026-12-02). Step B: run and reviewed (Verification row). Step C: the script reproduces the reviewed numbers (PASS, 2026-12-06). From the Step B review: F-2, R5's declared runs stop at code 9 at operational step 2, was ruled by the owner on 2026-12-06 (D-B6-2 (a)): no change in Step B; V-3 and V-8 for R5 rest on runs labelled SUPPLEMENTARY, which never replace the declared code 9; F-2 is noted for S414-OD-10 (the numerical safety margin row above). O-1, V-8 reporting binding bounds by exact equality only, was ruled by the owner on 2026-12-06 (D-B6-3 (b)): V-8 also reports near-binding bounds, within ε_x = 10⁻⁶ but not equal, beside the exact test; this is reporting only, the verdict rule is unchanged, and Step C reproduces the amended report. S4.14 is not marked DONE here: the owner decides after checking S4_PLAN's S4.14 row (l. 468) and this section against the evidence. *[2026-12-06]* **DONE**, accepted by the owner on 2026-12-06 (S414-OD-17) after checking the four items against S4_PLAN's S4.14 row. Two open choices had no destination and were given one that day (7.5, the authority of r; the ε_Σ row below). DONE admits nothing, certifies nothing and runs no test of record; the lane stays below SPECIFIED. |
| Routed by S414-OD-16 (E-1, E-2, E-3, E-8, E-9) | S4.23, with S4.20; X-D4-L2 after S8's solver contract | Exact subproblem certification for C2 and C3; level-2 (X-D4-L2) end-to-end runs; V-6; the emulated V-9 codes (1b, 7 at level 2, 9, 10, 11); the tests of record T-1 … T-26, the T-6 positive-variance tests, and CERTIFIED under D8(j) |
| BP-3 and the D12 question (S414-OD-16, E-6) | Deferred: S9 and S10/S11, then the owner | A disposition, not a resolution (§3A 7.4). EQ-AG-4 stays EXTRACTED |
| B, the number of resamples | The owner or an ADR | The paper states none (§3A 7.1) |
| ε_Σ, the Σ-distance tolerance of D8(f) | Scratch: ε_Σ := ε_dup, a declared test parameter (S414-OD-16, E-5). D8(f): `OPEN` *[2026-12-06]* Destination (S414-OD-17): S4.16, with the duplicate grouping rule and metric (S414-OD-7) *[2026-12-07, S416-D2]* ε_Σ is settled at S4.16 as its own item (agenda D-5), independently of S414-OD-7. *[2026-12-07, S416-D5]* Form and class settled at S4.16 (`S4_CRO_CONTRACT.md` §11.3): d_Σ(w₁, w₂) ≤ ε_Σ·√v_s, with ε_Σ dimensionless; ADR-0024 §3 `fixed` for the declared diagnostic parameter; 07 §3 category 6. The value stays `OPEN`, with the category-6 defaults (l. 879); S4.20 names the parameter and S4.23 declares fixture parameters. The scratch setting ε_Σ := ε_dup remains a fixture parameter only. | — |
| Shared μₑ and Σ per problem and run: implementation contract | S4.20 (method contracts: inputs consumed by ID); S8 (run orchestration); 04 §1 (run manifest) | **Settled by owner decision S414-D2 (2026-11-17):** every consumer of a problem in a run uses the same μₑ and Σ, identified by ID. **Open, implementation only:** how the μₑ and Σ artefact IDs are assigned (content-addressed identity, S2 l. 35–36; S4_TAXONOMY §10), bound once per problem and run, recorded by each consumer, and checked, and how a mismatch is reported. ADR-0027 D3 (PROPOSED) states the one-model rule for the risk model (Σ, scenarios, factor model), not for μₑ. *[2026-12-07]* ADR-0027 r5 records the rule for μₑ in D3 point 9 (S42-D5); still PROPOSED, not accepted, decided at G4 |
| Lane runs in other users' installations | G8a (S8 architecture) | **Owner decision 2026-11-17: the owner authorises them** (ADR-0014; ADR-0017) |
| AI-assisted development | G8a, Developer Architecture Brief | **Proposal, not decided:** a developer requirement next to DR-1 … DR-11: tests built from specifications and primary sources (judge ≠ author, RQ-56), provenance and licence check at review, pinned dependencies, no repository or personal data sent to external services beyond an agreed policy |
| Solver contract | S8 (consolidation §4) | Primal point, multipliers for every constraint with sign conventions and cones, residuals, status, the dual objective D4 level 2 needs; a projection onto the second-order cone; an exact repair per linear W class |
| E-3 admission route | S4.21/G4 (HANDOFF §6 item 14) | D9 and D11 |
| PC-E2 at the CIO stage (owner decision ESC-2, 2026-12-02) | S4.16 (report contents); S12 (CIO protocol) | PC-E2 stays a weight candidate. The CIO also receives a deterministic contrast report: f, the assets driving the distance, the Sharpe ratio given up relative to the floor, the 6.5 blend diagnostic and the CRO report. Shown, never imposed as a constraint (6.5). Basis: ANG pp. 19–20 (RQ-16) |

---

## 5. Evidence status

| Kind | Items |
|---|---|
| Tests of record | **None has run**: T-1 … T-26 (with T-15, T-20a; T-20b now specified by S414-OD-12) and the T-6 positive-variance tests |
| Scratch, 2026-10-31 (previous main chat; scripts not kept) | P2 (two prototype enclosures, one prototype refusal); F1–F3 (exact feasibility in T-15); H1 (seed ordering); V3b (operational error ≤ 1.7 × 10⁻¹⁸ in 88 cases, one environment); carried forward: N1–N9, M1–M9, Q1–Q6, R1–R6, with R2's labels superseded by P2 |
| Scratch, 2026-11-17 (kept outside the repository with the owner's answers) | (1) Single start versus multi-start, synthetic N = 3, k = 0.75 for illustration only, exact SCP over a grid: in two cases the tangency start ended on a smaller peak (f = 0.0065 against 0.0156; 0.0084 against 0.0090). (2) Bera & Park Figure 2 from Michaud's Tables 2.1 and 2.4 (1997 manuscript): point C reproduced exactly, point A not (BP-7). (3) `s413_risk_dependencies.py` on a copy of the repository with the S414-D16 line and the S414-OD-11 note applied: PASS, counts unchanged. That copy used the draft label "S4.14 D16"; with the final text, which cites S414-D16, the checker's count of decision IDs found elsewhere rises from 32 to 33 and its other counts are unchanged (rerun on a copy with this package, 2026-11-22) |
| *[2026-12-06]* Scratch, 2026-12-04 (Step B, run 2, with V-8's report amended 2026-12-06; kept outside the repository), and its reproduction (Step C) | The reduced V-list on C0/C1 fixtures; every value that enters a test is exact in ℚ. V-1 … V-5 and V-7 … V-12 PASS, V-6 EXCLUDED (E-3, E-8); V-11: identical outputs from a second process. One environment (CPython 3.9.6, numpy 2.0.2, scipy 1.13.1, macOS arm64); the cross-environment tolerance is `OPEN`. `verification/s414_adversarial_diversifier.py` restates the fixtures inline and reproduces every reviewed output, verdict and report table, compared by sha256: PASS, 109 comparisons, 2026-12-06. Neither is CERTIFIED or a test of record |
| Derived and written out (`VERIFIED-DERIVATION`; Appendix D, 2026-11-20, corrected 2026-11-22) | D.1 bounds on the minimum variance; D.2 D4's correspondence, primal, dual and level 3, and (e) the support rule of D8(h) and (i) and (A4); D.3 the D8(c) bounds; D.4 D8(a) ascent and D8(d) start outcomes; D.5 D7's drag; D.6 fixtures F1, F2, F4 (exact); D.7 BP-4; D.8 Lemma C, common points and the shear bound; D.9 completeness within C₃. Scratch checks: `derivation_checks.py` (11 checks, all passing) and the audit's `audit_checks.py` (112 assertions on X1–X7, T11-1 … T11-9 and the root-isolation regressions R1–R7, exact except three grid comparisons, which are numerical consistency only; all passing, 2026-11-22, after the repair of its root isolation found in the final review of the same day), both kept outside the repository *[2026-12-02]* §3A 7.2, derivations 1–5, and 7.3's penalty form, B7 identity and large-T limit. |
| Derived, not independently verified | Carried from revision 7: validity and termination of R-1 and R-2; A1's proximity inequality; A2's single feasibility determination; Tier 2 values not lower bounds; the N = 2 rule beyond its step 2 (step 2 is in Appendix D.2(e)); the ensemble algebra. Rechecked in the read-only audit of 2026-11-21 (outside the repository); not written out here |
| Source claims checked | CPython `math.fsum`: the documentation (3.9 and current) and the 3.9 source comment in `Modules/mathmodule.c`, read 2026-11-21 (D8(b)) *[2026-12-02]* Bera & Park pp. 486, 489–490, 495–498 (eqs. (17)–(22), Figures 2–3), against page images of the owner's PDF (sha256 06ccf9f46738cdb5…), 2026-11-24 (§3A 7.1). |
| Source claims not rechecked | Neumaier & Shcherbina, Jansson, Rockafellar, Bonnans & Shapiro, Jobson–Korkie and Memmel (candidate sources, not checked); Bera & Park's eqs. (21)–(22), p. 496, as the source identity of EQ-AG-4 (D13): as stated in revision 7 (6.9) and not re-read against the source since, so unverified (no `VERIFIED-SOURCE` tag); the comparison of the Michaud manuscript's Tables 2.3–2.4 with the 2008 book's values in `verification/s47_resampled_frontier.py` (source inventory §27): not rechecked against the source, `OPEN` *[2026-12-02]* Bera & Park's eqs. (21)–(22) are now checked (row above). |

**Prototype evidence (revision 7, scratch, wording kept).** Scratch R2, rerun as P2 under these labels: an unreviewed prototype of D8(i) returned a *prototype enclosure (scratch)* on two fixtures. On the common problem the interval width was 1.1 × 10⁻³⁷, with an arc-stationary maximiser; on M1 it was 2.3 × 10⁻³⁶, with a maximiser on edge y = 0. Each interval lay above an independent dense-sweep lower bound by at most 2.4 × 10⁻⁷. The prototype returned a *prototype refusal (scratch)* on N5, for ND1. This shows that the proposed steps can be executed, and that they agree with an independent lower bound on these exact decimal inputs. It does not show that the prototype is correct, that the procedure is complete (that rests on a derivation), or that the ND2, ND4, non-zero-shear, closed-ellipse or double-root branches work, since none was exercised. It shows nothing about binary64 inputs, and it is not a certificate under D8(j).

---

## 6. Changes

- 2026-11-22: created under S414-OD-15 (owner authorisation), with the derivations (Appendix D), the two D8(i) corrections (owner, 2026-11-20), the corrections from the read-only audit of 2026-11-21 (owner instruction, 2026-11-22: D8(i) step 7's positive-nappe filter, (A4) in C₂ and C₃, Lemma C, the step-1 class check, the no-valid-α outcome, the T-10 and T-11 fixtures, D8(b)'s summation and `math.fsum` attribution, D5, D14 and T-15 wording, Appendix D numbering and references to committed material only), the dated S4.13 line (S414-D16) and RO-2 note (S414-OD-11), the RQ-09 note (S414-D10), the taxonomy note on re-entry (D10 follow-up), the C-08 correction note, the S4_PLAN, equation-register, issues-register and source-inventory entries, and the CHANGELOG entry.
- 2026-12-02: Section 7 recorded (§3A) under S414-D12 (Option A) and S414-OD-16 (2026-12-01); dated notes in the status line, §1, §2, 6.9, §4 and §5; EQ-AG-4 register notes; ANG issues BP-3 note; S4_PLAN note; CHANGELOG entry.
- 2026-12-06: Step C under S414-OD-16, on the owner's approval at the Step B review: `verification/s414_adversarial_diversifier.py`; dated notes in the status line, §4 and §5; verification README entry; S4_PLAN note; CHANGELOG entry.
- 2026-12-06: S4.14 DONE (S414-OD-17): status line; §2 row; dated notes in 7.5 (the authority of r) and §4 (the S4.14 exit row; the ε_Σ row); S4_PLAN status; methods-outline tracker; verification README; CHANGELOG entry.

---

## Appendix D. Derivations

*Written 2026-11-20 at the owner's request (S414-OD-15: every derivation written before the record is applied); corrected 2026-11-22 after the read-only audit of 2026-11-21, on the owner's instruction to implement its corrections. Numbered D.1–D.10 so as not to collide with the audit's Section 7, the worked example (6.8) (owner choice, 2026-11-22). Each subsection proves a claim that §3 tags `VERIFIED-DERIVATION`. Scratch checks: `derivation_checks.py` (its checks keep their labels 7.1–7.11, which predate the renaming) and the audit's `audit_checks.py` (cases X1–X7 and fixtures T11-1 … T11-9), kept outside the repository with the owner's drafts; they are consistency evidence, not tests of record. Writing D.8 and D.9 showed that two statements of D8(i) in revision 7 did not hold; the owner accepted the two narrow corrections on 2026-11-20 (Findings 1 and 2). The audit of 2026-11-21 found a missing feasibility filter in step 7, the unstated hypothesis (A4) and an unproved step, now Lemma C; the corrections are in D.2(e), D.8, D.9 (Findings 3 and 4) and §3.*

**Notation.** f(w) = (w − c)′Σ(w − c) unless stated; Σ ⪰ 0; ‖·‖_Σ is the seminorm √(x′Σx). W = {w : 1′w = 1, A_k w − b_k ∈ K_k, k = 1 … K} with closed convex cones K_k and dual cones K_k*. For linear W, W = {w : 1′w = 1, Aw ≤ b}.

### D.1 Bounds on the minimum variance (6.2; positive-variance test)

**Claim.** Let v_min = min over W of w′Σw and let G_W ≥ ‖w‖₁ for every w ∈ W. (a) For x̂ ∈ W, v_U := x̂′Σx̂ ≥ v_min. (b) For any x̂ ∈ ℝᴺ, θ ∈ ℝ and λ_k ∈ K_k*, with φ(w) = w′Σw, g = ∇φ(x̂) − Σ_k A_k′λ_k − θ1 and v_W = φ(x̂) − ∇φ(x̂)′x̂ + Σ_k λ_k′b_k + θ, the value v_L := v_W − G_W‖g‖_∞ satisfies v_L ≤ v_min.

**Proof.** (a) is the definition of a minimum. (b) Take w ∈ W. φ is convex (Σ ⪰ 0), so φ(w) ≥ φ(x̂) + ∇φ(x̂)′(w − x̂). Substituting ∇φ(x̂) = g + Σ_k A_k′λ_k + θ1 and using 1′w = 1,
∇φ(x̂)′w = g′w + Σ_k λ_k′(A_k w − b_k) + Σ_k λ_k′b_k + θ.
Each λ_k′(A_k w − b_k) ≥ 0, because A_k w − b_k ∈ K_k and λ_k ∈ K_k*. By Hölder, g′w ≥ −‖g‖_∞‖w‖₁ ≥ −G_W‖g‖_∞. Hence φ(w) ≥ v_W − G_W‖g‖_∞ = v_L for every w ∈ W, and so for the minimum. ∎

**Remarks.** If W's constraints include w ≥ 0, every w ∈ W has ‖w‖₁ = 1′w = 1, so G = 1. If lᵢ ≤ wᵢ ≤ uᵢ on W, then ‖w‖₁ ≤ Σᵢ max(|lᵢ|, |uᵢ|). The bounds are mathematical only when every number is exact and verified in ℚ (A0-X; (E0)–(E5)); evaluated in binary64 they are estimates (6.3).

### D.2 D4: Sharpe maximisation, the primal and the dual

**(a) Correspondence.** Under (A1)–(A3) and SR_max > 0: for w ∈ W with μₑ′w > 0, y = w/μₑ′w satisfies μₑ′y = 1, y ∈ cone(W) and y′Σy = w′Σw/(μₑ′w)² = 1/SR(w)². Conversely, y ∈ cone(W) with μₑ′y = 1 is y = τw with w ∈ W and τ = 1′y; τ > 0 because μₑ′y ≠ 0; then μₑ′w = 1/τ > 0 and SR(w)² = 1/y′Σy (w′Σw > 0 by (A3)). SR is continuous on the compact W, so SR_max is attained; since SR_max > 0 every maximiser has μₑ′w > 0, and maximising SR there is maximising SR². Hence v* = min (H) = 1/SR_max², and the maximisers correspond one-to-one through y = w/μₑ′w. ∎

**(b) The cone of a bounded linear W.** cone(W) ∩ {μₑ′y = 1} = {y : μₑ′y = 1, 1′y = τ, Ay ≤ τb, τ ≥ 0}. For τ > 0, y/τ ∈ W. For τ = 0 the conditions say 1′y = 0 and Ay ≤ 0, so y is a recession direction of W; W is bounded and nonempty, so y = 0, which μₑ′y = 1 excludes. ∎ Every exactly feasible (y, τ) therefore has value v_P := y′Σy ≥ v*.

**(c) Dual and weak duality (Σ ≻ 0).** With multipliers λ (free) for μₑ′y = 1, θ (free) for 1′y − τ = 0, ν ≥ 0 for Ay − τb ≤ 0 and κ ≥ 0 for τ ≥ 0,
L = y′Σy − λ(μₑ′y − 1) − θ(1′y − τ) + ν′(Ay − τb) − κτ.
At any primal-feasible point L ≤ y′Σy. Minimising over y, with u = λμₑ + θ1 − A′ν, gives y = ½Σ⁻¹u and the value λ − ¼u′Σ⁻¹u + τ(θ − b′ν − κ); the infimum over τ ∈ ℝ is finite only if κ = θ − b′ν, which needs θ ≥ b′ν. So every (λ, θ, ν) with ν ≥ 0 and θ ≥ b′ν has dual value v_D = λ − ¼u′Σ⁻¹u ≤ y′Σy for every feasible (y, τ), hence v_D ≤ v*. ∎

**(d) Level 3.** Setting ν := max(ν, 0) and then θ := max(θ, b′ν) makes any candidate dual-feasible, λ being free; with v_D > 0, SR_U := 1/√v_D ≥ SR_max, and an exactly feasible primal gives SR_L := 1/√v_P ≤ SR_max. With s = k·SR_U ≥ k·SR_max, every point of F_s satisfies SR ≥ k·SR_max (S414-OD-13). ∎

**(e) The support rule (D8(h) and (i), step 2) and (A4).** Assume (A2) and (A3), so every w ∈ W has v(w) := w′Σw > 0 and SR is continuous on the compact W.

*N = 3, W = Δ.* For a support I ⊆ {1, 2, 3} with Σ_II nonsingular, let z_I = Σ_II⁻¹μ_I. If z_I > 0, the candidate is w_I = z_I/1′z_I on I and 0 elsewhere.

1. **Every candidate is an attained Sharpe ratio, and it is positive.** w_I ∈ Δ. Σ_II z_I = μ_I gives z_I′Σ_II z_I = μ_I′z_I, so SR(w_I)² = SR(z_I)² = (μ_I′z_I)²/μ_I′z_I = μ_I′z_I (SR is invariant to positive scaling). Σ_II is positive semidefinite and nonsingular, hence positive definite, and z_I ≠ 0, so μ_I′z_I > 0 and μₑ′w_I = μ_I′z_I/1′z_I > 0. Hence every candidate value is at most SR_max², and if any candidate exists, SR_max > 0.
2. **If SR_max > 0, some candidate has value SR_max².** The maximiser set S* = {w ∈ Δ : μₑ′w ≥ SR_max·√v(w)} is nonempty, compact and convex (a second-order cone constraint with SR_max ≥ 0, intersected with Δ), so it has an extreme point w° (Minkowski's theorem). Let I be the support of w°, so w°_I > 0 and w° lies in the relative interior of the face Δ_I. Since SR_max > 0, μₑ′w° > 0, and SR is differentiable near w° because v(w°) > 0. As w° maximises SR on the relatively open face, the gradient of SR in the coordinates I is a multiple of 1_I: ∇_I SR(w°) = λ1_I. SR is positively homogeneous of degree 0, so Euler's identity gives w°_I′∇_I SR(w°) = 0, hence λ·1′w° = λ = 0. With v = v(w°), ∇_I SR(w°) = μ_I/√v − (μₑ′w°/v^{3/2})·Σ_II w°_I = 0, that is,

   Σ_II w°_I = (v/μ_I′w°_I)·μ_I. (∗)

   **Σ_II is nonsingular.** Suppose Σ_II d = 0 for some nonzero d ∈ ℝ^I.
   - By (∗), μ_I′d = (μ_I′w°_I/v)·w°_I′Σ_II d = 0.
   - Let a = 1′d and d̃ = d − a·w°_I, so 1′d̃ = 0.
   - d̃ ≠ 0. Otherwise d = a·w°_I with a ≠ 0, and Σ_II w°_I = 0 would give v = 0, against (A3).
   - For |t| small, w(t) := w° + t·d̃ (zero outside I) stays in the relative interior of Δ_I.
   - Then μₑ′w(t) = μₑ′w° + t(μ_I′d − a·μₑ′w°) = (1 − at)·μₑ′w°.
   - Likewise Σ_II w(t)_I = Σ_II w°_I + t(Σ_II d − a·Σ_II w°_I) = (1 − at)·Σ_II w°_I.
   - So v(w(t)) = w(t)_I′Σ_II w(t)_I = (1 − at)·w(t)_I′Σ_II w°_I = (1 − at)²·v, because w(t)_I′Σ_II w°_I = v + t(d′Σ_II w°_I − a·v) and d′Σ_II w°_I = 0.
   - For 1 − at > 0, SR(w(t)) = (1 − at)·μₑ′w°/((1 − at)·√v) = SR(w°).
   - So the nonzero segment {w(t)} lies in S* with w° in its relative interior, which contradicts the extremality of w°.

   **The candidate.** By (∗), w°_I = (v/μₑ′w°)·Σ_II⁻¹μ_I = (v/μₑ′w°)·z_I, with a positive factor. So z_I > 0 and w_I = w°: support I gives a candidate with value SR(w°)² = SR_max².
3. **Conclusion.** A candidate exists if and only if SR_max > 0. When one exists, SR_max² is the largest candidate value. So step 2 decides (A4) exactly, and finding no candidate establishes SR_max ≤ 0. Singular faces are skipped without loss.

*N = 2, W = {w(t) = (t, 1 − t) : t ∈ [t_lo, t_hi]}.*
- **Candidate values are attained and positive.** Endpoint candidates have μₑ′w_e > 0 by definition. The interior candidate w_z = z/1′z, with z = Σ⁻¹μₑ and 1′z > 0, has μₑ′w_z = μₑ′Σ⁻¹μₑ/1′z > 0 (μₑ ≠ 0, since 1′z > 0) and SR(w_z)² = μₑ′z.
- **If SR_max > 0, the maximum is a candidate.**
  - Let w* be a maximiser; then μₑ′w* > 0.
  - If w* is an endpoint, it is a candidate.
  - Otherwise w* is interior. As above, ∇SR(w*) = 0 on the cone, so Σw* = (v/μₑ′w*)·μₑ.
  - If Σ is nonsingular, w* = (v/μₑ′w*)·z with a positive factor, so 1′z > 0 and w* = w_z.
  - If Σ is singular, then Σ = ℓℓ′ (rank 1; Σ = 0 is excluded by (A3)), and √v(w(t)) = |ℓ′w(t)| is affine in t and nonzero on W. So SR(w(t)) is a ratio of affine functions whose denominator has constant sign on [t_lo, t_hi]. Its derivative therefore has constant sign, SR is monotone, and the maximum is at an endpoint. Skipping the interior candidate loses nothing.
- **Conclusion.** A candidate exists if and only if SR_max > 0, and SR_max² is the largest candidate value. ∎

### D.3 D8(c): the bounds behind code 11

Let r = max over w ∈ F_s of ‖Σ(w − c)‖_∞ and D₁ ≥ max over F_s of ‖w − c‖₁.

**(a)** For w ∈ F_s, by Hölder, f(w) = (w − c)′Σ(w − c) ≤ ‖w − c‖₁‖Σ(w − c)‖_∞ ≤ D₁·r. ∎
**(b)** For x = w − c, Σ² ⪯ λ_max(Σ)Σ (eigenvalues λᵢ² ≤ λ_max λᵢ), so f(w) = x′Σx ≥ x′Σ²x/λ_max = ‖Σx‖₂²/λ_max ≥ ‖Σx‖_∞²/λ_max. At a point attaining r, max over F_s of f ≥ r²/λ_max (Σ ≠ 0). ∎
**(c)** With 1′c = 1 (D6): r = 0 ⇔ Σ(w − c) = 0 for all w ∈ F_s ⇔ w − c ∈ null(Σ) ∩ 1^⊥ for all w ∈ F_s ⇔ F_s ⊆ Z; and for Σ ⪰ 0, f(w) = 0 ⇔ Σ(w − c) = 0. ∎
**(d)** F_s ⊆ W gives r_W ≥ r. For fixed j, w ↦ eⱼ′Σ(w − c) is affine, so |·| attains its maximum over a polytope at a vertex: on the simplex r_W = maxⱼ maxᵢ |eⱼ′Σ(eᵢ − c)|. **D₁:** ‖w − c‖₁ ≤ ‖w‖₁ + ‖c‖₁ ≤ G + ‖c‖₁, and lᵢ ≤ wᵢ ≤ uᵢ gives |wᵢ − cᵢ| ≤ max(uᵢ − cᵢ, cᵢ − lᵢ). ∎
**(e)** A solver's returned objective for a maximisation is attained at a returned point, so it bounds the maximum from below only; it cannot serve as r̄.
**(f)** If the exact form decided the positive-variance test, v_s = v_L ≤ v_min (D.1), so B ≤ τ_F·v_s implies max over F_s of f ≤ B ≤ τ_F·v_min. ∎

### D.4 D8(a) ascent and D8(d) start outcomes

**(a)** f is convex, so for w_{t+1} ∈ argmax over F_s of ∇f(w_t)′v: f(w_{t+1}) ≥ f(w_t) + ∇f(w_t)′(w_{t+1} − w_t) = f(w_t) + g(w_t), and g(w_t) ≥ 0 when w_t ∈ F_s (take v = w_t). If the returned point is in F_s and within η of the subproblem's maximum, the ascent holds up to η. ∎
**(d)** On Z, ∇f = 2Σ(w − c) = 0, so g = 0. For any w and v, by Cauchy–Schwarz in the Σ-seminorm, ∇f(w)′(v − w) = 2(w − c)′Σ(v − w) ≤ 2‖w − c‖_Σ‖v − w‖_Σ = 2√f(w)·‖v − w‖_Σ, which gives the stated bound on g. Under exact solves f does not decrease along the iterates (a), and f = 0 on Z, so a start with f(w₁) > τ_T·v_s ≥ 0 never reaches Z. ∎

### D.5 D7: financing drag

Hold the mix w at exposure e > 1, borrowing e − 1 at r_b. The return in excess of r_f is e(R_w − r_f) − (e − 1)(r_b − r_f), with mean e·μₑ′w − (e − 1)(r_b − r_f) and volatility e·σ(w). Dividing, SR(e) = SR(w) − (1 − 1/e)(r_b − r_f)/σ(w). For e ≤ 1 (lending at r_f) both mean and volatility scale by e, and SR is unchanged. ∎

### D.6 Fixture values (6.7.3)

For diagonal Σ = diag(σᵢ²) on the simplex, the Lagrange conditions give wᵢ ∝ 1/σᵢ², all positive, so v_min = (Σᵢ 1/σᵢ²)⁻¹. **F1:** v_min = 1/(100 + 25 + 100/9) = 9/1225 at (36/49, 9/49, 4/49); t = 10⁻⁸·(0.14/3) = 7/15,000,000,000. **F2:** v_min = 1/(10¹² + 2); t = 10⁻⁸·(2 + 10⁻¹²)/3 = 666,666,666,667/10²⁰. **F4 (M1):** at w = (20/241, 20/241, 201/241) all weights are positive and Σw has equal entries (1.3824/241 each), so w is stationary on the plane and, φ being convex, a minimiser; v_min = w′Σw = 864/150625 (the first two assets are identical, so the minimiser is not unique; the value is). t = 10⁻⁸·(0.0514/3) = 257/1,500,000,000,000. All checked in exact arithmetic. ∎

### D.7 BP-4: the second-order term of cross-entropy

Let π = q + δ with 1′δ = 0 and qᵢ > 0. Then πᵢ ln(πᵢ/qᵢ) = (qᵢ + δᵢ)(δᵢ/qᵢ − δᵢ²/(2qᵢ²) + O(δᵢ³)) = δᵢ + δᵢ²/(2qᵢ) + O(δᵢ³). Summing, with Σᵢδᵢ = 0: CE(π, q) = ½Σᵢ(πᵢ − qᵢ)²/qᵢ + O(‖δ‖³). Bera & Park's eq. (8) (p. 491) omits the ½ (BP-4). ∎

### D.8 D8(i): common points, Lemma C and the shear bound

**Setting.**
- **Chart.** w = (x, y, 1 − x − y) = e₃ + Bz, with z = (x, y) and B = [e₁ − e₃, e₂ − e₃].
- **Floor.** s = k·SR_max, with k ∈ (0, 1) and SR_max > 0 (A4).
- **Centroid.** 1′c = 1: c is a mean of mixes with 1′w = 1 (D5–D6).
- **The conic.** M = μₑμₑ′ − s²Σ, and q(x, y) = w′Mw. The quadratic part of q has matrix Q_s = B′MB (ND1: det Q_s ≠ 0).
- **The objective.** f = (w − c)′Σ(w − c), with chart gradient ∇f = 2B′Σ(w − c).
- **The stationarity polynomial.** h = det[∇f, ∇q] = f_x·q_y − f_y·q_x. It has degree ≤ 2, because ∇f and ∇q are affine.
- **Singular points.** A point p of the affine conic is singular if ∇q(p) = 0. Then Mp = 0: the in-plane gradient 2B′Mp vanishes, so Mp = γ1, and q(p) = γ·1′p = γ = 0.

**Lemma C.** If Mm = 0 for some m ∈ ℝ³, then μₑ′m = 0 and Σm = 0. The proof uses only Σ ⪰ 0, k ∈ (0, 1) and (A4); it does not use ND1 or (A3).

*Proof.*
1. Mm = 0 reads μₑ(μₑ′m) = s²·Σm.
2. m′Mm = 0 reads (μₑ′m)² = s²·m′Σm.
3. Suppose μₑ′m ≠ 0. For every v, multiplying identity 1 by v′ gives |μₑ′v| = (s²/|μₑ′m|)·|m′Σv|.
4. By Cauchy–Schwarz in the Σ-seminorm and identity 2, |m′Σv| ≤ √(m′Σm)·√(v′Σv) = (|μₑ′m|/s)·√(v′Σv).
5. So |μₑ′v| ≤ s·√(v′Σv) for every v. Every portfolio with positive variance has SR ≤ s, hence SR_max ≤ s.
6. But s = k·SR_max < SR_max, because k < 1 and SR_max > 0. The inequality in step 4 need not be strict; the contradiction is SR_max ≤ s < SR_max.
7. Hence μₑ′m = 0, and identity 1 with s > 0 gives Σm = 0. ∎

**Consequences.**
- (i) Every singular point p of the conic has μₑ′p = 0 and Σp = 0. F requires μₑ′w > 0, so p ∉ F.
- (ii) If det M = 0, then Σm = 0 for some m ≠ 0, so Σ is singular. For Σ ≻ 0 the conic is non-degenerate.

**Lemma A (as stated in §3).** Under ND1 and ND2, q = h = 0 has at most 4 distinct common points in ℂ² (complex points included). Counted with intersection multiplicity, the affine total is also at most 4.

*Proof.*
- **Reduction to common components.** By Bézout it suffices that q and h share no component. In the affine form, two plane curves with no common component meet in at most deg q·deg h ≤ 4 points. Projectively, the intersection multiplicities sum to deg q·deg h, and the line at infinity is not a component of q's homogenisation, because q has degree exactly 2 under ND1.
- **q irreducible over ℂ.** A shared component means h ∈ span(q), which ND2 excludes (h ≡ 0 included).
- **q reducible.** Then q = ℓ₁ℓ₂ is a product of two lines. ND1 makes the quadratic part nondegenerate, so the lines are distinct and not parallel.
- **Complex-conjugate lines.** If h vanishes on one line, it vanishes on the other (h has real coefficients). Then q divides h, so h ∈ span(q), excluded by ND2.
- **Real lines.**
  - On ℓ₁, ∇q = ℓ₂∇ℓ₁, so h|ℓ₁ = ℓ₂|ℓ₁ · det[∇f, ∇ℓ₁].
  - The first factor, ℓ₂ restricted to ℓ₁, is affine and non-constant, since the lines are not parallel.
  - The second factor is the derivative of f along ℓ₁. It is affine with slope 2e′Σe for the line's direction e.
  - If e′Σe = 0, then Σe = 0; then μₑ′e = 0, for q to vanish along ℓ₁; so Me = 0 and det Q_s = 0, against ND1. So the second factor is also non-constant.
  - Hence h|ℓ₁ is a non-zero quadratic, and ℓ₁ is not a component of h. The same holds for ℓ₂. ∎

**Lemma B (corrected statement).** Assume the Setting (k ∈ (0, 1), (A4), 1′c = 1), ND1, ND2 and **c′Σc > 0**. Then at most 12 of the shear values α = 0, …, 12 fail step 5, so a valid α exists.

*Proof.*
- **Notation.** After x = x′ + αy, write q = a₂y² + a₁(x′)y + a₀(x′) and h = b₂y² + b₁(x′)y + b₀(x′). The coefficients a₂ and b₂ are constants.
- **a₂ = 0: at most 2 values.** a₂ = (α, 1)Q_s(α, 1)′ is a quadratic in α. It is not identically zero, else Q_s = 0, against ND1.
- **What a failure means.**
  - With a₂ a non-zero constant, R = Res_y(q, h) vanishes at x′₀ exactly when q(x′₀, ·) and h(x′₀, ·) share a root. The formal-degree resultant is valid, because a₂ ≠ 0.
  - Also a₂h − b₂q = S₁₁y + S₁₀. So step 5 fails for such an α exactly when some root x′₀ of R has S₁₁(x′₀) = 0.
  - At such a root, S₁₀(x′₀) = 0 too. So h(x′₀, ·) is a multiple of q(x′₀, ·) (possibly zero), and the two share every root on the line x′ = x′₀.
  - Since q(x′₀, ·) has degree exactly 2, either (i) the line holds two distinct common points, or (ii) it meets a common point p where q and h both vanish to second order along the line. These mechanisms are exhaustive.
- **Case (i): at most 6 values.** Each of the ≤ 6 pairs of common points (Lemma A) fixes one direction, and each direction is matched by at most one α.
- **Case (ii), p smooth.** If p is a smooth point of q, the line is q's tangent at p, which is one direction: at most 1 value per common point, so at most 4.
- **Case (ii), p singular.** If p is a singular point of q (Mp = 0), q vanishes to second order along every line through p, so the line must be tangent to h at p.
  - Differentiating h = f_x·q_y − f_y·q_x and using q_x(p) = q_y(p) = 0 gives ∇h(p) = J∇f(p), with J = [[q_xy, −q_xx], [q_yy, −q_xy]].
  - det J = q_xx·q_yy − q_xy² = det Hess(q) = 4·det Q_s ≠ 0 (ND1; Hess(q) = 2Q_s).
  - So h is smooth at p unless ∇f(p) = 0.
- **∇f(p) = 0 is excluded.**
  - ∇f(p) = 2B′Σ(p − c) = 0 means Σ(p − c) = γ1 for some γ.
  - With d = p − c, 1′d = 0 (1′p = 1′c = 1), so d′Σd = γ·1′d = 0. Hence Σd = 0 (Σ ⪰ 0), that is, Σp = Σc.
  - Lemma C gives Σp = 0, because Mp = 0. So Σc = 0 and c′Σc = 0, against the class condition.
  - So at a singular point h is smooth, and only its tangent direction fails. The singular point is one of the ≤ 4 common points, so this case is already counted among the ≤ 4.
- **Total.** At most 2 + 6 + 4 = 12 < 13 values fail. ∎

**Finding 1 (a further class condition is needed; c′Σc > 0 suffices).** Under ND1 and ND2 alone, the claim fails.
- **The family.** Let Σ be singular with null vector n, 1′n ≠ 0, μₑ′n = 0, and c = n/1′n.
  - Then Mc = 0, so c is the singular point of a degenerate floor conic, and ∇f(c) = 0 (as at every c).
  - So q and h both vanish to second order along every line through c.
  - For every α with a₂ ≠ 0, the line x′ = x′_c gives q(x′_c, ·) = a₂(y − c_y)² and h(x′_c, ·) = b₂(y − c_y)².
  - So R(x′_c) = 0 and S₁₁(x′_c) = a₂(−2b₂c_y) − b₂(−2a₂c_y) = 0.
  - So every α fails, for every member of the family.
- **Scratch evidence.**
  - `derivation_checks.py`, check 7.11: 20 of 20 random members, all 13 values fail.
  - Audit check X2: an exact member that also meets ND1, ND2 and (A2)–(A4): Σ = [[1, 2, 0], [2, 4, 0], [0, 0, 1]], μₑ = (1, 2, 3/4), k = 4/5, c = (2, −1, 0). 0 of 13 values pass.
- **The condition is sufficient, not necessary.** By Lemma B's proof, the singular-point failure needs Σc = 0. An instance with Σc = 0 but μₑ′c ≠ 0 can still have valid shears. Audit check X3 (the same Σ, μₑ = (1, 1, 3/4), c = (2, −1, 0)) has all 13 values passing. C₃ refuses such an instance as OUT_OF_CLASS; that is a conservative refusal, not an error.
- **When it binds.** If c ∈ Δ (for example, when every proposal is long-only), (A3) gives c′Σc ≥ v_min > 0, and the condition holds automatically. A supplied fixture c satisfies 1′c = 1 but may lie outside Δ.
- **Correction (owner, 2026-11-20; placed at step 1 on 2026-11-22):** "c′Σc > 0, verified exactly" is a class condition of C₃ in D8(i), checked at step 1; otherwise NOT_CERTIFIED(OUT_OF_CLASS).

### D.9 D8(i): completeness within C₃

**Theorem.**
- **Hypotheses.** C₃'s conditions: N = 3; W = Δ; A0-X; k ∈ ℚ ∩ (0, 1); (A2); (A3); (A4); ND1; ND2; ND4; c′Σc > 0 (with 1′c = 1 by definition). s = k·SR_max.
- **Candidates:**
  - (step 6) the real common points of q and h in Δ with μₑ′w > 0;
  - (step 7) the roots of q on the edges of Δ with μₑ′w > 0; an edge on which q vanishes identically contributes none;
  - (step 8) the vertices eᵢ with μᵢ > 0 and q(eᵢ) ≥ 0.
- **Conclusion.** Every candidate lies in F. The maximum of f over F is attained and equals the largest value of f over the candidates. In particular, at least one maximiser of f over F is a candidate.
- **What the theorem does not say:**
  - It does not say that every maximiser is a candidate. A maximiser that is not an extreme point of F, for example inside a flat family along null(Σ) ∩ 1^⊥, need not be one.
  - The candidates attaining the maximum are candidate maximisers, not the maximiser set.
  - ND4 concerns the computation (step 10) and is not used in the proof.

*Proof.*

**(1) Geometry of F.**
- s > 0 by (A4) and k > 0, and v(w) > 0 on Δ by (A3).
- F = {w ∈ Δ : μₑ′w ≥ s‖L′w‖₂} is compact and convex: Δ is compact, and the second-order cone constraint is closed and convex.
- F = Δ ∩ {q ≥ 0} ∩ {μₑ′w > 0}:
  - if w ∈ F, then μₑ′w ≥ s√v(w) > 0, and squaring gives q(w) ≥ 0;
  - conversely, μₑ′w > 0 and q(w) ≥ 0 give μₑ′w ≥ s√v(w).
- The positive-nappe condition selects a closed component. On Δ, the set {q ≥ 0} is the union of two closed sets, {μₑ′w ≥ s√v} and {μₑ′w ≤ −s√v}. They are disjoint on Δ, because μₑ′w = 0 there would force v(w) = 0, against (A3).
- F is two-dimensional. The maximum-Sharpe point has SR = SR_max > s (k < 1 and (A4)). SR is continuous on Δ, so a relative neighbourhood of that point in Δ lies in F.

**(2) A maximiser at an extreme point.**
- f is convex and continuous, and F is a nonempty compact convex set, so f attains its maximum on F.
- By Minkowski's theorem, a maximiser w* is a convex combination Σⱼλⱼeⱼ of finitely many extreme points of F.
- Then f(w*) ≤ Σⱼλⱼf(eⱼ) ≤ maxⱼ f(eⱼ) ≤ f(w*), so some extreme point of F is a maximiser.
- The same statement is Rockafellar, *Convex Analysis*, Corollary 32.3.2; that citation is recalled and not checked against the source, and the argument here does not depend on it.

**(3) Extreme points on an edge.** Let e be an extreme point of F in the relative interior of an edge E of Δ.
- If q(e) > 0, then, since μₑ′e > 0, a segment of E around e lies in F, so e is not extreme. Hence q(e) = 0 and μₑ′e > 0.
- If q|E is not identically zero, e is a root of q|E with μₑ′e > 0: a step-7 candidate.
- If q|E ≡ 0, then μₑ′w ≠ 0 on E (A3), so it has one sign there.
  - If positive, E ⊆ F, and e is the midpoint of a segment of E inside F, so it is not extreme.
  - If negative, E ∩ F = ∅.
  - Either way, such an edge contributes no extreme point other than its endpoints, which are vertices.
- A vertex of Δ that lies in F is an extreme point of F with μᵢ > 0 and q(eᵢ) ≥ 0: a step-8 candidate.

**(4) Extreme points in the relative interior of Δ.**
- Such a point e lies on the relative boundary of F (otherwise a neighbourhood of it lies in F), so q(e) = 0 and μₑ′e > 0.
- It is not a singular point of the conic: a singular point p has μₑ′p = 0 (Lemma C, consequence (i)).
- So ∇q(e) ≠ 0, and near e the relative boundary of F is the smooth curve q = 0, whose nearby points are in F.
- If e maximises f over F, it maximises f along this curve locally. So the Lagrange condition ∇f(e) ∥ ∇q(e), that is, h(e) = 0, holds, and e is a step-6 candidate.
- This covers closed arcs, which have no endpoints.
- An arc's endpoints lie on ∂Δ, so they are step-7 edge roots or step-8 vertices.

**(5) Conclusion.**
- Every candidate lies in F. Step-6 and step-7 candidates are in Δ with q = 0 and μₑ′w > 0, and step-8 vertices have μᵢ > 0 and q(eᵢ) ≥ 0. So the maximum over the candidates is ≤ the maximum over F.
- By (2), some extreme point of F is a maximiser. By (3)–(4), an extreme point of F that maximises f is a vertex in F (step 8), a step-7 root or a step-6 point. So the maximum is attained at a candidate, and equality follows.
- The step-6 candidates are finitely many (Lemma A).
- Step 6 can compute them, because a valid α exists (Lemma B). For that α, each real root x′₀ of sqf(R) gives the unique common point y₀ = −S₁₀(x′₀)/S₁₁(x′₀) on its line. ∎

**Finding 2 (revision 7's step 7 was wrong).** Revision 7 stated that, under ND1, the edge polynomial cannot vanish identically.
- **Exact counterexample** (`derivation_checks.py` check 7.9; audit check X1):
  - Σ = [[1, 2, 0], [2, 4, 0], [0, 0, 1]], μₑ = (1, 2, 3/4), k = 4/5, c = (⅓, ⅓, ⅓). So SR_max = 5/4 and s = 1.
  - On the edge from e₁ to e₂, μₑ′w = 2 − t = √v(w), so SR ≡ 1 = s and q ≡ 0 there.
  - det Q_s = −9/16 ≠ 0, so ND1 holds; c′Σc = 10/9 > 0.
- **Why the conic is degenerate.** q can vanish on a whole line only if the conic is degenerate. The conic matrix is T′MT with det T = ±1, so this means det M = 0, which needs Σ singular (Lemma C, consequence (ii)).
- **Completeness is unaffected.** Here μₑ′w > 0 on the edge, so the edge lies on the floor boundary and is part of F. f is convex along it, and its endpoints e₁ and e₂ are vertex candidates (μᵢ > 0, q(eᵢ) = 0).
- **The negative nappe.** When μₑ′w < 0 on such an edge, the edge lies on the reflected cone μₑ′w = −s‖L′w‖₂ and is outside F. Its vertices have μᵢ < 0, and step 8 excludes them. Audit check X5 (the same Σ, μₑ = (−1, −2, 2), k = 1/2, so SR_max² = 4 and s = 1) is exact.
- **Numerical consistency only.** `derivation_checks.py` check 7.10 finds, on 241 instances, no point of a dense grid on F above the candidate maximum. The check is one-sided: it does not test whether the candidate maximum exceeds the maximum over F.
- **Correction (owner, 2026-11-20; classification by the sign of μₑ′w added 2026-11-22):** an edge polynomial that is identically zero (possible only for singular Σ) contributes no candidates beyond its endpoints. The edge is on the floor boundary if μₑ′w > 0 on it, and outside F if μₑ′w < 0.

**Finding 3 (step 7 lacked a feasibility filter; audit of 2026-11-21).** Step 7, as written on 2026-11-20, kept every root of q on an edge. A root with μₑ′w < 0 lies on the reflected cone and is not in F, so step (5)'s "every candidate lies in F" failed.
- **Exact counterexample** (audit check X4): Σ = I, μₑ = (1, −1, 1/10), k = 9/10, c = e₁.
  - SR_max² = 101/100 and s² = 8181/10000. ND1, ND2, (A3) and (A4) hold, and c′Σc = 1.
  - On the edge w(t) = (1 − t, t, 0), q(t) = 1819/10000 − (11819/5000)·t + (11819/5000)·t².
  - Its root t₀ ∈ (1/2, 1) has μₑ′w = 1 − 2t₀ < 0 and f(w(t₀)) = 2t₀² > 1.678.
  - On F, μₑ′w ≤ (9/10)w₁ + 1/10 and ‖w‖₂² ≥ w₁² + (1 − w₁)²/2. So every w ∈ F satisfies g(w₁) ≥ 0, where g(x) = (9x/10 + 1/10)² − s²(x² + (1 − x)²/2) = −(8343/20000)x² + (9981/10000)x − 7981/20000.
  - g′(x) = (9981 − 8343x)/10000 > 0 on [0, 1], and g(0) < 0 < g(1). So g has a single root x* on [0, 1], with g < 0 below it, and every w ∈ F has w₁ ≥ x* > 0.5074.
  - Hence max over F of f = max (1 − w₁)² + w₂² + w₃² ≤ 2(1 − x*)² < 0.4853.
  - The exact rational brackets for t₀ and x* are in the check.
- **Consequence.** Keeping the root would make f_L exceed the true maximum.
- **Correction (owner instruction, 2026-11-22):** step 7 keeps only roots at which μₑ′w > 0, and classifies an identically zero edge by the sign of μₑ′w.

**Finding 4 ((A4) and Lemma C; audit of 2026-11-21).**
- **(A4).** (A4) was used but not stated in C₂, C₃, Lemma B or the Theorem:
  - s > 0 and SR_max > s in (1);
  - SR_max > s in Lemma B;
  - Euler's identity in D.2(e).
  It is now stated. Step 2 decides it exactly (D.2(e)): if no support gives a candidate, SR_max ≤ 0, and the computation returns NOT_CERTIFIED(OUT_OF_CLASS) (audit check X6).
- **Lemma C.** The last case of the singular-point argument of 2026-11-20, and step (4), relied on "null(M) ⊆ null(Σ) ∩ μₑ^⊥", which was asserted without proof. Lemma C proves it. Audit check X1 has a singular point p = (2, −1, 0) with Σ(p − c) ≠ 0, outside the case analysis of 2026-11-20, where μₑ′p = 0 holds by Lemma C.

### D.10 What these derivations do not cover

**What they prove.** The stated mathematical claims, under the stated conditions.

**What they do not verify:**
- any implementation; the tests of record T-6, T-10–T-12 and T-15 do that;
- any binary64 computation (A0-X).

**Status of the scratch checks** (`derivation_checks.py`; the audit's `audit_checks.py`):
- They use constructed and random instances.
- `audit_checks.py`: its assertions are exact (rational arithmetic, root isolation validated against exact Sturm counts, certified signs), except three grid comparisons, which are numerical diagnostics. The decisive facts X1–X7 rest on exact assertions only. The T-11 fixtures run an unreviewed reference prototype: its refusals, candidate sets and rational candidate values are checked exactly; its values at irrational candidates are taken at points of isolating intervals, not as certified enclosures, and are compared with a grid only numerically.
- `derivation_checks.py`: mostly binary64 (check 7.6 and part of check 7.9 use exact arithmetic), so numerical consistency evidence; its grid comparison, check 7.10, is one-sided.
- The shear check on random instances does not stress the bound of 12, which rests on the proof.

**Limits of the theorem:**
- It identifies the maximum value and at least one maximiser. It does not enumerate all maximisers, so S414-OD-14's tie rule cannot be applied to the candidate list alone.
- A candidate lying exactly on the boundary of Δ at irrational coordinates cannot be resolved by interval refinement, and is refused under ND4 (PRECISION). An exact zero test would certify some such instances, but none is specified.

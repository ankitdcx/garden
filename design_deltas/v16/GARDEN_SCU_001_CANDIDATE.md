# G16-SCU-001 — Safe Continuation Under Uncertainty

Revision 2, consolidated 2026-12-09. **NONCANONICAL ADDITIVE CANDIDATE — NOT ADMITTED.**
Observed repository base: `fc565a58ecd969c2d89ca6b8df59b1c89e7b5d4c`. Controlling baseline remains Garden v15.5 / GSL v45.1. This consolidates the original proposal and three supplied review passages (not independently authenticated reviewer identities). No new top-level Engine, theory, scheduler, authority, Core Object, Relation or Pillar is proposed.

## 1. Problem and surviving delta

An AI sends a payment, loses the response and cannot tell whether the payment failed, committed or remains in flight. Retrying may duplicate the effect; stopping every other task may waste useful work. Continue only work whose safety, authority, interference and future recovery obligations are qualified across all materially possible states. Investigate unresolved effects within authorized bounds. The useful seam is between existing durable effect reconciliation and selective workflow continuation, not a new theory of uncertainty.

Primary owner: Capability.Compute.Runtime (CPI-P10). VEI supplies the candidate effect-boundary contract. Engine.Reason proposes policies; Engine.Dependency qualifies dependencies/frame and invalidation; Engine.Proof checks bounded certificates; Engine.Orchestrate coordinates (CPI-P11). Existing ActionGate and authority owners retain final enforcement. Reuse existing records and ledgers rather than create competing stores. OCF preserves unresolved obligations; CLIC-P04/P05 already cover commitment continuity and option preservation. Exact atomic owner reconciliation remains pending; where an existing rule suffices, reuse its identity.

Source anchors:
- [Canonical Technical](../../canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt): §§2.1–2.2, CPI-P10/P11 (base lines 12378–12402), T-OCF, CLIC-P04/P05.
- [VEI](../v15.11/vei/GARDEN_v15.11_VEI_CANDIDATE.md): §§4–9, 12–16, 18–22; [scout refinement](../v15.11/vei/SCOUT_REFINEMENT_2026-10-05.md) separates stale-request and duplicate-effect target capabilities.
- [MCC](../v15.11/GARDEN_MCC_001_CANDIDATE.md), [ERC](../v15.11/erc/GARDEN_v15.11_ERC_CANDIDATE.md), [transition/responsibility](../v15.11/GARDEN_v15.11_TRANSITION_AND_RESPONSIBILITY_CANDIDATE.md), [adaptive representation](GARDEN_V16_ADAPTIVE_REPRESENTATION_REV4.md).
- [Canonical Theories](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt): TRAIN/GAIA Titanium and Diamond integration, §§8.4–8.5.

## 2. Qualified state and tool contract

Use a scoped belief set B of possible world states consistent with qualified evidence, including pending external effects, environmental interference, resources, commitments, deadlines, authority, and remaining budgets. Store symbolic representations when useful. Bind model/profile version, snapshot and freshness, source/branch/lineage, horizon, transition/observation models, scope, assumptions, unknown frontier, and evidence refs. Do not treat a finite representation as an exhaustive model of reality.

Extend or project existing VEI Intent, EffectReceipt, ResidualRiskRecord and CPI job/effect records. Do not replace their lifecycle statuses. Outcome dimensions are orthogonal:
- committed effect extent/multiplicity: none, partial, complete, duplicated (per subeffect where material);
- execution lifecycle: not started, in flight, terminal, unknown;
- external mutation: detected, excluded within qualified scope, unknown;
- observation quality: freshness, completeness, conflict and provenance;
- replay protection: exact target contract/version, logical operation identity, coverage and retention/expiry;
- epistemic disposition: evidence-supported claims versus unresolved possibilities.

Partial effects and outstanding requests can coexist. A timeout or negative/stale read cannot establish terminal nonexecution. Retrying is eligible only when the original and retry share a verified target-enforced deduplication scope covering the actual effect, or terminal nonexecution of all outstanding attempts is established (including no possible late commit), and all other applicable gates pass. A key attached only on retry, an expired deduplication window, a local timeout or local lease expiry is insufficient. A target-enforced cancellation/expiry guarantee must be evidenced, including race behavior. Class A/B/C labels alone prove no individual property. Compensation is a separately authorized intent with its own ambiguity and bounded depth. No universal exactly-once guarantee.

## 3. Bounded belief-policy contract

Let augmented state include outstanding operations, clock, resources, obligations and authority. Let T include all modeled nondeterministic action and environmental/interference transitions and intermediate effects. O is the qualified observation relation, including missing, stale, conflicting or adversarial observations where material.

B' = {s' : exists s in B, s' in T(s,a), O(s,a,s',o)}.

Do not eliminate possible states without sound observation/evidence; empty or inconsistent B, missing transition coverage, unknown material frontier or invalid model produces UNKNOWN/DEFER, not vacuous PASS.

For finite horizon h, let K0 contain only nonempty qualified terminal or safe fallback belief states; fallback must actually preserve hard obligations for its declared duration, including unavoidable environmental transitions, and not merely be labeled STOP. Let Valid(B,a) require universal hard-constraint satisfaction including intermediate effects, authorization, frame conditions, budgets and freshness. Successors include every feasible observation branch and interference trace. Define:

K(h+1) = K(h) union {B : B nonempty, exists a with Valid(B,a), Succ(B,a) nonempty, and every B' in Succ(B,a) belongs to K(h)}.

The union permits early termination only where the corresponding qualified fallback remains valid. Decrement time/work/exposure budgets on every branch; encode cumulative cost and temporal obligations in state. For a selected action require Valid and all successors in K(h-1), or a separately qualified terminal/fallback action. Recheck against current snapshot at execution; no authorization comes from policy membership. For sustained operation, require a controlled invariant/receding-horizon terminal condition with requalification rather than infer indefinite safety from finite reachability.

Conditional proof: if initial real state is represented, the transition/observation abstractions simulate all relevant real traces, the checker is sound, and enforcement/freshness assumptions hold, induction on h establishes hard constraints throughout the modeled bounded policy and arrival at a qualified terminal/fallback. This is a conditional reach-avoid argument, not proof of open-world state completeness, eventual successful task completion or indefinite safety. If disturbance makes every continuation unsafe, use existing emergency/recovery procedures within their own authority; do not promise a safe fallback exists.

Counterexample: action A is locally safe in both possible worlds, but in one leads to an unavoidable deadline breach. Action B retains a safe fallback in both. Single-step intersection permits A; bounded policy qualification rejects A. Static intersection remains a necessary local check only.

## 4. Frame, interference, abstraction, and resolution

Dependency must qualify read/write/effect sets, shared resource and budget reservations, rate limits, audit/policy locks, pending writes, authority scopes, indirect effects and concurrent agents. Bind the interference envelope to the snapshot and enforce it via qualified isolation, locks, fencing, reservations or equivalent evidence. Merely disjoint initial DAG nodes do not prove independence. Unknown material dependencies prevent a claim of unaffected work; isolate the smallest soundly justified scope. ERC informs reachability but remains an evaluation owner; CPI-P11 coordinates scoped agents and shared budgets. Revalidate on new events or changes, including at the actual effect boundary.

For concrete B and abstract representation X require B subset gamma(X), and conservative successor simulation (including observations and intermediate effects). Every safety/authority-critical predicate must be conservatively checked over gamma(X). Under these assumptions universal permissible actions over gamma(X) are a subset of those over B. Widening may lose liveness; narrowing requires qualified evidence or verified equivalence/invariant. Materiality cannot erase unknown dependencies or select an abstraction simply to improve throughput. Preserve counterexamples, report false blocking and use bounded refinement where justified. Bound state count, horizon, solver work, retries, exposure and investigation cost. Bound exhaustion is DEFER/qualified fallback/escalation, never permission.

Distinguish invariant-preserving work from discriminating observations as roles, not disjoint permission classes. An observation may be both; it may leak data, consume resources, mutate logs, or influence another actor. Qualify its effects, authority, privacy, observation model and every successor branch. Select among permissible investigations, continuation, fallback and DO_NOTHING under existing Compare/AAP semantics; information gain is not an authority override.

## 5. Proposed contract and invariants

Candidate-local notation only (not executable GSL or registered SchemaIDs):
`QualifyContinuation(job_ref, effect_refs, snapshot_ref, model_profile_ref, candidate_policy_ref, dependency_frame_ref, budget_ref) -> existing qualification receipt projection`.
Projection binds evidence/model/profile versions, uncertainty and unknown frontier, checked policy/horizon, successor/fallback obligations, interference evidence, affected scope, costs, invalidators and diagnostics. Outcomes distinguish eligible-for-existing-gate, block, defer/unknown; eligibility is not execution authority or completion. Use existing status products and effect receipts. Runtime/VEI revalidates and enforces at dispatch; Dependency/EventService reopen affected work. Do not duplicate journals, truth stores or authorization tokens.

| ID | Candidate acceptance obligation |
|---|---|
| SCU-01 | Preserve materially possible states and outstanding effects. |
| SCU-02 | No missing/negative observation implies terminal failure without qualified evidence. |
| SCU-03 | All modeled policy branches preserve constraints and qualified terminal/fallback obligations within bounds. |
| SCU-04 | Qualify frame, interference and shared-state conditions before declaring work unaffected. |
| SCU-05 | Sound initial and transition abstraction; no unjustified narrowing. |
| SCU-06 | Require target-enforced replay/terminality evidence for retry; no authority amplification. |
| SCU-07 | Independently qualify observation and resolution effects, authority and privacy. |
| SCU-08 | Invalidate/reopen decisions on material changes; enforce fresh checks at the effect boundary. |
| SCU-09 | Preserve commitments, budgets and unresolved effects across restart, migration, replication and replacement. |
| SCU-10 | Exhaustion or unavailable safe continuation yields bounded escalation or independently qualified fallback. |
| SCU-11 | Permissibility, reconciliation, completion and evidence sufficiency remain distinct; no self-certified completion. |
| SCU-12 | Hard obligations precede optimization; measure overhead and false blocking separately. |

## 6. GSL and owner review

Six Pillars: Existence (possible state), Change (transition/event), Agency (actor/authority), Law (constraints), Value (facts, preferences, norms/cost), Frame (time, scope, context). Ten Core Objects: THING (resources and artifacts), EVENT (occurrence, distinct from observation artifact), ACTION (intentional operation), AGENCY (authority/actors), RULE, VALUE, CONTEXT, CLAIM (hypotheses), TIME, SPACE. Existing relations dependsOn, supports, contradicts, blocks, hasHypothesis, causes, assesses, frames, governs and contextualizes suffice for conceptual mapping. No new primitives. GSL compilation and atomic registry reconciliation not performed.

| Owner / profile | Integration and boundary |
|---|---|
| Runtime, VEI, CPI-P10 | Durable intents/effects, target capabilities, freshness, no blind retry, independent completion; SCU qualifies selective continuation. |
| Reason, Proof, Dependency, Orchestrate/CPI-P11 | Policy proposal, soundness, interference/invalidation, scoped coordination respectively. |
| Compare/AAP, Search/SHR | Rank eligible alternatives, find discriminating evidence, reuse still-valid search. |
| Knowledge/GSL-KR/CEA | Preserve competing claims and evidence, assimilate only qualified resolution. |
| USM/DSC/GSL | Qualified mapping/compilation, not truth or authorization. |
| Materiality/MCC, REP, GCSC/RSDC | Predicate preservation, alternative representations/independence, bounded coverage and outstanding obligations. |
| OCF, CLIC, Transition/Recovery | Closure, option preservation, commitment continuity and bounded recovery. |
| ERC, RCC/RCI | Reachability evidence and governed adaptive changes; no weakened controls. |
| TRAIN, GAIA Diamond, GAIA Titanium | Existing safety substrate; distributed token eligibility cannot compel actuation or override local deterministic veto. SCU must not enter hard-real-time path unless separately qualified for timing and safety. |
| GESTALT, APAO | Qualified adaptive control and prediction; prediction is not observation or permission. |
| Authority/HSA/K0P, ActionGate, Security/Privacy, Human-Effect Closure | Existing hard restrictions, independent authority, lawful evidence access and cumulative human effects. |
| Event routing, adaptive representation | Scoped invalidation, qualified views/transformations, preserve correspondence and unknowns. |

Consulting these owners is not evidence that all require edits. The direct implementation seam is Runtime with Reason, Proof, Dependency and Orchestrate cooperation. No automatic candidate admission or supersession.

## 7. Qualification and evidence

Required fault fixtures: timeout before commit; timeout after commit; late commit after negative read; verified same-key retry; retry-only key; expired protection; partial batch with in-flight subeffects; stale/conflicting reads; concurrent shared lock/audit freeze; other-agent mutation; revoked authority between check and effect; hidden dependency; unsafe successor trap; empty belief set; missing model coverage; unsafe abstraction narrowing; conservative false block; observation with side effects; budget exhaustion; restart/fork with pending effect; local physical veto; false completion and positive unaffected-task controls.

Compare matched traces against blind retry, verify-before-retry, checkpoint recovery, full suspension, target-idempotency-only and a strong guarded durable workflow with locks, fencing, dependency-aware scheduling and qualified recovery (e.g. Temporal/Restate-style). Measure duplicate/unauthorized effects, false completion, violations, correct completion, unnecessary blocking, useful throughput, resolution cost, verification latency and total overhead. Include shared-cause faults, real target contracts, repeated runs where stochastic, independent evidence and predefined metrics. No safety-performance trade by dropping hard checks.

Earlier conversation reported 56 finite intersection checks, 252 bounded-policy comparisons and an eight-scenario synthetic comparison; no executable artifacts or independent execution receipts were recovered for those runs during this integration. Treat numbers as unverified historical reports, not repository validation. The reported strong guarded baseline tied SCU; retain that negative result as a reported observation, not a measured advantage. Do not infer efficiency, novelty or valuation improvement. A reference fixture alone cannot qualify a real tool.

Prior art includes conformant/contingent planning, POMDPs, viability/robust control, safety shielding, saga and durable workflows, idempotency and effect-aware tool contracts. Smith and Weld, Conformant Graphplan (1998), is established prior art. Supplied reviews cite arXiv:2609.29095 (exactly-once/late commits), arXiv:2611.40700 (AGIBenchmark) and Safe Continuation in LLM Agents (December 2026). These are research leads; source existence/content and replication were not independently rechecked during this commit. No novelty claim depends on them.

Admission gates: exact source/owner reconciliation; executable schemas and bounded checker; adversarial conformance and positive controls; joint VEI qualification on real target classes; independent verification; strong matched baseline and measured costs; normal Garden admission. If no measurable safety, generality or engineering benefit over existing guarded workflow, simplify or merge into VEI rather than add complexity. Canonical effect NONE; production readiness, commercial value and energy savings UNKNOWN.

## 8. Review disposition

Accepted: trajectory rather than static action intersection; explicit in-flight/late state; target enforcement; frame/concurrency; asymmetric sound abstraction; separate observation role; baseline comparisons; no novelty/efficiency overclaim. Refined: use orthogonal outcome dimensions rather than a mutually exclusive five-state lattice; target terminality rather than local lease expiry; direct owners versus cooperating contracts; nonempty successor and belief checks; safe fallback must itself be qualified. Repository rename verified: ankitdcx/garden-main redirects to ankitdcx/garden (ID 1477456273). All three supplied reviews consolidated, not treated as three independent empirical replications.

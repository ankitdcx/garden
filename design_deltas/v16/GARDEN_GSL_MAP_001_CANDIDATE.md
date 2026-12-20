# G16-GSL-MAP-001 · Scoped mapping · Revision 4, corrected

**Garden v16 review candidate · 20 December 2026**
Base Garden v15.5 / GSL v45.1. Consolidates the Rev 4 review corrections. No canonical change or execution authority.

**Decision** — Keep the six pillars, ten objects, 24 core relations, twelve primitive families, COMPARE and REASON, and seven candidate forms. Implement three capabilities first. Invalidate dependent knowledge, check permission at the effect boundary and record reproducible failures. Defer adaptive selection.

## 1. Use and cost

| Use | Required work |
|---|---|
| Archive | Permitted source, version, access and provenance. No semantic inference. |
| Query | Typed assertion, context, scope, dependencies, required checks and loss limits. Shared defaults must be explicit. |
| Consequential use | Full trace, qualified reference, current rights, consent, privacy, safety, authority and effect checks. |

Assign the required tier to each (claim, use, snapshot, policy) binding. T0 stores, T1 interprets, T2 covers actions, authority, privacy, consent, rights, safety and binding duties. Raise every dependency capable of changing a protected outcome to T2. A higher consumer floor wins. Unclassified requests may be inspected at T1 with consequential use held. Unknown dependency coverage holds the affected decision. Escalate and recheck before reuse. Preserve historical report mode through escalation.

Keep fixed domain profiles. Measure total cost against a simpler qualified baseline, including reads, joins, conversion, verification, invalidation, storage and failure recovery. Choose storage layout separately from semantic structure. Use conventional compression by default where qualified.

Core relations remain stable. Extensions register namespaced predicates, scope refinement, type and property bindings, membership, temporal order, spatial relations, comparisons and succession. Require an owner, signature, semantics, evidence, migration, tests and approval by the designated Garden admission authority. No self-admission. For old language L, extension E and every supported old theory T and old sentence φ, require T ⊨ φ iff T ∪ E ⊨ φ under the declared semantics. A fresh explicit definition with an expansion for each old model is one sufficient construction. Regression success alone cannot establish this property. Unproved conservativity stays UNKNOWN. Isolate the extension in a versioned profile. ONT-DBT records gaps and Evolve may propose changes. Require independent policy-designated approval.

## 2. M1 · Joint structure

Keep occurrence ID, participants, arity, role, order, multiplicity and joint constraints together. A group has time-bound membership distinct from parthood. Collective action requires mandate, procedure and accountability.

Use existing Quantity<Unit,Frame>. Before computing identity, convert compatible quantities and tolerances under a pinned registry, dimension, scale, frame and clock. Preserve exact ratios and affine offsets. Scale absolute tolerances without adding offsets. Keep original units, precision, conversion version and uncertainty. Block merges that rely on unqualified rounding, ambiguous frames or missing conversions. Typed adapters expose operations, assumptions, invariants, loss and invalidators. Continuous models bind solver and boundary conditions. For state-only quantum queries compare density operators in compatible spaces and bases. An opaque pointer supports retrieval only.

Select adapters with bounded checks over registered types, fields, versions, units and ranges. Unknown or conflicting applicability blocks dependent use unless equivalent outcomes are qualified.

## 3. M2 · Proposition and assertion

**Identity is syntactic.** Resolve free references, implicit parameters, operator versions and meaning-changing context before normalization. Type-check, replace bound variables with binder positions, normalize only declared operators, then compare canonical typed trees. Unresolved references block merging. Traverse a finite ordered tree once after resolution. Use the nearest binder distance and sort. Preserve child order. Reject unregistered rewrites. Nodes, depth or time beyond budget yield INCOMPLETE. Logical equivalence needs a separate scoped equivalentTo justification. Store raw span, resolver version and resolution in the assertion lineage. On upgrades retain historical keys, invalidate affected users, and link replacements with reviewed aliases. A surface rewording alone need not change the key.

The proposition key includes interpretation bindings. Assertion scope carries speaker, evidence, time, applicability and branch. Return separate scoped verdicts when no single scope is selected.

**Modal export** — Preserve operator order, negation and quantifier scope. A qualified KNOW requires a registered, versioned model, scoped worlds, agent, accessibility rule and validated factivity at the evaluated worlds. A checked reflexive accessibility relation suffices under ordinary universal-world semantics. A model label alone is insufficient. Every enclosing operator must allow factive export. Missing qualification yields UNKNOWN for export. REPORT(A, KNOW(B, p)) never establishes p. Beliefs, forecasts, wishes, fiction and hypotheticals do not export facts. Observation and inference require their own checks. Missing prohibition grants no permission. A later correction can invalidate p while preserving the historical report about p.

**Recursion** — Quotation is inert. Resolve finite evaluation dependencies first. Separate truth from disposition. In the finite Boolean fragment start truth at undetermined. Iterate synchronously with FALSE < undetermined < TRUE for AND=min and OR=max. Negation swaps endpoints. Each node can gain a definite value once. Stop at equality within N+1 passes for N nodes. Only unresolved truth in this complete fragment becomes UNGROUNDED. A = B OR TRUE and B = A resolve true. Dynamic, missing or truncated evaluation yields INCOMPLETE.

Read dispositions only from sealed lower strata under the same snapshot. Assign each status reader a level above every inspected result. Reject circular status reads as unstratified, with no exported truth. For Q = NOT Q, truth(Q) is UNGROUNDED while a later test of status(Q) = UNGROUNDED is true. Do not turn missing evidence or conflicting reports into truth values. Evaluate declared process cycles separately under registered fixed-point, initialization and termination rules. Finite nested belief alone cannot establish common knowledge.

**Reflexivity** — Declare model, response, publication policy, prediction space and horizon. Publication that may change outcomes invalidates dependent predictions. NO_STABLE_PREDICTION requires a checked exclusion proof or complete finite search in that space. Otherwise return INCOMPLETE with explored limits. A negative result for deterministic predictions does not cover randomized ones.

## 4. M3 · Probability

Bind event algebra, measure, population, calibration, conditioning, measurement setting, time and evidence lineage. Separate uncertainty about the model from variability within it. No default independence or silent pooling across versions.

Given a common conditional measure with P(B)>0, p=P(A|B), q=P(C|B):

```text
max(0,p+q−1) ≤ P(A and C | B) ≤ min(p,q)
```

For incompatible contexts return UNSUPPORTED_JOINT. For uncertain contexts report separate supported cases or qualified envelopes. For multiple constraints require one feasible joint model or a sound certificate. Pairwise checks alone are insufficient. Proven incompatibility gives INCOHERENT. Exhausted search gives INCOMPLETE. Report interval width and withhold a definite decision across a threshold. Apply residual mass only to justified disjoint outcomes.

For three binary events with point marginals a,b,c and pair intersections ab,ac,bc, the exact range of t=P(ABC) on unrestricted support is

```text
L = max(0, ab+ac−a, ab+bc−b, ac+bc−c)
U = min(ab, ac, bc, 1−a−b−c+ab+ac+bc)
L ≤ t ≤ U
```

For intervals or larger systems, assign a nonnegative mass to each allowed joint outcome. Require total mass one. Constrain the sum over each specified event to its interval. Minimize and maximize the query probability on this same feasible set. Require verified witnesses and bounds. A verified infeasibility certificate yields INCOHERENT. An outer approximation alone cannot establish feasibility. Cap atoms, constraints, iterations and time. The pilot allows eight binary events and 256 bands.

The review example with three marginals in [0.4,0.5] and three pair intersections in [0.1,0.2] gives t in [0,0.2]. Four disjoint events of probability 1/3 each pass every triple but exceed total mass one.

## 5. M4 · Identity and change

Keep competing identities by criterion and provenance. Separate mention, entity, role and version. Evaluate each right, duty and consent independently across splits and mergers. Unresolved succession grants no access and releases no duty. Require review deadline, escalation and independently authorized interim custody.

Freeze consistent snapshots with source commitments, offsets, event and arrival times, units, clock, dependencies and omissions. Material late data immediately invalidates affected reuse. STRICT quarantines, CORRECT replays, BRANCH preserves competing versions. Preserve permitted history. Reconcile completed effects separately.

## 6. M5 · Scoped preservation

The minimum interpreted contract has eight entries. Use immutable profile references for shared defaults.

```text
consumer(use_id, consequence_class, access)
mapping(version, allowed_side_inputs)
domain(input, intermediate[], final, snapshot)
queries(Q, obligations O, result_types)
operations(order, parameter_ranges, allowed_effects, k, horizon, branch_cap)
error(mode, comparator, tolerance, sensitivity_domains)
verifier(method, evidence_floor, resource_budget)
invalidators(dependencies, expiry, versions)
```

Require precise typed operators and bounds for each active feature. T2 adds the effect, lineage and verification records below. New requests outside this contract require requalification or a qualified fallback.

```text
x₀ = source                   y₀ = M(x₀)
xᵢ₊₁ = aᵢ(xᵢ)                 yᵢ₊₁ = UM[aᵢ](yᵢ)
r = q(xₙ)                     z = QM[q](yₙ)
```

At each step check domain, guard, status, observable effects, valid state correspondence and postcondition. Preserve order unless a reordering proof applies. Declare every permitted external read, write, disclosure, log and publication, including library behavior. A pure profile permits no external writes. Monitor or confine material effects. Unverified coverage holds T2. Unexpected effects suspend dependent uses, preserve outstanding obligations and trigger containment, escalation and separately authorized recovery for past effects. Never assume reversal. Record the discrepancy and reopen the contract. End-to-end evidence is required.

| Case | Acceptance |
|---|---|
| Exact | Match typed results, obligations, disclosures and required effects or proved refinement. |
| Metric error | Require d(z,r) ≤ δ. For a shared estimate, reference distance ≤ δ₁ + δ₂ under the same verified metric. |
| Positive relative error | For r>0 and abs(z−r) ≤ δr, 0≤δ<1, pair spread relative to the smaller reference ≤ 2δ/(1−δ). Require reliable numeric range. Use absolute or interval bounds near zero, across sign changes or on precision loss. |
| Directed loss | Check the specified direction. No generic collision bound. |
| Accumulation | eᵢ₊₁ ≤ Lᵢeᵢ + ηᵢ only where the entire reachable uncertainty region has certified sensitivity Lᵢ and local error ηᵢ. Report the last certified step. |

For nondeterminism cover every permitted source path and exclude unauthorized represented paths. For partial orders cover legal interleavings or justify reductions. Distribution queries additionally preserve probability weights within contract. Count each generated successor against the total branch cap and each path against k. If a guard may switch, verify every relevant branch or supply a certified whole-path bound. Budget exhaustion gives INCOMPLETE with the frontier and last certified step. If coverage cannot be established, stop the guarantee, preserve unresolved obligations and hold affected actions. Never soften hard protections. New effects need fresh checks.

## 7. M6 · Discrepancies and evidence

Check residual inputs, collisions, incorrect decoders, conflicts, drift, unexpected effects and future updates. Test rare combinations and injected faults. Materiality is relative to frozen Q, O and protected effects. Unknown relevance stays open.

For material metadata faults, require a check independent of the suspect transformation. Read original bytes or another qualified source. Require auditable data paths, parser and library versions, model lineage, assumptions and reviewer identities. Check declared separation against those dependencies and measure joint misses on seeded faults. For reused immutable sources, a protected separately derived reference plus a verified source version can cover index integrity. Rebuild after relevant changes. If the original is suspect, require independent evidence for T2. Unverified required independence yields UNASSESSED. Agreement cannot rule out shared upstream errors.

At T2 trace input/output commitments, operation, guard, rule, postcondition and cost. T1 may retain a compact receipt. Join exact snapshot, assertion and rule versions. A trace records processing and cannot silently overwrite assertion content. Keep conflicting evidence scoped and hold dependent decisions. Report the first observed failure with unchecked earlier steps flagged. Minimize witnesses within budget. Record affected decisions, repair options and regression cases. Compare doing nothing, existing bindings, composition, alternate views and domain extensions before proposing a new root.

## 8. Effect boundary and release

GSL-KR invalidates dependents. VEI/SCU checks evidence and receipt scope. ActionGate controls referral to the actual executor. These are proposed integration responsibilities. Every consequential operation binds claim lineage, consumer, immutable payload, principal, resource, consent, snapshot, expiry and stable logical operation ID.

1. One serialized authority per resource durably issues strictly increasing (epoch, sequence) fences. Never reuse across restarts. Missing high-water state or competing writers hold execution. Revocation and regrant advance epoch.
2. The receiving executor serializes validation, fence advancement, effect and durable receipt at the real effect boundary. Match the current epoch, consent, authority, snapshot, guards and lease. Reject stale fences and changed payloads. A matching completed ID returns its prior receipt under access checks. One fence cannot identify two operations.
3. Split long jobs into independently authorized units. Renew and fence each unit. Require measured timing evidence and a justified revocation bound covering lease duration, clock uncertainty, propagation and indivisible work. Hold on partition, unbounded skew, UNMEASURED latency or missing enforcement. No proxy can guarantee an unfenced remote effect.
4. On lost acknowledgement lock the logical ID across epochs. Check the trusted final receipt, then query the sink. A confirmed completion ends retries. Missing records alone prove nothing. Require atomic cancellation of outstanding attempts plus confirmed non-execution before a fresh authorization under the same logical ID. Conflicts, unreachable sinks or missing lookup remain HOLD for the designated ActionGate reconciliation owner. No duplicate under a new ID.

Separate evidence, run status, fidelity and permitted use. PROVED requires a checked artifact. EXHAUSTIVE_FINITE requires complete finite traversal. SAMPLED applies only to tested cases with declared sampling limits. REVIEWED identifies the reviewer. UNASSESSED indicates missing support. A complete run may find loss. Evidence describes support, run status describes completion, fidelity describes agreement on the checked scope, and use is a policy decision. The strict pilot requires complete proof or finite exhaustion, exact or accepted bounded fidelity, all required independent checks and current gates for REFER. REFER means further review only. Reject demonstrated prohibited use or loss. Hold unresolved checks.

Cap time, steps, memory, branches, attempts and cumulative cost. Preserve unresolved frontiers. Release requires independent holdouts, protected-data review, fault replay, cost comparison, migration and rollback checks. No universal completeness or efficiency claim.

General equivalence, termination, conservativity, reflexive stability and detection of shared blind spots have no general guarantee here. A proof is relative to its assumptions. Direct comparison cannot establish source truth. See the [pilot report](../../verification/v16/gsl_map/GSL_MAP_Rev4_Pilot.md) and [replay kit](../../verification/v16/gsl_map/README.md) for measured results and implementation limits.

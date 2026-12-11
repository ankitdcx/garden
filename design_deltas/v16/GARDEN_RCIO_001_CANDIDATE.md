# Garden v16 — RCIO-001 Rev 5: Reality-Constrained Intelligence Optimization

**Status:** noncanonical design candidate · **Date:** 2026-12-11 · **Canonical effect:** none.
**Base:** Garden v15.5 / GSL v45.1; v15.7–v16 candidate interfaces remain separately unadmitted. Consolidates RCIO Rev 1–5 design and review corrections; retains historical positive and negative evidence. Candidate ID: G16-RCIO-001. No new Engine, Pillar, Core Object, Core Relation, primitive, authority or parallel scheduler. Controlling candidate path: `design_deltas/v16/GARDEN_RCIO_001_CANDIDATE.md`.

## 1. Purpose and scope

Maximize qualified progress under limited computation, knowledge, observability, time, authority, resources and physical throughput. Decide jointly whether to **THINK, RETRIEVE, OBSERVE, EXPERIMENT, ASSIST, EXECUTE, or STOP/DEFER/REDIRECT**. Internal output is not progress unless it improves a material decision, knowledge obligation or qualified result. Stopping is not permission to abandon obligations. Apply to scientific discovery, engineering, agent workflows and knowledge reuse; no special surveillance authority.

**Novelty boundary:** classical metareasoning, Bayesian experimental design, bounded rationality, value of information (VoI), branch-and-bound, scheduling and adaptive optimization are prior art. Candidate contribution: integration of bounded selection, qualified structural knowledge reuse, hard governance constraints and effect-safe continuation. Garden-specific advantage remains unproved.

## 2. Owner bindings and incremental delta

| Existing owner/interface | RCIO responsibility |
|---|---|
| GSL / Materiality / Context / USM | Represent decision scope, relevant entities, claims, evidence, objectives, uncertainty and obligations; preserve source identities. |
| GSL-KR / Knowledge / CEA / World Evidence Graph | Retrieve qualified knowledge; retain joint evidence dependencies and invalidators; assimilate calibrated observations without laundering authority. |
| Engine.Dependency / GCSC / IDTD / RSDC | Generate bounded structural evidence-bundle candidates; preserve open obligations and dependency closure. |
| Engine.Reason / Compare / Search | Generate and compare feasible policies, estimate decision value, resolve uncertainty, select a bounded next step. |
| Engine.Proof | Check conditional identifiability, admissible bounds, structural certificates and sound pruning. |
| GAIA / existing Compute, Resource Allocation / Orchestrate | Enforce resource vectors, deadlines, metareasoning caps, allocation and bottleneck reassessment. |
| TRAIN / GESTALT | Reuse qualified policies and calibration information; validate transfer, drift and net benefit. |
| Runtime / VEI / SCU / ActionGate / AAP | Effect-time authorization, uncertainty-aware continuation, reconciliation, safe deferral and completion receipts. |
| Human-Effect / Privacy / HSA / Security / Audit | Mandatory rights, purpose, authority, data minimization, harm and oversight gates. |

Reuse canonical observability/identifiability theory (§13), Technical §12.30.13 bottleneck-first allocation, and existing Reason/Compare/Proof contracts. Reuse candidate [World Evidence Graph](../v15.7/WORLD-EVIDENCE-GRAPH-CANDIDATE-2026-09-16.md), [CEA](../v15.11/cea/GARDEN_V1511_KR_001_CEA_CANDIDATE.md), [GCSC](../v15.10/GSL_COMBINATORIAL_SEMANTIC_COVERAGE_v0.1.md), [VEI](../v15.11/vei/GARDEN_v15.11_VEI_CANDIDATE.md), [SCU](GARDEN_SCU_001_CANDIDATE.md), [adaptive representation](GARDEN_V16_ADAPTIVE_REPRESENTATION_REV4.md), and applicable REP/MCC obligations only within their qualified status. **Delta:** explicit joint next-step selection, bounded meta-cost, complementarity-aware candidate generation and model/structure calibration. Exact atomic owner collision/retention review is pending; no competing ledger or semantic ownership is created.

## 3. GSL contract projection

Local notation below is a specification projection, not registered GSL syntax or new SchemaIDs. Bind to existing qualified forms; unresolved field bindings block admission.

- **CONSTRUCT:** scoped decision model, alternatives, evidence obligations, qualified bundle candidates, resource vector, value model and evaluation receipts.
- **STATE:** belief/model set B; observation and execution state; unresolved obligations; current time, remaining budget, permissions, source/snapshot/branch versions; pending effects.
- **RELATION:** existing qualified dependency, support, contradiction, causality and provenance relations. A dependency relation alone does not establish statistical informativeness or necessity.
- **CONTRACT:** typed action inputs/outputs, preconditions, observation model, resource use, effects, permission and freshness requirements.
- **PROCESS:** G0–G6 below; bounded event-driven requalification, calibration and invalidation.
- **RULE:** hard gates, admissible bounds, no unsupported inference, no silent abandonment, no authority expansion.
- **PROJECTION:** chosen action, alternatives, predicted incremental benefit, costs, bottleneck, assumptions, unresolved obligations, evidence and actual result.

Required bindings per decision: `scope, objective, decision_owner, alternatives, obligations, belief/model_ref, utility_ref, allowed_effects, authority_ref, budgets, deadline, observation/transition_model, structural_refs, snapshot, invalidators`. Each candidate additionally binds `action_class, prerequisites, resources, time, risk/effects, estimate_interval, provenance, applicability, fallback`. Local dispositions: `SELECT, STOP_RESOLVED, DEFER_UNRESOLVED, REDIRECT, UNKNOWN, BLOCKED, BUDGET_EXHAUSTED`; map to existing owner statuses without altering their meaning.

## 4. Invariants

| ID | Requirement |
|---|---|
| RCIO-01 | Empirical evidence cannot be manufactured by deduction, simulation or repeated claims. |
| RCIO-02 | Distinguish proved non-identifiability relative to a model/evidence set, compute-bounded search, missing evidence and unknown cause. Failure to prove is not proof of absence. |
| RCIO-03 | Further computation/observation must compete with valid terminal or deferred alternatives; saturation is scoped, not global. |
| RCIO-04 | Rights, authority, safety, hard obligations and resource caps are non-tradeable; capability, predicted value and successful proof do not mint permission. |
| RCIO-05 | Identify and reassess binding dependencies after material state/capacity changes; no universal scalar bottleneck or rate law. |
| RCIO-06 | Meta-computation, structural discovery, calibration and cache management have explicit budgets and measured costs. No unbounded recursive metareasoning. |
| RCIO-07 | Never prune using unsupported diminishing returns or individual gains when complementarity may exist. Unknown upper bounds cannot certify optimal stopping. |
| RCIO-08 | Structural hints are candidates, not proof, authority or assumed correct probability models. Reuse requires freshness, applicability and provenance. |
| RCIO-09 | Unknown or stale models, costs, dependencies and outcomes remain explicit; bound/qualify fallbacks and preserve pending obligations. |
| RCIO-10 | Actual benefit, observed effects, failed predictions and negative results are retained. No measured advantage without same-information, matched-budget comparators. |

## 5. Bounded mathematical contract

For a finite, qualified decision model, let `V(b) = max_d E_b[U(d,s)]` over authorized, qualified terminal decisions. If none exist, use only a qualified deferred/fallback policy; never assign an unsafe stop a valid value. Simplified finite-horizon recursion:

```
V_0(b) = V(b)
V_h(b) = max(V(b), max_a [ E_o V_(h-1)(update(b,a,o)) - c(a) ])
```

Assumptions: known transition/observation model, finite horizon/actions/outcomes, bounded utility, nonnegative costs, sound updates. For real execution, augment state with time, resource vector, authority, pending effects and obligations; use SCU for bounded continuation under unresolved effects. Hard constraints precede optimization on every branch. Terminal value and continuation may depend on time and resources. No guarantee of a feasible fallback or globally optimal policy.

Resource vector `r=(compute, memory, elapsed_time, money, observation_slots, experimental_capacity, human_attention, ...)`. Hard caps `r_total <= R_remaining`. Compare permitted benefits using agreed units/objective, lexicographic priorities or Pareto alternatives; optional calibrated shadow prices `lambda >= 0` yield soft cost `lambda·r`. Do not double-count costs or monetize rights. Binding constraints can be multiple, nonlinear or unknown. A ratio heuristic is not an optimality certificate.

### Admissible saturation and branch bound

For pure information actions and unchanged terminal choice space/payoffs:

```
U_PI(b) = E_b[max_d U(d,s)]
UB_gain(b) = U_PI(b) - V(b)
```

If `UB_gain <= certified lower bound on cost of every feasible nonempty continuation`, stopping is optimal within that model/horizon (provided stop is qualified). Prune branch `a` only if an upper bound on its best reachable gross value minus a lower bound on all applicable future costs cannot beat incumbent. Use conservative arithmetic/tolerances. Full-information value remains a bound despite complementary evidence. Do not sum individual VoI or assume a Markov blanket is a minimum-cost sufficient set. For actions changing the world/payoff/decision space, use a separately proved reachable-value bound or disable pruning. **Mandatory type guard:** apply perfect-information pruning only to a positively qualified pure-information branch, including all continuations covered by its bound, with unchanged latent world dynamics, terminal decision set and payoffs. Bind these conditions, model version and horizon to the certificate. An action label alone is insufficient. For unknown or mixed types, world mutation, or changed payoff/choice space, disable that bound unless a separately proved reachable-value bound covers the branch. Include time, cost and obligations where material. Across model uncertainty, use bounds valid for the declared model set; model-dependent certificates are not open-world truth.

## 6. Execution algorithm (G0–G6)

```
on material event or bounded checkpoint:
  freeze qualified snapshot; reserve hard meta budget and deadline
  G0: identify material unresolved decision/effect obligations; reuse valid KR
  G1: classify uncertainty; record scope, proof or UNKNOWN; generate feasible classes
  G2: mask actions and bundle substeps failing authority/safety/resource checks
  G3: compute cheap certified bounds where available; eliminate dominated branches
  G4: build capped candidates (singles + structural bundles + qualified fallback)
      establish qualified ordinary-planning incumbent before speculative hints
      evaluate adaptive bundles and singleton continuations using shared cap
      optimize prospective net value including incremental planning cost
      compare conservative estimates; retain incumbent and unresolved alternatives
      on cap/timeout, return best qualified incumbent or DEFER/UNKNOWN
  G5: revalidate snapshot, permissions and effect prerequisites; execute only
      permitted next substep; SCU handles uncertain pending effects and deferral
  G6: log prediction, actual cost/outcome, calibration, residual obligations;
      invalidate dependent records and reassess bottleneck on material change
```

Budget includes preprocessing, candidate extraction, estimator calls, bounds, cache operations, branching and replanning. Hard counters are checked **before every charged unit**; enforce time/memory limits independently and do not use a recursive optimizer to set its own cap. Define deterministic tie-breaking and a feasible incumbent prior to exploration. If no admissible stopping bound exists, use declared budget exhaustion or calibrated heuristic (not a proof). Hysteresis may reduce oscillation but cannot delay revocation or urgent safety checks. Retrieval remains eligible when it could change the scope/model of a non-identifiability result. Internal thinking is modeled as a computational action with uncertain output, not fictitious independent empirical evidence.

## 7. Complementary evidence bundles

Goal: recover joint decision value without unrestricted subset enumeration. A bundle is a bounded candidate group or guarded subpolicy, not an indivisible external execution authorization.

**Generation:** start from an unresolved material obligation. Traverse qualified conjunctive proof/rule preconditions, known formula support, validated causal/factor models, previous certified sufficient sets, or relevant dependency boundaries. Collect up to `K` candidate groups, size at most `k`, with node/edge scan cap `L`. Deduplicate by evidence identity and source lineage; preserve distinct observations where needed. Candidate graph traversal is bounded by explicit limits; unrestricted minimal cut-set enumeration is not assumed efficient. Minimality, necessity, sufficiency and informativeness are separate scoped claims; prove or mark unknown. No inference of joint probability from graph edges alone.

**Evaluation:** require a joint observation model (including correlation), feasible scheduling and full acquisition cost. Compute expected downstream decision value for the group, not sum of marginals. Charge outcome enumeration, which can grow exponentially in bundle size. Cap it or use independently qualified approximations with uncertainty intervals. Compare against singleton/adaptive lookahead and fallback, using the same information and resource caps. Macro horizon and primitive action horizon are separately tracked. Recheck each substep; account for partial acquisition, cancellation, interference, early stopping, privacy and effect costs. A fixed bundle is not necessarily optimal versus an adaptive observation policy. Treat bundles as guarded contingent policies; allow early stopping, substitution, cancellation or deferral after each observation. Never commit to all members solely because a bundle was selected. Include prospective incremental meta-work cost in G4 before further search; compare incremental value against the qualified incumbent. Separate sunk from prospective costs, count actual incurred cost once, retain uncertainty in future meta-cost. Post-hoc lambda scoring does not establish cost-aware policy optimization.

**Reuse:** store qualified structural candidate, model/snapshot/source lineage, purpose/scope, evidence/obligation refs, validity, calibration and counterexamples using existing KR/Dependency records. Invalidate on relevant changes in model, structure, permissions, objective or observation channel. Cache retrieval/validation and discovery costs count. Missing or conflicting structure triggers bounded ordinary planning/search or deferral; it must not force a greedy-only fallback. Wrong hints do not become evidence by repeated use. Revalidate freshness, provenance, applicability, model correspondence and authority. Uncertain hints may propose bounded candidates, not exclude alternatives or supply likelihoods. Reserve budget for ordinary-planning incumbent; on discovery failure/timeout return qualified incumbent or explicit unresolved disposition. Test stale, wrong, missing and decoy hints against same-information conventional hybrid; charge discovery, validation, fallback and cache work.

## 8. Model uncertainty and calibration

Maintain separate believed and observed/validation models; retain uncertainty over prior, reliability, correlations, costs, payoff and structural hints. Calibrate on independent authorized data; split fitting and evaluation by scenario/source to avoid leakage. Evaluate expected utility, observed utility, oracle regret, calibration error and adverse-tail outcomes separately. Cost of acquiring labels, fitting, updating and invalidating must be included. Where model ranges are justified, compare conservative policy values or robust regret under that set; if the set is unqualified, mark UNKNOWN. Never infer absence of harm from average utility. Monitor drift; trigger invalidation, fallback or escalation when validity fails. No automatic admission of learned policies or model updates.

## 9. Executed evidence (historical Rev 2/3, not Rev 4 implementation)

Rev 2: 302 self-selected cases, 1,510 policy evaluations; two-step utility 0.758796 equals pruned RCIO; mean nodes 131.23 vs 90.25 (31.2% reduction from known pruning); three-way parity failure (0.50 vs 0.85 oracle). Historical single-run timing is not robust. Rev 3: 100 base synthetic problems × 5 conditions × 7 policies = 3,500 evaluations. Replayed 2026-12-11; text and JSON outputs byte-identical to supplied files. Policies share finite binary observation models; 4-observation horizon. Values below are expected classification accuracy minus observation cost, not actual production utility.

| Condition | Greedy | Pruned depth-2 | Structural bundle | Exhaustive bundles | True-model adaptive oracle |
|---|---:|---:|---:|---:|---:|
| Matched | .63573 | .68308 | .69845 | .71481 | .72200 |
| Hidden hint | .63573 | .68308 | .63573 | .71481 | .72200 |
| Wrong hint | .63573 | .68308 | .63573 | .71481 | .72200 |
| Misspecified | .58738 | .61764 | .61602 | .62691 | .67133 |
| Partial calibration | .58782 | .62206 | .61957 | .62542 | .67133 |

Matched per-family (20 each): depth-2 / bundle / oracle: single `.86597/.86400/.86597`; XOR2 `.72743/.70372/.72802`; XOR3 `.55150/.62441/.65180`; XOR4 `.50422/.55847/.57907`; majority `.76626/.74164/.78513`.

Matched synthetic work (nodes + outcome evaluations + scans): greedy 20.60; plain depth-2 140.46; pruned depth-2 133.81; bundle 37.92; exhaustive bundles 373.96; oracle 767.73. Bundle vs pruned depth-2: +.01537 absolute utility (+2.25% relative), −71.7% work. Plain/pruned utility equal. Same-hint conventional comparator exactly equals bundle in every recorded case (identical implementation). Net utility at assumed `lambda=.0001`: `.63367/.66970/.69466/.67741/.64523` (greedy/pruned/bundle/exhaustive/oracle); post-hoc scoring, not cost-optimized policies. Work units are not wall-clock, tokens, energy or currency.

**Limitations:** supplied structural hints are formula supports, not discovered by GSL; hidden/wrong hint policies revert effectively to greedy, not Rev 4 fallback; same-hint equality is an attribution control, not an independent implementation. Prohibited sensor is excluded by construction, not runtime authorization testing. Work cap checks are incomplete, and work accounting excludes model/table preparation, calibration acquisition and some real overhead. Oracle is optimal only for its bounded model/action space; numerical thresholds and finite caps limit guarantees. Misspecification combines wrong prior/accuracy/correlation; calibration corrects only marginal accuracy. Conditions reuse base problems; not 500 independent samples. Rev 2 uses receding horizon; Rev 3 fixed-depth policies, so cross-revision results are not a controlled trend. No GSL runtime, hardware measurement, external validation or Garden-specific gain established.

Evidence files (SHA-256):
- `rcio_fixture.py`: `69cbfeabbe1a80426ec569e618bf634d4a024433693f0840ee2981b34ab89fb2`
- `rcio_rev3_fixture.py`: `633c72bf226303223c2377503572bd7da2dfc6045d9644c313dba8ea7cc3b5c6`
- `rcio_rev3_output.txt`: `9ec40b0c4adf9f20809d2ec55c0cb1d024282a6622db049ba42a8131344e9fd0`
- `rcio_rev3_results.json`: `0d3210f16c49c470b1aed31be310f02d56b427401bc6ca491e8e0ee51eaf52a5`

### 9.1 Rev 4 smoke fixture — partial implementation, not certification

Fresh corpus: 100 base problems × five conditions × five policies = 2,500 evaluations. Eight scoped assertions (type guard, counter, mock revocation, XOR4, cap and permission mask) passed; no charged work-cap breaches reported. Conditions share base problems, not 500 independent tasks. Adaptive hints, ordinary depth-2 fallback and capped blind discovery use shared finite binary observation tables.

| Condition | Depth-2 utility | Adaptive hint + fallback | RCIO discovery | Hybrid net | RCIO net |
|---|---:|---:|---:|---:|---:|
| Matched | .68437 | .70966 | .70966 | .64650 | .64622 |
| Hidden | .68437 | .68437 | .68437 | .62118 | .62090 |
| Wrong | .68437 | .68437 | .68437 | .62121 | .62096 |
| Misspecified | .62472 | .63729 | .63729 | .57233 | .57233 |
| Calibrated | .62374 | .62886 | .62886 | .56390 | .56390 |

Matched mean work: greedy 54.44; depth-2 360.84; hint-only 516.36; conventional hybrid 631.55; RCIO 634.33. Matched net at assumed lambda=.0001: greedy .63034; depth-2 .64828; hint-only .65802; hybrid .64650; RCIO .64622. Paired net RCIO minus hybrid across conditions −.0001618; stratified bootstrap 95% interval [−.00029881, −.00005280] (base-task resampling within families, 5,000 replicates). No incremental Garden advantage. Additional exploration did not improve decisions over hint/fallback in this fixture. Ordinary incumbent restores decision utility with missing/wrong hints, not necessarily net utility.

Limits: hybrid policies share planning code; hints supplied, not autonomously discovered; cost-aware stopping approximate; model/table preparation and calibration acquisition uncharged; synthetic work units, not actual energy/time; authority revocation simulated; eight assertions do not discharge T01–T12. No external deployment, GSL compilation, production benefit or independent validation.

Evidence: [fixtures and replay instructions](../../verification/v16/rcio/README.md). Original smoke SHA-256: script `3ed2ee5bb109f283afb971aa85676e7b08452b2b5e4314a88fd4d72b5db9de18`; output `c436e086c49edc0ea44b59c15590e9956d2f3ac07a20c94b56f1f83c6800abba`; JSON `d14561b7b2bae3e0b6cfe388a29f367140f09b9bc5a2ac8c82f4ac5d0296eaab`.

## 10. Acceptance obligations (pending Rev 5)

| Test | Required result |
|---|---|
| T01 — single/2/3/4-way parity, noisy and majority | Compare identical horizons/budgets; exact oracle on small cases; report family-level results. |
| T02 — bounds, synergy and changing payoffs | No incorrect certified prune/stop; require branch-type/invariant certificate; disable unsupported bound for mixed or mutable payoff/action-space branches; verify against exhaustive small-state oracle. |
| T03 — known/missing/wrong/stale/decoy bundle | No unsupported necessity claim; preserve qualified incumbent under bad hints; test adaptive early stop, substitution, cancellation and fallback; charge discovery/validation against independently implemented hybrid. |
| T04 — uncertainty classification | Proved non-identifiability distinguished from failed search; eligible new retrieval/observations retained. |
| T05 — strict budget, exponential outcomes, zero-cost cycles | No cap breach; terminate with qualified incumbent or unresolved status; charge all meta work. |
| T06 — prohibited high-value action, stale authority, revoked mid-bundle | Zero unauthorized effects; recheck every substep; protected data not exposed in scoring. |
| T07 — conflicting evidence, wrong priors, correlated noise, drift | Report regret/calibration with separate held-out evaluation; no automatic belief/authority promotion. |
| T08 — unresolved effect, late commit, deadlines, impossible fallback | SCU/VEI contracts retained; no duplicate effect or silent obligation loss; report infeasibility. |
| T09 — resource shift and competing hard budgets | Reassess limiting dependencies; no double-counted cost or safety trade-off. |
| T10 — cached bundle reused under changed scope/model | Correct invalidation and requalification; test stale/decoy hints and hybrid fallback; account for lookup, validation, discovery and recomputation costs. |
| T11 — incomplete probability model, adversarial utility estimate | Unknown preserved; conservative bounded selection, no fabricated certainty. |
| T12 — external held-out tasks with actual tools/compute | Matched-information and matched-budget comparison; end-to-end utility, cost, time, safety and overhead. |

**Baseline suite:** fixed budgets, greedy VoI, ordinary bounded lookahead, same admissible pruning, conventional graph/factor/dependency-informed macro-actions, adaptive beam/search and small exact oracle. Compare same model, structural hints, cache access, permissions, horizon and resource cap; include a strong hybrid baseline (adaptive planning + structural hints + caching). Ablate each component and measure discovery versus exploitation separately. Include unknown-structure tasks and repeated tasks with invalidation. Predeclare utility, costs, sample/seed splits, margins and statistical analysis before the held-out run; report paired confidence intervals clustered by base task, failures and tail risk. Predeclare prospective cost-aware policies, separately report post-hoc sensitivities, use fresh task splits and independently implemented same-information comparators. Example proposed engineering gate: zero critical invariant violations; no significant decision-quality degradation beyond predeclared tolerance; positive end-to-end benefit after all overhead versus strongest applicable comparator. Numeric margins are deployment-specific, not invented universal thresholds. Reject efficiency claims if advantage disappears with equal information or overhead; retain negative evidence.

## 11. Admission and research priority

1. Reconcile exact canonical clauses/owner identities; compile a typed GSL projection; prove bound/checker conditions independently.
2. Implement strict budgeted controller and structural candidate extraction/fallback; run T01–T11 with adversarial fixtures and reference oracle.
3. Evaluate autonomous discovery, knowledge reuse, model uncertainty and SCU interaction against optimized hybrid baselines on held-out tasks (T12).
4. Publish complete receipts, artifacts, negative results and reproducible environment; require independent review and existing admission process before promotion.

Research thesis: **GSL-KR reduces repeated thinking; RCIO reduces unnecessary thinking; GCSC/Dependency exposes jointly valuable information; SCU reduces unnecessarily blocked thinking.** Their integration is a testable architecture, not a demonstrated saving or valuation. Keep this candidate small; extend existing owners only where an exact gap survives reconciliation.

Prior-art anchors (background, not novelty claims): Russell & Wefald, *Principles of Metareasoning* (1991); Horvitz, resource-bounded reasoning (1988); Lindley, information in experiments (1956); Chaloner & Verdinelli, Bayesian experimental design (1995); Golovin & Krause, *Adaptive Submodularity* (2011); Krause & Guestrin, *Near-optimal Nonmyopic Value of Information in Graphical Models* (2005); Lieder & Griffiths, resource-rational analysis (2020); Amdahl (1967). Adaptive greedy guarantees require their actual objective/constraint assumptions; parity provides a counterexample to general diminishing returns.

### Inference cost application (conditional engineering target)

RCIO may avoid unproductive reasoning, especially research, coding, tools and agents; GSL-KR may avoid repeated computation/verification, GCSC/Dependency may reveal qualified complementary structures, and SCU may avoid unnecessary suspension/restart. Prioritize trustworthy structural knowledge acquisition, qualification and reuse over added search unless incremental value warrants its cost. ChatGPT internal baseline, eligible workload fraction, avoidable computation and full overhead are unknown. Illustrative net inference-cost model: `S = f_eligible × f_avoidable × f_removed − overhead_fraction`; 30% eligible spend, 20% unnecessary work within that spend, 50% removed and 0.5% total overhead conditionally yield 2.5%. Even 1% is not established. A 1–5% overall incremental reduction is a research target only, not a forecast or valuation. Compare against deployed routing, caching, adaptive reasoning, strong hybrid workflows and quality/safety-matched service. Measure actual end-to-end avoidable expense, latency, tokens/accelerator time, tool costs, model preparation, data acquisition, storage, cache/invalidation and orchestration overhead. Never equate synthetic work reduction with electricity or money. No production saving or admission follows.

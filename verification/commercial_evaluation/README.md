# Garden commercial evaluation — evidence register and reviewer route

**Status:** noncanonical supporting material only. No Garden design, candidate, license, authority or commercial term changes. No claim of independent validation. Start with the [engineering overview](../../GARDEN_COMMERCIAL_AND_ENGINEERING_OVERVIEW.md) and [quantitative framework](../../GARDEN_QUANTITATIVE_EFFICIENCY_AND_VALIDATION.md).

**For commercial scale and risk:** [Scalability and portfolio valuation model](COMMERCIAL_SCALABILITY_AND_PORTFOLIO_VALUATION.md) — conditional unit economics, licensing and internal-use alternatives, deployment ramp, five-year discounted cash flows and probability sensitivity. No market forecast or validated Garden valuation.

**Independent reviewer entry point:** [FAQ and supporting-material audit](REVIEWER_FAQ_AND_SUPPORT_AUDIT.md) — unit conversions, exact source spans, common objections, unresolved evidence gaps and scope of the repository audit.

## 1. What is established

- Source definitions: the canonical [Theories reference architectures](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2421-L2883) and [Technical optimization mechanisms](../../canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt#L5253-L5297) are present. These are design evidence, not implementation evidence.
- Conditional arithmetic: INR 35 crore electricity savings on the stated 100 MW, INR 8/kWh facility requires 43.75 GWh/year net avoided energy. No measured addressable pool or reduction is available.
- [Executed synthetic comparison receipt](SYNTHETIC_COMPARISON_RECEIPT.md): three caching strategies, 10,000 nonidentical tasks in three knowledge-reuse arms, deliberate negative controls, executable code, complete operation counts and limitations. The stronger parameterized comparator matches receipt-bound reuse on derivation counts; the latter adds receipt operations. This is a null result for incremental derivation savings, not a claim about full Garden.
- No independent review receipt, measured facility energy, production comparison, established patent novelty or defensible acquisition valuation is supplied by these supporting materials.

## 2. Differentiation and falsification matrix

Comparison classes below are research targets, not a completed prior-art search or assertion of novelty. Do not assume a conventional system lacks governance features. Source-defined mechanisms must be isolated from common techniques and newly proposed test adapters.

| Claim ID / source | Established comparison class | Candidate differentiator to isolate | Evidence now / next falsifier |
|---|---|---|---|
| E01: [Technical §§9.5–9.6](../../canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt#L5253-L5297) | Incremental checks, content addressing, snapshot/local/hybrid caches, batching, placement | Shared validity/invalidation and independent verification conditions | Toy hybrid comparison executed; incremental production advantage UNKNOWN. Compare against adaptive bounded-cache production baseline. |
| E02: [EDCR](../../design_deltas/v15.7/EVENT-DRIVEN-CONTEXT-ROUTING-CANDIDATE.md) | Event sourcing, change-data capture, prompt/KV caches, selective routing | Provenance-bound materiality, compact deltas, required full-context fallback | DESIGN ONLY in this evaluation. Test missed events, contradiction preservation, fresh snapshot changes, cost and quality versus existing event-driven agents. |
| E03: [CEA](../../design_deltas/v15.11/cea/GARDEN_V1511_KR_001_CEA_CANDIDATE.md) | RAG, knowledge graphs, parameterized and semantic caches, truth maintenance | Cross-task qualified reuse with applicability, lineage, contradiction and dependency gates | Toy parameterized reuse parity; extra receipt operations; unsafe mutations detected. Real applicability discovery, assimilation, evidence authenticity, retention, invalidation and privacy remain untested. |
| E04: [Generative semantic kernel](../../design_deltas/v15.10/GENERATIVE_SEMANTIC_KERNEL_AND_DERIVED_GARDEN_CANDIDATE.md) | Code generation, schema/DSL compilation, model-driven engineering, rule systems | Reconstruction of obligations, exceptions and protected semantics from a smaller explicit seed | Research candidate; no new experiment here. Held-out reconstruction against strong generative/compiler baseline; preserve predecessor on failure or UNKNOWN. |
| E05: [Scientific discovery](../../design_deltas/v15.10/G15_10_UNIFIED_SCIENTIFIC_DISCOVERY_THEORY.md) | Symbolic search, invariant inference, causal modeling, physics-informed research | Coverage-guided discovery and qualified cross-domain transfer | Research candidate; no validated physical novelty claimed. Blind held-out real-domain tasks, decoys, null outcomes and independent falsification. |
| E06: [Diamond/Titanium, TRAIN, APAO](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2481-L2883) | Distributed authorization, BFT, RTOS, robust control, safety kernels | Specific asynchronous/local safety integration under typed obligations | Design evidence; no new timing, energy or safety experiment. Simulated and isolated hardware tests with fault injection and independent safety review before any live deployment. |
| E07: [Financial model](../../GARDEN_QUANTITATIVE_EFFICIENCY_AND_VALIDATION.md#4-facility-level-financial-model) | Conventional engineering economics | Actual incremental cash benefit attributable to E01–E06 | CONDITIONAL arithmetic only; measured energy, adoption, overhead, rights and probability-weighted cash flow needed. |

## 3. Prioritized next experiment: cumulative intelligence

The 10,000-task synthetic control is a starting negative comparator, not the target pilot. Freeze a real corpus of related but nonidentical tasks, partition training/development and held-out tasks by family and time, and prevent retrieval of answer keys. Use the same model, tools, hardware, budgets, access policies and quality requirements for all arms:

A: optimized existing system with RAG, semantic/prefix caches and ordinary tooling.
B: A plus strong conventional parameterized knowledge reuse, provenance/version/scope tracking, dependency-aware invalidation and event gating where relevant.
C: B plus an exact source-bound Garden contribution, identified before testing.
D: C with that contribution ablated (preserve mandatory safety controls; use synthetic/isolated tests for unsafe mutations).

Record at 100, 1,000, 5,000 and 10,000 tasks: solved and failed tasks, quality at matched cost, cost at matched quality, cumulative GPU/CPU time, joules, tokens, independent rechecks, storage, retention and invalidation latency, valid and rejected reuse, engineering overhead and cross-domain performance. Include adversarial stale, poison, contradictions, independent-recompute requirements, unknown dependencies, cache eviction, scope/permission transitions and unseen tasks. Log costs of all fallback, failed work and denied/unknown outcomes. Randomize order where appropriate, separate warmup and repeat with independent seeds; predeclare statistical and service thresholds.

A widening benefit is a hypothesis; the primary comparison is C versus B, with D for attribution. If C fails mandatory gates or has no incremental benefit, retain the negative result and reject/defer the claim. No full 10,000-task real-model experiment was run here. No measured wall energy or market valuation can be inferred.

## 4. Evidence receipt and review instructions

For each claim use the [quantitative framework receipt](../../GARDEN_QUANTITATIVE_EFFICIENCY_AND_VALIDATION.md#8-copyable-evaluator-receipt). Add the exact source revision, test adapter revision, comparator implementation, workload hash, environment, independent reviewer and unresolved assumptions. Distinguish SOURCE_DEFINED, SYNTHETIC_EXECUTED, MEASURED, INDEPENDENTLY_REPRODUCED and NOT_EXAMINED; these are reporting labels, not new GSL schemas or admissions. A claim may carry several labels for different evidence scopes. Do not promote an assumed or synthetic result to a real-world measurement.

AI reviewers: read this register and the synthetic receipt, reproduce the executable code, inspect the linked canonical and candidate clauses using bounded line ranges if necessary, and assess each claim independently. Do not treat prior-art cache savings as Garden-specific advantage. Identify stronger comparators, failure cases and realistic pilots. Report limitations and null results. Recommend reject, pilot, due diligence or acquire based on actual evidence, not a prescribed valuation.

## 5. Design boundary

All files in this directory are auxiliary verification material. No changes to GSL, Reason, Proof, Compare, Knowledge, Evidence, Research, Evolve, underlying source contracts, version status or license follow. Any design change would need a separate source-bound candidate and ordinary review/admission. This directory includes only Markdown supporting documents; executable fixtures are embedded for reproducibility, not introduced as product code.

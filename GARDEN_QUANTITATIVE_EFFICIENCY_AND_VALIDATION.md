# Garden — quantitative efficiency and validation framework

**Status:** NONCANONICAL EVALUATION AID, 2026-11-30. New analytical models and a synthetic executable fixture, not new Garden semantics, certification, patent claim, real-world performance or a binding commercial offer.

**Start here:** [Engineering and commercial overview](GARDEN_COMMERCIAL_AND_ENGINEERING_OVERVIEW.md). The primary specifications remain controlling. This file allows an evaluator to calculate break-even conditions, reproduce a small test and decide what evidence is missing without building the entire Garden system.

## 1. Five-minute evaluation

1. Read the compact architecture and mechanism inventory in the overview, particularly the twenty canonical mechanisms.
2. Read this file's quantitative formulas and replace the example inputs with your own measured workload values.
3. Run the standalone Python fixture in §6; reproduce both gains and losses. It requires no AI model, GPU, external library or network.
4. Decide which mechanisms add value beyond your current optimized system; use §7 to design a representative pilot.
5. Produce the evidence receipt in §8. Recommend rejection, pilot, further diligence or acquisition independently.

Do not infer absence from truncated retrieval. Primary references:

- [Technical §§9.5–9.6: twenty mechanisms, lines 5253–5297](canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt#L5253-L5297)
- [Theories §§8.1–8.5: named architectures](canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2421-L2883)
- [Technical §12.24: unvalidated efficiency targets](canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt#L7071-L7084)
- [EDCR: event-driven routing, cost accounting and conformance](design_deltas/v15.7/EVENT-DRIVEN-CONTEXT-ROUTING-CANDIDATE.md)
- [CEA: continuous epistemic assimilation, reuse and metrics](design_deltas/v15.11/cea/GARDEN_V1511_KR_001_CEA_CANDIDATE.md)

The formulas below are **new evaluator models**, not source-defined performance guarantees. All savings are incremental to an already optimized, quality-matched baseline. A negative saving is a loss. UNKNOWN is not zero.

## 2. Universal break-even model

For an identical qualified workload, measure baseline resource consumption B and candidate consumption C in one unit at a time (joules, GPU-seconds, bytes, or INR). Decompose:

    C = B - A + H
    S = A - H
    fractional saving = S / B, provided B > 0

A is genuinely avoided baseline work; H is all incremental overhead, including routing, checks, invalidation, misses, fallback, indexing, storage, orchestration and failed work. Never add incompatible units. Monetary valuation may convert independently measured quantities to nonoverlapping costs.

### Reuse, deduplication and conditional escalation

Let N be eligible requests, c baseline cost per request, p the **additional valid reuse fraction relative to baseline**, k cost on a reused request (including required checks), g added overhead per eligible request and F fixed incremental cost. Under the stated homogeneous-cost assumptions:

    S = N * [p*(c-k) - g] - F
    break-even p > (g + F/N)/(c-k), if c > k

If c <= k, reuse provides no direct saving under this model. Use event-weighted costs for heterogeneous workloads. Invalid hits, mandatory independent recomputation, stale results and privacy-incompatible requests are not eligible hits. A missed material event is a correctness failure, not a saving.

Example: c=100, k=10, g=5, F=0: reuse must exceed 5.56%. At p=20%, the modeled net reduction is 13%; at p=2%, the model predicts a 3.2% loss. These are assumed cost units, not measurements.

### Localized dependency verification

For each change i, baseline checks B_i, affected closure L_i, and added dependency/validation overhead H_i in comparable work units:

    S = sum(B_i - L_i - H_i)

The closure must include every affected obligation and transitive dependency; use full fallback if uncertain. Compare against existing incremental verification, not only full rechecking. A missed obligation invalidates the comparison.

### Context and storage compression

For a baseline of T tokens, candidate D tokens, prefill cost a per token, and incremental retrieval/compression overhead H:

    S_prefill = a*(T-D) - H

This is a linear approximation, not a transformer-complexity or energy law. Use measured cost functions for actual prompt lengths, KV/prefix cache hits, generation and batching; account for output quality and context recovery.

For bytes, baseline X, candidate Y including index, metadata and required raw retention:

    storage saved = X-Y

Translate bytes into money only using actual tier prices, time and duplication policy. Compression can increase compute or latency. Never remove evidence that policy requires retaining.

## 3. Mechanism-by-mechanism worksheet

Source: Technical §§9.5–9.6. Each row specifies a proposed test calculation and a failure condition. Costs must be expressed in compatible measured units. Baselines below are comparison classes, not claims of novelty.

| ID | Calculate incremental net benefit | Compare against / reject when |
|---|---|---|
| DLR | avoided unaffected checks minus closure discovery and recheck overhead | Incremental verification; missing affected obligation |
| VRR | valid additional hits × (fresh check cost − qualified reuse cost) − maintenance | Proof/result cache; stale or scope-invalid reuse |
| RCS | suppressed equivalent check cost − equivalence/invalidation cost | Existing obligation deduplication; unproved equivalence |
| ACD | avoided excess verification depth − classification/escalation cost | Risk-based testing; mandatory deep checks weakened |
| PCCD | reusable proof context cost avoided − delta/invalidation cost | Incremental proof systems; invalid closure |
| PBG | baseline prediction cost − selected prediction cost − information-value assessment cost | Budgeted prediction; safety or accuracy regression |
| VWS | actual avoided energy or deadline-related expense − scheduling overhead | Existing priority scheduling; critical work starved |
| EST | avoided iterations × measured iteration cost − convergence checks | Early stopping; unresolved obligations |
| ESC | valid stable-assessment hits × avoided cost − lookup/invalidation cost | Epistemic/result caches; stale assessment |
| ECRG | avoided low-return evolution cost − gate cost, with opportunity cost tracked | Portfolio/ROI gates; mandatory work skipped |
| SSC | bytes or context cost avoided − semantic metadata/reconstruction cost | State deltas, compression; loss of required semantics |
| HCPT | baseline storage/tier cost − candidate storage/tier/retrieval cost | Existing tiering; unreconstructible lineage |
| CDM | duplicated context work avoided − compatibility/dedup overhead | Prefix/KV/semantic caches; scope or meaning mismatch |
| PAD | duplicate proof bytes/work avoided − hashing/index/invalidation | Content-addressed storage; invalid proof reuse |
| EACP | baseline metered energy or expense − candidate energy or expense incl. migration | Existing scheduler; price/carbon reduction confused with kWh reduction |
| MPG | avoided paging/recomputation/capacity costs − tracking/retention overhead | Existing memory policies; critical evidence eviction |
| BMV | avoided transfers × measured per-byte cost − locality/coordination cost | Data-local execution; independence compromised |
| CDS | baseline checkpoint bytes − delta, full checkpoint and metadata bytes; also measure restore cost | Incremental checkpointing; failed recovery |
| WCE | compatible shared execution avoided − batching/coordination/fallback cost | Existing batching/coalescing; different scopes or false independence |
| RAEG | avoidable resource expenditure − admission/monitoring cost, with forgone value tracked | Budget admission; critical work denied |
| EDCR (candidate) | avoided expensive handoffs and context processing − normalization, gate, fallback and snapshot overhead | Event triggers and caching; missed material event |
| CEA (candidate) | qualified rediscovery avoided − assimilation, verification, retention and invalidation cost | RAG, knowledge stores, truth maintenance; stale/poisoned or unauthorized reuse |

**Combination rule:** measure the joint candidate versus one baseline. For modeled sequential reductions on exactly the same eligible cost pool, residual cost fractions multiply: 1 − (1−r1)(1−r2), not r1+r2. This assumes conditional reductions on remaining work, not statistical independence. For disjoint pools use weighted sums. Include shared overhead once, overlapping avoided work once, and all cross-effects. If eligibility/overlap is unknown, do not claim a combined percentage.

## 4. Facility-level financial model

For average draw P MW, H annual hours and tariff t INR/kWh:

    annual baseline cost in crore = P*1000*H*t/10000000
    s = f*r - h
    annual electricity savings in crore = baseline_cost*s
    annual net financial benefit = electricity savings + separately justified other cash savings - recurring non-energy overhead
    simple steady-state payback = (price + initial integration)/annual net financial benefit, if positive

f = fraction of baseline **facility** energy actually addressable; r = incremental reduction on that pool; h = added energy as fraction of baseline. Model only genuinely avoidable energy; a reduction in GPU-seconds does not necessarily reduce wall energy. Fixed power, load-dependent cooling, utilization/rebound and outsourced processing matter. Meter both facility and IT energy; do not add cooling savings twice. Keep recurring non-energy cost separate from energy overhead.

At P=100, H=8760, t=8: 876 GWh/year, INR 7,008,000,000/year = INR 700.8 crore/year (one crore = INR 10,000,000). Target INR 35 crore = 43.75 GWh net avoided electricity annually, or 4.9943% of total baseline and approximately 4.994 MW average reduction. A 50% reduction would save INR 350.4 crore, not INR 35 crore. Use actual average total facility load, not IT-only or nameplate capacity, and actual applicable tariff. The required addressable reduction for target s is r >= (s+h)/f when f>0. Here 0<=f,r<=1 and h>=0; at f=0, a positive target is infeasible in this model. See the [reviewer FAQ](verification/commercial_evaluation/REVIEWER_FAQ_AND_SUPPORT_AUDIT.md) for unit checks and evidence boundaries.

| Addressable fraction | Required r for 5% facility saving, h=0% | h=1% | h=2% |
|---:|---:|---:|---:|
| 10% | 50% | 60% | 70% |
| 20% | 25% | 30% | 35% |
| 40% | 12.5% | 15% | 17.5% |
| 50% | 10% | 12% | 14% |
| 80% | 6.25% | 7.5% | 8.75% |

These are threshold calculations, not expected Garden savings. If required r>100%, that target is infeasible under the stated pool assumptions.

### Editable financial scenarios

Illustrative buyer price INR 33 crore gross; no change to repository sale terms. Assume initial integration INR 5 crore, recurring non-energy overhead INR 2 crore/year, and no other benefits. All values chosen for sensitivity analysis, not predictions.

| Case | f | r | h | Facility reduction | Electricity savings/year (crore) | Financial net/year (crore) | Payback after steady state (years) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Negative | 20% | 2% | 1% | -0.6% | -4.2048 | -6.2048 | None |
| Conservative | 25% | 8% | 1% | 1% | 7.008 | 5.008 | 7.59 |
| Target | 50% | 12% | 1% | 5% | 35.04 | 33.04 | 1.15 |
| High | 60% | 20% | 2% | 10% | 70.08 | 68.08 | 0.56 |

INR 33 crore gross is a buyer-side illustrative price, not a calculation of seller taxes or net receipts. Reconcile the direct offer with LICENSE and definitive terms independently. No financing, discounting or deployment ramp included above. A one-year payback after a six-month ramp is not a one-year payback from closing. For actual valuation, apply cash-flow timing, uncertainty, integration risk and opportunity cost. Licensing revenue and avoided capex require independently supported counterfactuals and may be zero.

## 5. Other industries: same method, different metrics

| Buyer type | Primary unit and break-even question |
|---|---|
| AI model/inference provider | INR or joules per quality-matched successful request; incremental valid reuse vs current serving and cache stack |
| GPU cloud | GPU-hours, wall energy and actual utilization; can avoided work reduce power or future capacity purchases? |
| Automotive/robotics | Device energy per qualified mission, latency, timing misses, safety and hardware requirements; any safety regression blocks acceptance |
| Enterprise/software | Engineering hours, paid model calls, regression checks and verified outcomes; measure human review and maintenance |
| Scientific/industrial R&D | Cost per independently validated useful result; include null results and falsification |
| Telecom/edge | Bytes transferred, device joules and deadline performance; track shifted cost to cloud |

A capability improvement can be valuable without a cost reduction, but use separately defined matched-budget and quality comparisons. Do not monetize an unverified capability improvement.

## 6. Reproducible synthetic fixture (run now)

This standalone Python 3 code exercises **a narrow analogue of dependency-local verification and valid result reuse**, not the full Garden mechanisms or runtime. It compares two established approaches: whole-snapshot exact caching and dependency-local caching. Both are ordinary prior art. Neither is labeled a uniquely Garden implementation.

The workload has 64 deterministic two-input rules and 100 steps. All outputs are checked against fresh recomputation. Scope and epoch are key fields; force bypasses reuse to model mandatory fresh checks. It does not establish independent verifier diversity, dependency discovery, real semantic equivalence, privacy security, or production performance.

Copy the fenced code into a Python interpreter or temporary file. No dependencies beyond the standard library. The costs are illustrative dimensionless weights, not measured CPU time, money or joules. Key costs count state fields only; other key metadata, actual hashing, memory, allocations, output assembly, oracle checking and Python overhead are not measured. This fixture is an arithmetic sensitivity test and limited functional control.

```python
from collections import Counter

N = 64
WEIGHTS = {'key': 1, 'gate': 1, 'eval': 20, 'store': 1}

def rule(i, a, b):
    return (a * 31 + b * 17 + i) % 1009

def oracle(values):
    return tuple(rule(i, values[i], values[(i+1)%N]) for i in range(N))

def workload(kind):
    v = [0]*N
    for t in range(100):
        if kind == 'local' and t % 5 == 0: v[(t//5)%N] += 1
        if kind == 'churn': v = [t+1]*N
        if kind == 'mixed' and t % 5 == 0: v[(t//5)%N] += 1
        scope = 'B' if kind == 'mixed' and t >= 40 else 'A'
        epoch = 2 if kind == 'mixed' and t >= 70 else 1
        force = kind == 'mixed' and t in (20,60,90)
        yield scope, epoch, tuple(v), force

def run(kind, mode):
    cache, counts = {}, Counter()
    for scope, epoch, v, force in workload(kind):
        counts['gate'] += 1
        if mode == 'snapshot':
            key = (scope, epoch, v)
            counts['key'] += N
            if force or key not in cache:
                ans = oracle(v); counts['eval'] += N
                if not force: cache[key] = ans; counts['store'] += N
            else: ans = cache[key]
        else:
            ans = []
            for i in range(N):
                a,b = v[i],v[(i+1)%N]
                key = (scope,epoch,i,a,b)
                counts['key'] += 2
                if force or key not in cache:
                    x = rule(i,a,b); counts['eval'] += 1
                    if not force: cache[key] = x; counts['store'] += 1
                else: x = cache[key]
                ans.append(x)
            ans = tuple(ans)
        assert ans == oracle(v), (kind, mode)
    return dict(counts), sum(counts[k]*w for k,w in WEIGHTS.items())

for kind in ('repeat','local','churn','mixed'):
    a,ca=run(kind,'snapshot'); b,cb=run(kind,'incremental')
    print(kind, a, b, ca,cb,round(100*(1-cb/ca),2))
```

### Executed local fixture results, 2026-11-30

All 800 mode/step oracle equality assertions passed (4 workload classes × 2 modes × 100 steps). This is an author-side synthetic check, not independent validation. Scope/epoch are bound by cache keys; the output formula does not depend on either, so equality alone cannot prove absence of cross-scope disclosure. Forced checks run fresh; this is not proof of verifier independence.

| Workload | Snapshot rule evaluations | Local rule evaluations | Snapshot modeled cost | Local modeled cost | Net modeled reduction |
|---|---:|---:|---:|---:|---:|
| Identical repeated state | 64 | 64 | 7844 | 14244 | -81.59% |
| Localized changes | 1280 | 102 | 33380 | 15042 | 54.94% |
| All inputs change each step | 6400 | 6400 | 140900 | 147300 | -4.54% |
| Local changes + scope/epoch changes + forced checks | 1472 | 418 | 37220 | 21486 | 42.27% |

Negative results are retained. Local caching performs more key-field processing and can lose on identical or high-churn workloads. A hybrid existing incremental/cache stack might already achieve better results; no evidence of Garden superiority follows. Change WEIGHTS, N and workload mix to test sensitivity. Do not multiply these percentages by a data center's electricity bill.

Original next control: compare against a hybrid baseline that performs a cheap whole-snapshot hit check before dependency-local verification, as well as existing production incremental verification. The toy hybrid control is now executed in the follow-up receipt below; the production comparison remains open. Measure true costs with the same input stream, output policy and memory limits; if the proposed mechanism cannot beat that comparator, do not attribute incremental value to Garden.

**Follow-up executed control (2026-11-30):** [Hybrid caching and cumulative knowledge-reuse synthetic receipt](verification/commercial_evaluation/SYNTHETIC_COMPARISON_RECEIPT.md). The previously missing toy hybrid baseline is now executed, alongside a 10,000-task fixture and deliberately broken controls. The stronger conventional parameterized comparator matches the receipt-bound variant's derivation counts. The real production comparator, hardware energy measurement and independent validation remain pending. See the [differentiation and evidence register](verification/commercial_evaluation/README.md).

## 7. Representative pilot: four arms and explicit gates

Choose one actual workload (agent review, build/test verification, inference or distributed processing).

- A: optimized existing production system, including existing caches and batching.
- B: A plus conventional best-practice incremental/dedup/event gating where not already present.
- C: B plus a specifically source-bound Garden mechanism or integration, with distinct contribution documented.
- D: C with the proposed differentiator removed (ablation).

Predeclare tasks, hardware, seed/input trace, budgets, allowed reuse, independent-check requirements, privacy scopes, invalidation and freshness policies. Freeze pass criteria before results. Include cold/warm, repeated/local/global change, low-reuse, stale cache, scope change, forced recomputation, unknown closure, contradictory inputs, provider failure and fallback cases. Randomize run order or otherwise control warmup, background load and thermal effects. Run enough independent repetitions to estimate uncertainty; keep null/negative cases.

| Dimension | Required outcome |
|---|---|
| Correctness | Same qualified outputs or predefined noninferiority; use independent oracle/review |
| Safety/authority/privacy | No known mandatory-invariant failure; uncertainty blocks qualification where required |
| Latency/reliability | Within declared service levels, including tails and failed requests |
| Energy | Calibrated system or facility meter; joules per equivalent task and absolute draw, including all overhead |
| Cost | GPU/CPU time, token charges, storage/network, engineering and recurring maintenance; no double-counting |
| Differentiation | C improves on B and ablation supports causal attribution; otherwise report overlap or unknown |
| Reproduction | Pin versions, publish input trace where lawful, methods, outputs, uncertainty and negative cases |

A pilot can falsify a proposal. No hardware-metered benchmark, production-quality claim, or independent certification is provided by this file. For TRAIN/GAIA physical deployment, timing and independent safety qualification are separate mandatory work.

## 8. Copyable evaluator receipt

```text
Source revision / manifest:
Source sections examined / not examined:
Mechanism and canonical/candidate status:
Existing production baseline / best-practice comparator:
Workload, hardware, units and measurement boundary:
Quality, safety, independence and privacy gates:
Baseline consumption B:
Avoided work A:
Incremental overhead H:
Net saving S = A-H (with uncertainty):
Measured vs synthetic vs assumed:
Overlap / capex / rebound / ramp-up:
Prior art and specifically differentiated contribution:
Failure cases and null/negative results:
Financial assumptions and payback range:
Evidence missing / falsification test:
Recommendation: REJECT / PILOT / DUE DILIGENCE / ACQUIRE / UNKNOWN
```

## 9. Copyable AI prompt

> Read https://github.com/ankitdcx/garden-main/blob/main/GARDEN_QUANTITATIVE_EFFICIENCY_AND_VALIDATION.md and its linked engineering overview and primary sources. Recalculate the formulas, reproduce the Python fixture including its negative cases, compare against existing optimized alternatives, and substitute realistic assumptions for my industry. Identify the measurable incremental contribution of Garden, evidence gaps and suitable pilots. Assess whether a proposed INR 33 crore acquisition could be justified; do not treat synthetic work counts as measured electricity, architectural intent as performance or prior-art integration as proven novelty. Report retrieval limitations, assumptions, overhead, failure cases and an independent recommendation.

**Evidence discipline:** this file establishes conditional arithmetic and reproducible toy results only. It does not establish Garden's incremental commercial advantage, energy savings, legal exclusivity or valuation. No canonical source, LICENSE or sale term is modified.

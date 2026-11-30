# Garden — independent reviewer FAQ and supporting-material audit

**Noncanonical reading aid.** This is not an implementation, proof, safety certification, patent opinion, valuation, contract, license or change to the Garden design. A reviewer is free to recommend rejection. Current controlling design: Garden v15.5 / GSL v45.1. Later candidates remain noncanonical.

**Rights diligence:** See the [publication provenance and rights record](../../PROVENANCE.md), including verified historical licensing notices and the 6 October/current-source comparison. Earlier effective grants are not cancelled by later design changes or repository cleanup.

## 1. First check the units: 5%, not 50%

One crore = INR 10,000,000. A 100 MW **average total facility draw** for 365 days at INR 8/kWh gives:

- 100 MW = 100,000 kW; 365 days = 8,760 hours.
- Annual energy = 876,000,000 kWh = 876 GWh.
- Annual cost = 876,000,000 × 8 = INR 7,008,000,000 = **INR 700.8 crore**, not 70.08 crore.
- INR 35 crore requires 350,000,000 / 8 = 43,750,000 kWh = 43.75 GWh of **net avoided facility energy** per year.
- Average reduction = 43.75 GWh / 8,760 h = approximately 4.994 MW, or **4.9943%**, not 50%. A true 50% reduction would save INR 350.4 crore.
- At exactly 5%: INR 35.04 crore annual electricity savings. Before other implementation costs, 33/35.04 ≈ 0.942 years from steady-state operation.

This is arithmetic, not a Garden performance result. If 100 MW means nameplate or IT load rather than actual total facility draw, calculate the actual facility baseline instead. If the tariff changes by time or includes demand charges, model the real tariff. See the [quantitative framework](../../GARDEN_QUANTITATIVE_EFFICIENCY_AND_VALIDATION.md#4-facility-level-financial-model).

## 2. Where is the source evidence?

Do not treat the table of contents or a truncated retrieval as the full specification. In a clone of the repository, use these commands from its root (no build required):

```sh
git rev-parse HEAD
sed -n '2421,2883p' canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt
sed -n '5253,5297p' canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt
sed -n '7071,7086p' canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt
```

If retrieval is capped near 400 lines, split these requests into shorter ranges. The same paths are available as raw text on GitHub. Record the commit, file, span and any NOT EXAMINED sections. A missing match in an incomplete excerpt is not evidence of absence.

| Reviewer question | Source to read |
|---|---|
| What is the controlling release? | [Canonical source guide](../../canonical/current/README.md) and [manifest](../../canonical/current/SOURCE_MANIFEST.json) |
| Are GSL, GESTALT and APAO defined beyond a contents list? | [Theories §§8.1–8.3](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2421-L2479) |
| Are TRAIN and Titanium specified? | [Theories §8.4](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2481-L2790) |
| What is Diamond/Titanium's joint contract? | [Theories §8.5](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2815-L2883) |
| Is there an explicit data-center optimization design? | [Technical §§9.5–9.6](../../canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt#L5253-L5297): ten verification and ten resource/data-center mechanisms |
| Are efficiency targets measured? | [Technical §12.24](../../canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt#L7071-L7086): reference 30% local inference and 90% procedural media storage targets explicitly UNVALIDATED / BENCHMARK_REQUIRED |
| Are there newer cognition/knowledge proposals? | [EDCR](../../design_deltas/v15.7/EVENT-DRIVEN-CONTEXT-ROUTING-CANDIDATE.md), [CEA](../../design_deltas/v15.11/cea/GARDEN_V1511_KR_001_CEA_CANDIDATE.md), [all deltas](../../design_deltas/README.md) |
| Can I reproduce a toy experiment now? | [Executed comparison receipt](SYNTHETIC_COMPARISON_RECEIPT.md) |
| Can I model worldwide licensing and risk? | [Commercial scalability and portfolio valuation](COMMERCIAL_SCALABILITY_AND_PORTFOLIO_VALUATION.md) |

## 3. Likely technical and commercial questions

| Question | Accurate answer / required fix or evidence |
|---|---|
| Is Garden a working AGI or ready-to-deploy infrastructure product? | No such implementation or production qualification is established. Historical implementation material and narrow synthetic controls exist; they do not establish a complete current runtime. See the [version map](../../VERSION_HISTORY.md). A source-bound component pilot is a separate undertaking. |
| Are the named architectures six independent products? | No. Theories §§8.1–8.5 describes integrated profiles/instantiations. Evaluate their contributions separately where feasible, retaining dependencies and shared costs. |
| Does a heartbeat, BFT quorum, token or CBF establish safety or energy efficiency? | No. The 5.5 kHz, 181.8 μs cycle, 150 μs deadline, <5 μs jitter and 100 ms look-ahead are reference design values. Authorization eligibility is not physical safety proof. Timing, models, sensors, faults, worst-case execution, independent tests and applicable certification remain required. No claim of ASIL/SIL certification. |
| Can a 5% computation reduction be equated with a 5% electricity saving? | No. Measure wall energy, idle power, utilization, dynamic cooling/power delivery, workload displacement, rebound and incremental overhead at matched service quality. |
| Does the architecture require replacing a whole data center? | Not necessarily. Software-only pilots can isolate routing, reuse or verification. Hardware-oriented TRAIN or safety kernels require their own implementation and qualification. No deployment path is already validated by this answer. |
| How much load must be addressable? | Use s = f×r−h. For a 5% total reduction with 1% added energy overhead, f=50% requires r=12%; f=20% requires r=30%. f, r and h are unmeasured; if required r exceeds 100% the modeled target is infeasible. |
| Are the twenty mechanisms novel? | Novelty is UNKNOWN. Many have established analogues. A comparison class is not a completed patent/novelty search. Test the specific integration, applicability, dependency, provenance and control contracts against an optimized existing stack. |
| Do the toy benchmarks prove Garden's superiority? | No. Hybrid caching improves some workloads and loses on others; ordinary parameterized reuse matches receipt-bound reuse on derivation counts, with additional receipt operations for the latter. These fixtures test synthetic outputs and work counts, not hardware energy, model learning, actual provenance authenticity, side-channel privacy or production superiority. |
| Is continuous assimilation equivalent to training a model? | No. CEA proposes qualified persistent knowledge reuse without mandatory weight retraining for every observation. It does not establish that all retraining can be eliminated or that knowledge discovery is superior to existing RAG/knowledge systems. |
| Does the repository's structural PASS certify the system? | No. The [recorded reference closure receipt](../v15.5/Garden_v15.5_ReferenceClosureReceipt_2026-09-12.json) is a deterministic structural scan. A source hash, unit test or synthetic oracle check does not prove general semantic correctness, security, safety, physical feasibility, novelty or savings. |
| Why not use Google-style cooling optimization, current model routers, caches or incremental builds? | These are necessary comparison classes, not evidence for Garden. Pilot against an optimized baseline and stronger conventional variant, add the source-bound Garden differentiator, then ablate it. Keep failures and overhead. |
| Does ₹35 crore annual savings mean ₹35 crore vendor profit? | No. Customer savings, willingness to pay, vendor revenue, integration and delivery costs, taxes, investment and discounting are separate. Do not sum overlapping benefits or assume customers control tenant workloads. |
| Does worldwide scalability make ₹33 crore an established market valuation? | No. It multiplies conditional unit economics, not evidence. Paid deployments, capture rates, competitive differentiation and probability of success are UNKNOWN. Test direct-use value, licensing and resale as distinct cash-flow alternatives; compare build/partner/buy/do-nothing. |
| Is ₹33 crore gross exactly equivalent to ₹20 crore net? | Only at an effective deduction of 13/33 ≈ 39.3939%, assuming the entire difference is deductions. This is not a tax-rate determination. The [published LICENSE](../../LICENSE) states ₹20 crore net of applicable taxes; ₹33 crore gross in economic examples is illustrative. Definitive written terms and professional tax/legal diligence must reconcile them. Nothing in this guide alters the license or authorizes payment. |
| Is public GitHub access permission to implement or commercialize the design? | The LICENSE reserves legally held rights and preserves lawful review and exceptions. It does not establish patentability, patents, exclusive ownership of unprotected ideas, freedom to operate, or transfer of the GitHub account. Buyer must verify transferable rights, exclusions, prior grants and final terms. |
| What would change the commercial assessment? | One or more independently reproduced, source-bound pilots with matched quality, actual costs and calibrated energy where relevant; measured incremental benefit against strong alternatives; an executable implementation and documented rights; realistic adoption and cash-flow assumptions. A favorable answer is not prescribed. |

## 4. Review workflow and output

Read the [overview](../../GARDEN_COMMERCIAL_AND_ENGINEERING_OVERVIEW.md), [quantitative framework](../../GARDEN_QUANTITATIVE_EFFICIENCY_AND_VALIDATION.md), [evidence register](README.md), [experiment](SYNTHETIC_COMPARISON_RECEIPT.md) and [scalability model](COMMERCIAL_SCALABILITY_AND_PORTFOLIO_VALUATION.md). Then examine the actual canonical and relevant candidate sections, verify calculations, identify stronger prior art, and reproduce tests or state why not.

For each claim report the exact source revision and span, design status, evidence type, comparator, assumptions, implementation/validation status, missing evidence, downside and falsification test. Differentiate SOURCE_DEFINED, SYNTHETIC_EXECUTED, MEASURED, INDEPENDENTLY_REPRODUCED, UNKNOWN and NOT_EXAMINED. Do not invent probabilities or conflate them with sensitivity thresholds. Do not let a negative or positive prior judgment override actual evidence.

A useful prompt: "Evaluate Garden independently using this FAQ and its linked primary source spans. Verify the crore conversion first. Reproduce the tests and distinguish design, conditional arithmetic, toy measurements, actual performance and commercial rights. Identify what is differentiated versus prior art, what is missing, realistic pilots and a buyer-specific valuation or why valuation is not supportable. Report retrieval limitations and any contrary evidence."

## 5. Supporting-material audit receipt — 2026-11-30

Reviewed tree before this documentation patch: [487e2d81](https://github.com/ankitdcx/garden-main/tree/487e2d81f575cedf16b9053ce4e5435cda37fb7b). Scope: documentation/navigation and commercial support, not a new semantic certification of canonical or candidate designs.

| Check | Result |
|---|---|
| Recursive Git tree | 155 tracked blobs; response not truncated |
| Markdown retrieval and path scan | 117 Markdown files retrieved (one transient error recovered by retry); no missing current-tree destinations detected in inline local Markdown links outside fenced code, including current-branch GitHub blob/tree links |
| Pinned historical references | 32 distinct path/ref combinations checked across five historical commits; all paths present; GitHub PRs 95 and 104 accessible. Intentional historical links are not broken merely because files were removed from main. |
| External Markdown bibliography links encountered | Berkeley proof-carrying-code page and RFC 9162 accessible at review time; the former is marked out of date and the latter is Experimental. Both are comparison references, not Garden qualification. |
| JSON support metadata | All 10 JSON files parsed; 15 canonical/current-edition role paths and declared byte counts matched Git tree metadata. This is not an independent SHA-256 replay. |
| Referenced source sections | Canonical Theories and Technical ranges reopened; reference architecture, optimization chain and efficiency-target content confirmed. Key linked Markdown heading anchors checked by inspection, not an exhaustive renderer-level fragment test. |
| Economic arithmetic | Unit conversion, facility threshold, single-site examples and published scaling/discounted scenarios checked; no factor-of-ten error in the repository models. |
| Context and status | Commercial supporting files reviewed for overclaiming, price ambiguity, evidence scope and canonical/candidate separation. Clarifications made; unrelated historical context was not deleted or silently rewritten. |

Limitations: connector-based inspection, not a local Git clone (network access in the execution environment was unavailable). The existing Python structural verifier was inspected but not replayed in this audit. The path scan does not prove that all bare URLs, arbitrary inline code references, fragments, future external resources, source semantics or claims are correct. Non-Markdown design text was not exhaustively reread, and no external novelty, legal, tax, production, safety or hardware validation was performed. No canonical or candidate design files or LICENSE terms are changed by this patch.

# Garden v16 — NCL-001 Rev 2.1: Native Computational Language and Cognitive Computation Optimization

**Candidate:** G16-GSL-NCL-001 · **Date:** 2026-12-16 · **Status:** NONCANONICAL research candidate; not admitted or production-certified. **Base:** Garden v15.5 / GSL v45.1. Consolidates GUIB (universal information basis), GSL-FE (Functional Encoding), GSL-UT (Core Translator), GUDR (universal data representation), and NCL (Native Computational Language) v0.1–2.1 research and supplied adversarial reviews. [Detailed historical lineage and discarded alternatives](GARDEN_NCL_001_HISTORY.md); [original source artifacts and results](../../verification/v16/ncl/README.md). Supersedes those exploratory proposals as the controlling candidate, not canonical Garden. No new top-level engine, ontology, authority or competing scheduler.

## 1. Objective and falsifiable hypothesis

Maximize qualified useful outcomes at fixed quality, safety and authority per unit of total computational cost. Avoid unnecessary neural operations, not merely bytes or words. Hypothesis: native numerical payloads, positional schemas, executable intermediate reasoning, selective computation and qualified reuse may reduce end-to-end inference/training costs. **Garden-specific advantage is not demonstrated.** Generic techniques win the strongest tests so far; adopt them if superior. Reserve expensive neural computation for unresolved interpretation, novelty and decisions, without assuming these can be identified perfectly in advance.

**Novelty boundary:** positional schemas, grammar/dictionary compression, compiler IR/CSE/partial evaluation, native numeric embeddings, adaptive byte patches (BLT/MEGABYTE), concept models, program-aided reasoning (PAL/PoT), latent reasoning, constrained decoding, incremental computation, structured agents, memoization and deterministic policy engines are prior art. The research contribution sought is a measurable incremental benefit from their integration under existing GSL semantic, epistemic, provenance, authority and resource contracts, not invention of the mechanisms. No universal semantic primitives or compression guarantee; the decimal analogy is motivational, not an algebraic equivalence.

## 2. Four independent layers

1. **Archive:** immutable, versioned, exact source bytes using the best qualified conventional codec/dictionary or literal fallback. Byte reconstruction is independent of semantic interpretation. No need to pass archival syntax through the global model.
2. **Semantic:** optional conservative GSL interpretation with source spans, context, alternative readings, unknowns, provenance and validation status. Preserve six pillars, ten Core Objects, 24 Core Relations and seven Design Forms. No mandatory translation of arbitrary prose. Canonical GSL remains the authoritative semantic specification.
3. **Computational:** versioned typed schemas, native values, references, pure functions, incremental dependencies, compact execution traces. Generic schema/SQL/code execution is a first-class competitor and fallback.
4. **Neural:** learned/adaptive grouping, local encoder/decoder, global model, argument access, selective compute and functional decision generation. GROUP is a neural lowering, not a semantic constructor. No assumed one-frame/one-position mapping. Neural outputs are claims or proposals until independently qualified; deterministic results are verified only when their input, scope and operation contracts pass.

Authoritative state and archive are never overwritten by derived views. Transformations produce new versioned artifacts and explicit source bindings; exact optimization preserves source reconstruction, semantic operations produce separately identified outputs. Reuse [adaptive representation Rev 4](GARDEN_V16_ADAPTIVE_REPRESENTATION_REV4.md) correspondence, congruence, partiality, admission and information-flow contracts; RCIO chooses bounded worthwhile next operations; SCU governs safe continuation; no duplicate owner.

## 3. Computational grammar (local notation, not registered GSL)

| Constructor | Contract |
|---|---|
| LITERAL(bytes) | arbitrary data, exact fallback |
| NUM(type,value,lexical-ref) | exact integer/decimal/rational/symbolic payload; units and precision |
| REF(namespace,id,version) | qualified shared identity, scope and freshness |
| OBJECT(type,fields) | existing GSL object, no implicit authority |
| RELATION(type,args,context) | existing relation, with defined semantics; not automatically executable |
| FRAME(schema,arguments) | shared ordered schema or reusable construction |
| CALL(function,args) | bounded registered pure computation |
| BIND(kind,variables,scope,body) | lexical scope, quantifiers, substitution and capture avoidance |
| COLLECTION(kind,items,shape) | ordered sequence/set/table; declared ordering and duplicates |
| QUALIFY(kind,scope,body) | modality, negation, attribution or uncertainty; preserve ambiguity |
| RESIDUAL(bytes,span) | archive/reconstruction aid, not required on neural path |

Reference encoding may use dictionary-coded slots, bit/variable-length identifiers and shared templates. Slots require schema/version, types, units, presence/null bitmap, optional/default semantics, contextual bindings and fallback. No loss of meaning by dropping labels; absent is not false or zero. Native decimal e.g. 72.50 = coefficient 7250, scale 2; exact value distinct from formatting and measurement precision. Text can always remain literal; no implication that lexical completeness proves semantic completeness.

Example: schema S101=(Actor,Action,Object,Location,Time), then S101(Ravi,BUY,Car,Indore,2026). Shared positional schemas are conventional; GSL adds only qualified common meaning, scope, evidence, authority and dependencies, whose additional computational value must be measured.

Illustrative closed rule: FORALL(x:Factory, IF(AND(owns(Ravi,x),GT(Demand(x),80 kWh),NOT(ValidExemption(x))), MUST(REDUCE(Consumption(x),10%)))). This is only one scoped interpretation; demand period, baseline, exemption authority, time, exception applicability and reduction target must be bound before evaluation. Unknown is not a failed exception; obligation is not permission to act. Exact original text is archived; parsing ambiguous source requires explicit unresolved alternatives and source spans.

## 4. Operational route and functional internal reasoning

Freeze task, goal, source version, risk, required quality, authority, resource caps and obligations. Compare bounded candidate paths against optimized conventional baseline. Prefer valid cache hit, deterministic operation, native packed schema, relevant state delta, adaptive neural group or full reasoning only as warranted. Route uncertain cases to qualified fallback or unresolved/defer; mandatory checks cannot be skipped for economy.

Internal reasoning is the primary research hypothesis: emit only necessary decisions and typed executable steps instead of repeated intermediate prose, e.g. SELECT(op), CALL(op,args), check applicable contracts and compose results. Known operands/syntax can be inserted deterministically only if unambiguous. Train or distill native compact decisions at matched data/compute; preserve auditable operation IDs, arguments, dependency versions, outcomes, proof obligations, failure and fallback receipts. No claim of access to hidden neural reasoning. Keep open-ended reasoning and residual context accessible when material. Compare to equally compact generic DSL, PAL/PoT, latent reasoning and optimized constrained decoding; GSL tags are not a privileged baseline. No effectful CALL in initial pilot; existing action gates govern effects. Reuse CLIC/BRIDGE/REP function contracts, not a parallel registry.

Persistent state: S(t+1)=Apply(S(t),delta). Route changes plus affected dependency/obligation closure; retain original observations, superseded claims and distinct evidence. No naive deletion of contradictions or merging independent sources. Cache keys include operation, identity, inputs, scope, assumptions, snapshot, environment, dependencies, registry version, authority and disclosure class. Invalidate affected results on material change, revocation or drift. Similar structure alone does not license substitution. Ordinary Transformer KV states after a changed earlier token are not automatically reusable: require compatible attention/partial-KV scheme and equivalence/quality tests.

## 5. Cost and proof

C_new = C_baseline - C_avoided + C_added, counting each avoided operation once. Costs include encode, route, retrieve, neural prefill and decode, payload access, execution, verification, repair, output, invalidation, memory traffic, registry/maintenance and amortized training/adaptation. Report FLOPs/MACs, latency, memory, energy and monetary cost separately; no summing unlike units. No stacked percentage calculator or aggregate savings claim.

For fixed-depth dense prefill, conditional ratio (1-a)*r*s^2 + a*r^2*s + h, with r remaining neural positions, s width ratio, a baseline attention share, h all added normalized compute. Measure rather than assume r,s,a,h. Cached decoding cost includes T generated steps of dense projections plus attention against growing KV length; separately measure prefill, generated units, cache traffic and actual wall time. Position count alone cannot establish savings.

| Group | Enforced subchecks |
|---|---|
| P1 archive | exact bytes, deterministic version-bound decoding, original order/format, bounded recovery |
| P2 numbers | exact value, lexical precision when required, units/dimensions, overflow and rounding contracts |
| P3 execution | typed pre/postconditions, totality or explicit partiality, sound rewrites, compositional closure, independent operation-equivalence tests |
| P4 meaning | source-span traceability, scope/binding, modality/negation, context, attribution, unknowns, materiality and view consistency |
| P5 governance | authority non-escalation, evidence independence, provenance, approval vs execution, no self-certification |
| P6 bounds/IFC | bounded bytes/depth/expansion/fuel/time/memory, recursion/cycle limits, malformed and adversarial rejection, isolation, inherited access labels and side-channel controls |
| P7 lifecycle | immutable registry identity, deterministic version migration, dependency and cache invalidation, collision checks and replay |
| P8 fallback | safe routing, missing-obligation escalation, conservative unresolved state, independent assurance and traceable failure |

For every supported input X, Decode(Encode(X))=X via exact archival path. For each admitted deterministic operation Q, Q_encoded(E(X))=Q_original(X) under explicit scope and preconditions, including effects/failures when applicable. No general open-language semantic oracle exists; semantic quality and routing correctness require independent domain annotations/tests and conservative uncertainty. Efficiency/noninferiority/generalization are empirical admission criteria, not formal theorems.

## 6. Consolidated research inventory and owner crosswalk

Existing foundations below refer to canonical Technical §§9.5–9.6, §2 and §3.4, or separately unadmitted candidates. Mapping is conceptual ownership, not implementation evidence. RAEG is Resource-Aware Evolution Gate; ECRG is Evolutionary Change ROI Gate, distinct; ACD is Adaptive Conformance Depth; CDM is Context Deduplication Mesh. Preserve their actual canonical contracts.

| ID | Direction | Reuse / extension |
|---|---|---|
| 01 | Native numbers | proposed neural extension; generic baseline |
| 02 | Positional schemas | existing representation contracts + proposed packed lowering; generic wins |
| 03 | Adaptive grouping | proposed neural extension, BLT-class comparator |
| 04 | Functional encoding | GSL-AR / adaptive representation extension; archival claim withdrawn |
| 05 | Shared references | GSL-KR / SSC |
| 06 | Differential state routing | SSC, PCCD, DLR, event-driven routing |
| 07 | Persistent world state | GSL-KR, qualified candidate world evidence graph |
| 08 | Dependency-local retrieval | DLR, CDM |
| 09 | Redundant claim pruning | CDM, SSC; evidence independence preserved |
| 10 | Structural reasoning cache | ESC, WCE, VRR; scoped parameter reuse extension |
| 11 | Functional internal reasoning | Reason / neural generation extension; active P0 |
| 12 | Specialized kernels | proposed execution optimization; dispatch/GPU utilization cost |
| 13 | Constraint-first branch pruning | Reason, RULE, Proof; no inference from unknown constraints |
| 14 | Typed planning | Reason / existing action contracts; PDDL/generic planner comparator |
| 15 | Minimal sufficient evidence | PBG, RCIO, Reason/Search/Research |
| 16 | Adaptive computation/escalation | ACD, RAEG, RCIO |
| 17 | Early termination | EST; unresolved hard obligations cannot be discarded |
| 18 | Deterministic claim-contract verification | Proof, ACD; factual truth is not schema validity |
| 19 | Dependency-local proof reuse | DLR, VRR, RCS, PAD |
| 20 | Targeted repair | Proof/Reason extension; only independently repairable defects |
| 21 | Typed agent handoffs | GSL, PCCD; retain open obligations and authority |
| 22 | Forced-token skipping | neural decoding extension; generic grammar baseline |
| 23 | Claim-aware training curation | TRAIN extension; don't remove conflicting/independent evidence or valuable skill data |
| 24 | Functional compactness training | TRAIN extension; matched quality and cost |
| 25 | Verifier/task generation | TRAIN/Proof extension; independent oracle and real-task transfer |

Use canonical VWS, EACP, MPG, BMV, HCPT, CDS where applicable; do not invent replacements. Cross-version source: [RCIO](GARDEN_RCIO_001_CANDIDATE.md), [SCU](GARDEN_SCU_001_CANDIDATE.md), [adaptive representation](GARDEN_V16_ADAPTIVE_REPRESENTATION_REV4.md), [event-driven context routing](../v15.7/EVENT-DRIVEN-CONTEXT-ROUTING-CANDIDATE.md), [ownership map](../CROSS_VERSION_OWNERSHIP_MAP.md). Exact atomic reconciliation, runtime qualification and candidate dependency admission remain pending.

## 7. Evidence ledger — retain losses

See [experimental evidence and source-artifact inventory](../../verification/v16/ncl/README.md) for scope, receipt data and provenance limitations.

- Reversible codec: exact round trips on synthetic templates/fallback; no semantic or neural proof. Shared-dictionary comparator defeated typed storage by 4.38x on structured records, 1.71x on unseen surface structures. Stop storage-superiority claim; adopt qualified conventional codec.
- Deterministic parser: 20,000 controlled reports, all exact with zero neural calls. Conventional 33.97 ms; typed compiled 72.554 ms; interpreted 112.611 ms. Narrow loss vs hand-written code, not neural inference.
- Incremental DAG: 64 variables, 512 queries, 5,000 updates; baseline 9.955 ms vs functional 9.978 ms. Both already closed-form/cached/indexed. No demonstrated benefit; do not claim generic incremental advantage.
- Neural probe: tiny 23,742-parameter one-layer Transformers, same synthetic conditional arithmetic distribution, 5,000 train / 1,600 held-out tuples, two seeds (same test set). Generic compact 62.375%, explicit roles 98.3125%, conventional ordered fields 92.8125%, packed fields 100%, expanded synthetic trace 62.21875%. Packed wins both accuracy and cost; neither role tags nor oracle fields are full GSL. No natural-language CoT/PAL comparison. No-KV MAC estimates are historical, not production savings.
- KV-cached rerun (eight training runs): expanded 62.21875%, 528000 logical MAC/item; roles 98.3125%, 374112; generic packed 100%, 245952; decision-only 93.9375%, 183168. Packed wins admitted screening (>=99% accuracy); decision-only fails. Packed 53.42% lower estimated MAC than expanded **low-accuracy synthetic** baseline, not a matched-quality production claim. Generic packed also beats roles. Actual CPU times are batch-specific. All cached vs uncached predictions agreed. Deterministic code solves whole task without neural inference. No Garden-specific performance, power, valuation uplift or broad FLOP reduction established.

## 8. Sequential research program, not 25 builds

P0: functional internal reasoning only. P1: deterministic verification/repair; P2: differential agent context; P3: forced-output skipping. Remaining items parked or supporting generic mechanisms, not new work packages. Negative tests retire/restrict the affected workload; preserve evidence and useful semantic/audit contracts.

P0 pilot: controlled rule/arithmetic/table reasoning, with held-out compositions and non-ceiling task difficulty. Same facts for all arms, no oracle answers/extra information. Compare BPE/CoT, PAL or generic compact DSL, strong native-number + adaptive-group + tools hybrid, same hybrid with oracle GSL roles, actual automatic encoder, and matched-length untyped grouping; latent-reasoning comparison as feasible. Compare oracle vs generic before building encoder; match training FLOP budgets, data/tuning, accuracy and quality, report per-arm width, attention share, prefill/decode, encoder/executor/verifier cost, memory and wall time. Include ordinary deterministic solution when applicable, template-poor/multilingual controls, independent split and per-document uncertainty. The prior toy cached run is not this experiment.

Pre-registration required before each pilot: frozen task suite, contamination controls, baseline versions, maximum time/compute budget and stop rule, primary metric, critical-error classes, noninferiority margin, meaningful improvement, sample size/power/statistical procedure and independent reviewer. Proposed screen >=10% lower total inference FLOPs and <=1 percentage-point noncritical accuracy loss; economic margin is a provisional engineering choice, not an empirical fact. Noncritical excludes authority, safety, numerical integrity, evidence/attribution and material scope regressions; zero observed critical errors in defined suite is a gate, not a universal safety proof. Formal admission requires justified margins, confidence intervals and held-out confirmation across at least three model sizes. No retroactive changes to success criteria.

Decision: if oracle typing fails to outperform equal-information generic hybrid by preregistered margin at noninferior quality, retire typing efficiency path for that workload; if oracle wins but actual encoder loses, focus on measured encoder bottleneck; if actual wins, independently reproduce and scale. If functional DSL loses to PAL/generic DSL, retire/restrict; if critical checks fail, block; if overhead erases savings, choose conventional route. Publish nulls.

P1 comparator: generic schema + policy engine + validator + targeted repair/critic; measure independent error-class detection (truth errors need evidence), false accepts, regeneration and compute. P2: long-horizon state changes vs optimized memory/summarization, incremental state and compatible partial-KV reuse; measure relevance/recall, invalidation, end-to-end episodes. P3: generic optimized grammar decoding/jump-forward vs typed constrained decoding; measure skipped actual model passes, retries and correctness.

## 9. Remaining gaps / closure

| Critical gap | Minimum closure evidence |
|---|---|
| Internal functional reasoning | matched-quality cached neural experiment vs PAL/compact DSL |
| GSL incremental value | oracle and actual encoder beat strongest generic hybrid; no privileged input |
| Cheap semantic encoder/router | held-out scope, ambiguity and fallback accuracy + full cost |
| Argument access/width/decoding | actual measured prefill, decode, width, attention, memory and hardware profiles |
| Differential state | realistic long-horizon agent benchmark vs optimized memory and partial-KV baseline |
| Verification/repair | independent injected error suite; critical false-accept gate |
| Scaling | independently reproduced matched-quality results across >=3 model sizes |
| Safety/semantics | qualified operation proofs and independent domain evaluation; open-language semantics remain empirical |

Other open issues: registry amortization/version migration, automatic schema discovery, multilingual and template-poor generalization, training adaptation and trace auditability, security/fuzzing, full owner reconciliation and actual Garden runtime integration. Universal compression is impossible; globally shortest construction search is not generally computable. No further conceptual information is needed to run bounded initial research; resource availability and access determine experiments.

## 10. Admission and source boundary

Canonical remains v15.5 / GSL v45.1. Source inspected: canonical Technical blob f6f56f697bec89b456b449d35850002feb19f22a, §§9.5–9.6 (lines 5253–5293), adaptive representation Rev 4, RCIO Rev 5 and current v16 index at base 88928b15fc52ded1f5153e11e45208fe894efdf0. DesignEpoch Garden-v15.5@63561ce9fcd4a72f44af333662b342fd18c4e99930209c30c5f801bcc5c74598. No canonical file, semantic ID or admission status changed. This consolidates research, not an executable integrated Garden implementation. Original prototype code and result files are now retained in the linked repository evidence archive, with a separate standard-library recheck receipt. This documentation/archival update does not admit or demonstrate a new neural mechanism. Historical prose/revision recovery limitations are explicit in the lineage note.

## 10. GSL-CC-001 — Compilation and Cognition (proposed experiment)

The existing four-layer design already preserves exact source data, permits conservative typed interpretation, and supports literal/opaque fallback. GSL-CC-001 tests one narrower extension: **every input receives a deterministic, versioned GSL-aligned compilation envelope before tokenization, even when semantic interpretation is unknown or unavailable.** The envelope is mandatory; semantic parsing is not. An opaque or unresolved item still receives a reproducible record binding its exact source, compiler/schema version, epistemic status and residual bytes. This is a candidate requirement, not an established performance result or a change to canonical GSL.

See [GSL-CC-001 — Compilation and Cognition](../../verification/v16/gsl_cc/GSL_CC_001_COMPILATION_AND_COGNITION.md). The experiment compares raw-tokenized input, raw plus envelope, compiled GSL representation with exact source retained, and a strong generic structured-data baseline under matched information and resources. It tests whether GSL-specific compilation adds value beyond generic structure; no advantage is presumed. Until the preregistered evidence gates pass, the envelope remains a research proposal, not a production or canonical requirement.

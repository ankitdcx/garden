# G16-GSL-NCL-001 — design lineage and discarded alternatives

**Status:** HISTORICAL, NONCANONICAL. Archive reconciliation 2026-12-18. The sole controlling research candidate is [NCL Rev 2.1](GARDEN_NCL_001_CANDIDATE.md). These are successive experiments, not five independent modules. Do not implement the obsolete proposals alongside NCL, promote their claims, or count their benefits twice.

**Source boundary:** This is a detailed reconstruction from available December 16 conversation requests, supplied adversarial reviews, original prototype code and original results. It is not a verbatim recovery of every original assistant draft. Exact historical full-name wording for GUIB, GSL-UT and GUDR was not recovered independently; descriptive expansions below identify the concepts, not asserted formal original titles. Full textual drafts and older overwritten Library revisions were not recoverable from the available sources. [Artifact ledger](../../verification/v16/ncl/README.md) identifies the original bytes, rechecks and remaining source gaps. No private conversation export is published.

## 1. GUIB — universal information basis (the decimal analogy)

Original question: an LLM replaces text with token identifiers and performs costly matrix operations. Could a systematic compositional language do for all information what positional numerals do for numbers? Rather than representing every concept as an unrelated token, carry structure, with a small reusable vocabulary and uniform composition. The illustrative “ten information categories”, examples of six or ten slots each having 100 values, and boy/girl/man/woman and CHANGE examples were hypotheses, not canonical GSL.

- Construct identities from shared factors rather than store separate IDs for every combination. A toy case might share human/age/sex attributes; another uses CHANGE(subject, old, new, units, constraints) across prices, populations, speed and temperature. Fixed-slot capacity 100^6 = 10^12 (about 39.86 bits); 100^10 = 10^20. Capacity is not useful meaning, probability or compression. A 32k–128k flat vocabulary is about 15–17 bits per ID, not the same as compute per model position.
- The distinction between human-readable token ID digits, bits used to serialize IDs, and neural sequence positions is essential. Replacing a five-digit printed identifier with a glyph changes neither the underlying vocabulary ID nor the dense model work by itself.
- Positional numbers have fixed radix, place weight and arithmetic; concepts require order, context, binding, scope, world grounding, idioms, modality and ambiguity. No universal orthogonal/canonical semantic factorization has been established. Fixed ten axes overlap (e.g. relation/property, time/space, uncertainty). The number ten was arbitrary, not evidence for new primitives.
- Entropy bounds prevent universal lossless shrinkage; minimum construction search is not generally computable. A huge combinatorial code space may be mostly invalid. A finite permitted grammar defines valid expressions, not all truths.
- Prior-art boundaries raised by reviewers: conceptual dependency, semantic primes/NSM, componential analysis, Carnap-style construction, frame and conceptual semantics, AMR, universal ontologies, disentanglement identifiability, factorized embeddings, VQ and product quantization, adaptive byte groups and concept models. The historical reviews argued against a unique hand-designed universal semantic basis. These are recorded research comparisons, not a new independent literature survey.
- Three tractable remnants: closed-domain factor discovery, cross-domain operation sharing with typed constraints, learned codebooks with validation. Test held-out tasks, matched compute, bytes, accuracy, multilingual generalization and cost versus learned representations. No successful universal basis or GUIB-specific algorithm/benchmark was identified.

**Disposition:** reject universal digits, fixed radix and mandatory semantic decomposition. Retain systematic functions and reusable structure as hypotheses. Existing GSL ontology is unchanged.

## 2. GSL-FE — GSL Functional Encoding

The next proposal replaced purported semantic digits with a typed functional representation. Example MAX(2,5)=5: store an operation and its arguments; execute or reuse the operation without expressing it repeatedly in language. Another example SUM(RANGE(1,n)) can use n(n+1)/2 when its domain is exactly the positive integer inclusive range and arithmetic/overflow semantics agree. This is mathematical execution, not evidence that a model learns arbitrary text more cheaply.

Candidate representations: literal/raw bytes, exact typed values, references, dictionary slots, compositions, templates, reusable subexpressions, range/repetition/delta constructs, lazy/partial evaluation, compressed-data operators, caches and residuals. Select by cost; literal fallback preserves data rather than forcing a decomposition. Existing 10 Core Objects and 24 Relations maintain meaning and constraints; executable functions are separate from predicates and assertions.

The historical 25-upgrade discussion covered typed function registry, recursion and variable-length constructions, learned codebooks, reusable templates, common-subexpression elimination/hash-consing, content-addressed references, deltas, lazy and partial evaluation, operations on compressed data, context-bound result caching, dependency invalidation and adaptive representations. Retain these as mechanisms within the current 25-item owner crosswalk, not a parallel list of engines. The exact old numbering and full 25-row original draft are not available; the named mechanisms are preserved here and in the controlling specification.

**FunctionContract:** identifier/version; input and output types; pre/postconditions; mathematical/operational semantics; context; effects; authority; cost; error bounds; dependencies; invalidators; proof obligations; failure modes. Reuse CLIC/BRIDGE/REP rather than create a competing registry. Full metadata overhead must count; pure functions only for the pilot. Effectful writes, permissions and external calls remain under Garden authority/action gates, never granted by representation. Bound recursion, resource use and failure; no code injection.

Key FE obligations retained: exact round-trip for exact mode; explicit error bounds for approximate mode; type/context and authority preservation; independent evidence not implied by equivalence; raw fallback; all costs counted (FE-11); evidence independence (FE-12); hash collisions do not establish identity (FE-13); ontology unchanged (FE-15). Earlier discussion referred to 15 invariants; their operational substance is consolidated in NCL P1–P8, not claimed as a recovered verbatim numbered specification.

**Original targets, not results:** >=30% token, >=20% storage, >=10% execution improvement and noninferior reasoning. Review required strong comparators (dictionary zstd/zlib, Brotli, Arrow/Parquet/schema codecs, BPE, adaptive patches, generic code/tools, incremental query engine), proper overhead accounting (training, registry, encoder, selectors, lookups), scoped workloads and independent evidence. Storage and execution are different objectives. Defer learned codebook training, large registry and broad Garden integration until useful measured gains.

**Execution pilot:** [source](../../verification/v16/ncl/originals/gsl_fe_microbenchmark.py). 64 variables/groups, 512 queries, 5,000 updates. Both optimized conventional and interned functional DAG paths use indexed invalidation/cached range sums/closed form. 2,560,512 comparisons, 37 oracle samples, no mismatches. Historical medians 9.955 vs 9.978 ms: no demonstrated useful speed advantage. New [recheck](../../verification/v16/ncl/recheck_2026-12-18/fe_rerun.txt) shows small timing variation, not a claim of a stable advantage.

**Disposition:** portable cost rule and sound bounded operations survive; generic implementation wins when cheaper. Mechanisms are prior art (compiler IRs, CSE, hash-consing, MDL, compression-aware queries, incremental view maintenance, caching), not inventions of Garden.

## 3. GSL-UT — GSL Core Translator / universal-translator research

The user's explicit requirements: save information and reproduce the original text exactly. ENCODE transforms source bytes into function/template records; DECODE reconstructs original bytes; INTERPRET produces optional typed source-claim candidates. A semantic graph cannot reconstruct exact wording by itself, so surface templates and residual bytes are necessary.

The [prototype](../../verification/v16/ncl/originals/gsl_core_translator.py) documents the GSL-UT name and wire GUT1. Its 10 object labels: TIME, SPACE, THING, EVENT, ACTION, AGENCY, RULE, VALUE, CONTEXT, CLAIM. Its 24 relation labels: identifies, causes, governs, values, frames, acts, obeys, assesses, contextualizes, controls, partOf, dependsOn, owns, delegates, references, derivedFrom, equivalentTo, contradicts, supports, blocks, hasHypothesis, supersedes, conflictsWith, originatesFrom. This is a copied prototype registry, not a new canonical definition or full compiler.

GUT1: four-byte magic + mode. RAW stores original bytes; TEMPLATE uses ordered one-byte template IDs (high bit preserves one tail space), canonical unsigned varints for accepted numeric slots, length-prefixed byte strings and literal records for unfamiliar text. Decoder checks bounds, mode, IDs, canonical forms and exact template arguments, with 1,000,000-byte limit. Encoder chooses smaller whole packet. Five templates: ownership/place, opening hour, worker count, daily production, unit selling price. Business-domain predicates locatedIn/openingTime/employeeCount/productionRate/salePrice are not new Core Relations.

**Exact example** (139 UTF-8 bytes): “Mira owns a bakery in Pune. The bakery opens at 7 am. It employs 12 workers. It produces 240 loaves per day. Each loaf sells for 40 rupees.” Functional records:
- 1(Mira,bakery,Pune)
- 2(bakery,7)
- 3(12)
- 4(240,loaves)
- 5(loaf,40)
Original punctuation/spacing restored. Claims remain unverified source assertions; the pronoun It and timezone remain unresolved. Template packet 51 bytes vs raw 139 and zlib 118; 63.31% smaller vs raw excluding 905-byte registry (327 bytes compressed). Packet plus compressed registry 378 bytes, worse than the conventional single-message baseline. 2,011 tested round trips, four malformed cases in code. [Exact output and claims](../../verification/v16/ncl/originals/gsl_core_translator_demo.json).

**Disposition:** separate reversible surface encoding from semantic interpretation. General text understanding remained unsolved. This example validates a tiny known grammar, not a universal translator or AI compute reduction.

## 4. GUDR — universal data representation research

Generalize the reversible approach beyond text and numbers to any finite byte stream. Examples included ordinary text, repeated Unicode/emoji, numeric sequences, binary integer arrays, tables/logs, raw image pixels, PCM audio, repeated code, random and already-compressed bytes.

[GDR1 original package](../../verification/v16/ncl/originals/gudr_prototype.zip) and [readable source](../../verification/v16/ncl/originals/gudr.py). It is a bounded research codec, standard library, not a neural language. Modes (IDs 0–8): RAW, ZLIB, BZIP2, LZMA, REPEAT, TEXT_RANGE, U32_RANGE, TABLE, GSL_TEMPLATE. Choose minimum candidate payload length; include common header length in packet; bounded repetition/range/row-template discovery, not arbitrary program synthesis. Packet: magic, mode, unsigned length, CRC32, payload. CRC detects incidental corruption, not authentication. 8 MiB input limit, 500,000 row/slot bound, signed 64-bit integers; range overflow checks, bounded varint, limits on compressed decoding and table materialization. Table layout preserves byte delimiters and signed canonical integer columns (literal or arithmetic progression); noncanonical lexemes fall back. GSL_TEMPLATE depends on external fixed GUT1 registry; not fully self-contained in this mode.

DIRECT_SUM for validated immutable range/table packets: n(2a+(n-1)d)/2 or sum stored literal column. Untrusted data needs full decoding/checking; trusted flag is not evidence or authorization. No general-purpose arbitrary function execution.

Historical [raw results](../../verification/v16/ncl/originals/gudr_results.json):

| Case | Raw bytes | GDR1 packet | Best standalone comparator | Mode |
|---|---:|---:|---:|---|
| Bakery paragraph | 139 | 62 | 118 | GSL_TEMPLATE |
| Irregular text | 94 | 99 | 89 | ZLIB |
| Repeated Unicode | 31000 | 46 | 136 | REPEAT |
| Integer text 1..100000 | 688893 | 18 | 23880 | TEXT_RANGE |
| Binary u32 0..99999 | 400000 | 17 | 27508 | U32_RANGE |
| Synthetic numeric logs | 301951 | 45 | 20556 | TABLE |
| Constant image pixels | 300000 | 19 | 45 | REPEAT |
| Silent audio samples | 200000 | 17 | 47 | REPEAT |
| Repeated program text | 27000 | 42 | 118 | REPEAT |
| Random bytes | 65536 | 65548 | 65536 | RAW |
| Compressed random bytes | 65562 | 65574 | 65562 | RAW |

All 11 demonstrations exact; 1,000 random/repetitive and 200 structured round trips; six malformed packets rejected. Direct sums 5,000,050,000; 4,999,950,000; 100,190,000. Median validated-packet sum 0.004046 ms vs LZMA decode/parse 12.302601 ms vs conventional range formula 0.000091 ms. Explicitly not representative of actual images/audio/programs; perfectly repeated/generated inputs are favorable toy examples. Comparators lack identical function descriptors and dictionary overhead; registry/code overhead excluded; encoding multi-codec search is costly. Generic formula is faster than the wrapper, and random data expands. Never infer a general storage or GPU saving.

**Disposition:** preserve useful exact constructors and adaptive fallback as generic codec/execution techniques, reject universal storage-superiority claim, and do not make GUDR a parallel engine.

## 5. NCL v0.1–v2.1 — Native Computational Language

### v0.1 / v0.2 / v1.0: functional native units

Original goal moved from storage to reducing neural positions and matrix operations. v0.1 is the exploratory design; the surviving executable identifies itself as v0.2. [Source](../../verification/v16/ncl/originals/gsl_ncl.py). Eight early grammar constructors: LITERAL, NUM, REF, OBJECT, RELATION, FRAME, CALL, RESIDUAL. These are grammar terms, not fundamental semantic primitives. R=(G,T,P,D): semantic view, ordered surface templates, typed payloads, residual bytes; shared underlying storage, not four independent copies. Local encoder/grouping -> global neural model and optional deterministic CALL -> local decoder. NUM stores sign, integer coefficient, scale, whole-part width and lexical metadata; exact value separate from original printing. Example 72.50 versus 70; signed zero/leading zeros preserved where recognized; units, measurement precision and source assertions require scope. NCL2 wire has magic, full registry SHA-256, mode, ordered frame/literal records using varints and strings. Registry version mismatch rejects. 1,000,000 byte bound, field and digit bounds. No arbitrary executable registry or neural architecture implemented.

Original complex paragraph (see [exact full text, packet and receipts](../../verification/v16/ncl/originals/gsl_ncl_results.json)): two reported measurements by sensor/operator; conditional permission to reduce output if threshold exceeded and battery available, alternative obligation; uncertain 15% estimated saving; manager approved proposal, not execution. Four frames REPORT_PAIR, CONDITIONAL_PERMISSION, UNCERTAIN_ESTIMATE, APPROVAL_EXCLUSION. Distinguish report/fact, conflicting quantities with unknown matching scope, permission/obligation, estimate/guarantee, approval/authority. Never invent an action grant. Packet 193 vs raw 357 and zlib 236; full packet plus shared compressed registry 992. 3,006 tested byte round trips, 1,000 numeric lexeme tests, seven malformed inputs rejected. No inference/training experiment.

v1.0 P1–P10 obligations: completeness via literal fallback, byte reconstruction, exact numeric preservation, semantic preservation, deterministic execution equivalence, net computational benefit, reasoning noninferiority, authority and epistemic non-amplification, transformation safety. The supplied reviews identified view desynchronization, scope/binding, sequence types, modality, termination/decompression bombs, registry lifecycle and information flow. Correctness of recovery does not establish correctness of meaning. Neural model argument access, width and encoder cost can erase sequence savings. No universal semantic oracle; no free provenance or independent evidence. P6/P7 are empirical, not proofs. The 69.2% conditional cost illustration assumed r=.3, attention share .2, added cost .05; not evidence. Review-required controls: strong dictionary and packed baseline, matched-quality neural+tools, adaptive byte patch, same-information oracle, held-out multilingual/template-poor input, saturation checks, adversarial security and ablation.

### v1.1: strong dictionary negative, layer separation

[Source](../../verification/v16/ncl/originals/ncl_review_benchmark.py), [result](../../verification/v16/ncl/originals/ncl_review_benchmark.json). 300 training records; both shared registry and dictionary 2,045 bytes. 1,000 held-out structured records: 44,837 vs 196,209 total bytes (NCL 4.38x larger); median 10.605 vs 55.05 ms. Unseen-surface 147,228 vs 251,482 bytes. Exact recovery for all. Archive separately using best conventional codec; optional semantic/computational representation does not bear every surface token. Add BIND, COLLECTION, QUALIFY, PATCH to earlier grammar; PATCH later moved to neural GROUP, not a semantic object. 22 obligations covered decoding/versions/IFC/routing/amortization/generalization/independent checking. Six arms A–F: BPE, adaptive patches, BPE+tools, untyped groups, typed functional units, those units+deterministic execution; matched-length random grouping and component-removal controls. No broad storage contest or mandatory semantic parser.

### v1.2: deterministic negative, internal reasoning pivot

[Source](../../verification/v16/ncl/originals/ncl_v12_probe.py), [results](../../verification/v16/ncl/originals/ncl_v12_probe_results.json). 20,000 reports with named plants, unknown demand, exact decimals, daily threshold/baseline, reduction and tri-state exemption. Oracle: required/not required/unknown and exact operation where defined. Shared deterministic parser+functions 33.970 ms; typed compiled 72.554; typed interpreted 112.611. All 20,000 correct, six malformed cases rejected, zero neural calls. General-purpose wrapper costs more than hand-written code; no neural comparison. Four layers (archive, semantic, computational, neural). Eight proof groups separate empirical criteria. Cost formula includes width s and sequence ratio r; prefill versus KV-cache decode measured separately. Eight-arm plan with strong generic hybrid D, oracle roles F, actual encoder G, matched-length control H. Same facts, no privileged answer. If oracle fails, stop typing path for workload; if actual encoder erases win, focus on overhead. Functional internal reasoning (generate decisions and operations, not verbose text) becomes primary hypothesis, compare PAL/PoT/compact generic DSL and latent reasoning. Avoid forced conversion of arbitrary prose.

### v1.3: tiny-model oracle/role experiment

[Source](../../verification/v16/ncl/originals/ncl_v13_oracle.py), [results](../../verification/v16/ncl/originals/ncl_v13_oracle_results.json). Ten tiny Transformer runs, 23,742 parameters, width 48, four heads, training 5,000 and test 1,600 disjoint tuples, seeds 10/20, same test set. Inputs four digit values and exemption/double bits; choose add/subtract then double/increment. Role embeddings duplicate explicit tags; generic unordered 62.375%, roles 98.3125%, fixed order with tags 92.8125%, packed conventional 100%, expanded synthetic trace 62.21875%. Original uncached MAC estimates 66.4% and 79.56% reductions use low-accuracy expanded control; generic packed wins. These are not natural language, full GSL or matched-quality production neural tests; deterministic code solves entire task. No Garden-specific advantage.

### v2.0: consolidate realistic mechanisms

25 directions cover native numbers/positional records/adaptive grouping/functions/references/state/deltas/dependencies/dedup/cache/functional reasoning/kernels/pruning/planning/sufficient evidence/escalation/early termination/verification/proof reuse/repair/handoffs/forced-token skipping/training curation/compactness/verifier generation. Owner crosswalk, not 25 new systems. Original proposal of illustrative 50% total savings used hypothetical sequential reductions and overhead; not measured and may double count. Withdraw it as a result or forecast. Reviews requested strong generic hybrid, non-ceiling cases, exact prior-art boundary, evidence ledger, mapping to existing Garden mechanisms and staged falsification.

### v2.1: cached correction and final research candidate

[Source](../../verification/v16/ncl/originals/ncl_v21_cached_probe.py), [results](../../verification/v16/ncl/originals/ncl_v21_cached_probe_results.json). Eight runs: expanded 62.21875%, 528000 cached estimated MAC/item; role-tagged 98.3125%, 374112; generic packed 100%, 245952; decision-only 93.9375%, 183168. Cached and uncached predictions identical. 53.42% estimated MAC reduction of packed vs low-accuracy expanded synthetic baseline. Decision-only fails >=99% screen; conventional packing beats role typing on cost and correct answers. No matched-quality broad efficiency claim. No certified new ontology. Preserve the negative results.

**Controlling research program:** P0 internal functional reasoning vs PAL/generic DSL; P1 deterministic verification and targeted repair vs generic validator/policy/critic; P2 differential state vs optimized memory and partial-KV; P3 typed forced-output skipping vs optimized grammar decoding. Remaining directions parked/reused. All eight proof groups, 25 owner mappings and admission tests are in [Rev 2.1](GARDEN_NCL_001_CANDIDATE.md). Pre-register costs, task and confidence intervals; proposed >=10% total FLOP benefit and <=1pp noncritical loss, no observed critical regression, independent held-out scale tests. Retire losing paths, retain archive and verified governance contracts.

## 6. Preservation and source limitations

- All 15 distinct current source/results attachments identified for this research thread are present byte-for-byte under [originals](../../verification/v16/ncl/originals/), including the recovered cached probe. A second Library copy of GUDR results is byte-identical and represented once. The original ZIP is preserved and its unique Python source is extracted unchanged for review; the other two ZIP members match the separately stored originals.
- [Manifest](../../verification/v16/ncl/ARTIFACT_MANIFEST.json) captures hashes, file sizes, duplicate aliases, and recheck outputs. Historical source hashes previously recorded in Git match.
- A 2026-12-18 bounded local recheck ran six original standard-library scripts on scratch copies. Translator and NCL JSON output byte-identical; GUDR, dictionary and deterministic probe exact for non-timing fields; FE checks passed. Neural scripts parsed but not executed (PyTorch not installed). No independent replication or production certification claimed.
- Original prose for every early revision and original superseded Library revision bytes are not available in the recovered corpus; an attempt to resolve older pinned attachment IDs was rejected by Library due to identifier mismatch. Do not equate this reconstructed history with a verbatim transcript. User-supplied reviews and all recoverable distinct files have been reconciled in scope; there may be unrecovered historical prose. No known available unique artifact in the checked December 16 Garden Library listing or supplied attachment inventory was intentionally omitted.
- Exact registry/ontology reconciliation, encoder/router/model studies, proof and safety enforcement, production tests and canonical admission remain pending. Existing Garden v15.5 / GSL v45.1 unchanged.

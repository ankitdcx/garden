# GSL-CC-001 — Compilation and Cognition

**Status:** NONCANONICAL v16 research experiment specification; not executed or validated.  
**Owner:** G16-GSL-NCL-001; reuse existing GSL, Reason, Proof, Compare, GCSC, REP, BRIDGE and provenance/authority contracts.

## 1. Question and hypothesis

Does deterministic GSL-aligned compilation before tokenization improve cognition, training, retrieval, reasoning or total system cost compared with raw-data processing and strong generic structured-data alternatives?

Test a mandatory, deterministic, versioned compilation envelope for every input. It must exist even when semantic interpretation is unknown, ambiguous, conflicting, incomplete, unsupported or opaque. In those cases it records status and source binding while preserving exact source/residual; it must not manufacture a semantic interpretation.

Deterministic compilation means reproducible representation and status handling, not deterministic truth or guaranteed correct interpretation. This experiment does not assume all knowledge maps losslessly to GSL or that GSL is superior to generic schemas.

## 2. Minimum envelope

As applicable, each input record contains:

- immutable source identity, exact source bytes or retrievable reference, digest, source spans and ordering;
- compiler version, GSL/schema version, configuration and deterministic canonical serialization;
- supported typed objects, relations and assertions with context, scope, time, units, attribution and dependencies;
- explicit status: SUPPORTED, HYPOTHESIS, UNKNOWN, CONFLICT, AMBIGUOUS, INCOMPLETE, UNSUPPORTED, OPAQUE, NOT_APPLICABLE or INVALIDATED;
- competing readings and source attribution; never average away contradictions or convert unknown to false;
- exact literal/opaque residual and source reconstruction path;
- evidence/provenance, validation state, invalidators and fallback.

Absence, null, zero, false, unknown and not-applicable remain distinct. Probabilities, when justified, are scoped estimates and do not replace status, evidence or assumptions. The source archive remains authoritative; compiled forms are versioned derived artifacts. Same source + same compiler/schema/configuration must yield the same canonical output.

## 3. Experimental arms

Use the same source corpus and task information, and match model family/capacity, training/tuning budgets, retrieval access, context limits, compute accounting and evaluation splits as closely as practical.

| Arm | Input path | Purpose |
|---|---|---|
| A — Raw | Original source → conventional tokenizer → model | Raw-data baseline |
| B — Envelope | Original source + deterministic GSL envelope → tokenizer → comparable model | Test explicit GSL metadata/status/provenance while retaining source |
| C — Compiled | GSL-compiled representation → tokenizer → comparable model; exact source archive remains available | Test compiled representation |
| D — Generic structured | Strong generic schema/knowledge-graph/typed-record representation with equivalent information, provenance and source access | Separate GSL-specific value from generic structuring |

No arm receives extra facts, labels or oracle answers. Document unavoidable differences and account for their cost. Use a strong generic baseline, not a straw man.

## 4. Evaluation

Use held-out, independently annotated tasks covering factual retrieval and attribution; multi-hop relations and compositional reasoning; numbers, units, dates and scope; ambiguous, incomplete, noisy and conflicting sources; unknown/unsupported/opaque content; multilingual paraphrase; long-context and dependency-sensitive updates; exact reconstruction and deterministic replay.

Include adversarial examples where a confident unsupported interpretation is wrong. Split by source to prevent near-duplicate leakage. Include domain and language strata, not only synthetic templates.

## 5. Metrics

Report separately: task/reasoning accuracy and critical errors; semantic mapping precision/recall; handling of UNKNOWN/CONFLICT/AMBIGUOUS/INCOMPLETE/HYPOTHESIS/OPAQUE; hallucination and false certainty; contradiction preservation, attribution and provenance; numerical/unit/scope correctness and calibration where appropriate; reconstruction, compiler determinism, replay and invalidation; tokens, context, storage, compiler/retrieval cost, training/inference compute, latency, memory, energy and total lifecycle cost.

Do not equate lower token count with better cognition or combine unlike costs without a justified conversion. Include all inputs, including hard-to-parse cases, in denominators.

## 6. Ablations and controls

Ablate typed schemas/relations, epistemic statuses, provenance/source spans, residual source access, canonical serialization and tokenizer/lowering choices. Separate gains from explicit metadata, generic structure, source retention, retrieval and model capacity. Use multiple seeds, confidence intervals and independent review; retain an untouched confirmation set.

Before execution, preregister corpus, task suite, splits, baselines, model versions, training/tuning/retrieval budgets, compute accounting, primary outcomes, critical-error classes, noninferiority margins, meaningful-improvement thresholds, sample size/power and statistical procedure. Publish negative/null results and protocol deviations. Numeric success thresholds must be justified and frozen before observing results.

## 7. Decision rule and non-claims

A GSL-specific advantage is supported only if a GSL arm beats the strongest equal-information generic structured baseline by the preregistered meaningful margin while meeting noninferiority and critical-error gates, with independent held-out confirmation and full added costs included.

- If B improves but C does not, investigate whether raw-source retention is essential.
- If C beats A but not D, the result supports generic structuring, not GSL-specific value.
- If replay improves but cognition/quality does not, report only that narrow systems benefit.
- If compiler overhead erases downstream savings, prefer the simpler/conventional route.
- If uncertainty/conflict handling regresses, block the affected use regardless of aggregate accuracy.
- If no meaningful advantage appears, retain useful provenance/epistemic contracts but make no GSL-specific training/inference superiority claim.

This is an extension test of NCL, not a new ontology, engine, authority, tokenizer or scheduler. Success applies only to tested model families, corpora, tasks, versions and resource conditions. The candidate remains noncanonical and unvalidated.

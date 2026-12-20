# Garden GSL mapping · What checking the source buys

**G16-GSL-MAP-001 · Revision 4 pilot and corrections · 20 December 2026**

**Keep the checks for consequential uses. Keep ordinary records for simple mappings.** The pilot found no extra errors detected by GSL. It did find a cheaper way to verify repeated reads of a frozen Garden document.

## 1. Did GSL catch more errors?

I used the 50 legacy module mappings in Garden’s v13.5 coverage CSV. Each row says which target the file reports for a legacy ID. The reader must preserve that ID, target, source row, version and report status. A report alone cannot establish the target as a fact.

| Implementation | Downstream faults caught with source check | Upstream faults missed | False alarms | Build and read 50 rows |
|---|---:|---:|---:|---:|
| Plain records | 200/200 | 50/50 | 0/50 | 0.010 ms |
| GSL Rev 4 fragment | 200/200 | 50/50 | 0/50 | 0.395 ms |
| RDF + PROV | 200/200 | 50/50 | 0/50 | 4.37 ms |
| RDF + PROV + OWL RL | 200/200 | 50/50 | 0/50 | 113.46 ms |

Each row received four separate changes across replays. I swapped the target, swapped the source row, changed the version or promoted a report to a direct assertion. Without source comparison, every implementation passed through all 200 errors. When I also changed the upstream target used by the checker, all four missed it.

**Interpretation.** All implementations preserved their input. All used the same field comparison after decoding. That explains the tie. This tests where verification gets its information. It cannot rank broader reasoning ability. The original CSV served as the fixture reference, with version and report status supplied by the test contract.

Times are local medians of 11 shuffled runs on clean, pre-parsed records. They exclude source verification and file I/O. Plain records were already close to the output shape. GSL normalized a typed predicate. RDF materialized five properties per claim. OWL RL additionally ran full closure for one equivalent property. Both graph variants used an explicit modal export rule. These are implementation costs for one task. The corpus was available during development. Independent holdouts, authoring effort, natural-language interpretation and production throughput remain untested.

## 2. Can Garden check the same document more cheaply?

The v15.5 Annexure has 2,240 definition lines beginning with `@D|`. Its index maps the ordinal of each line to its starting and ending byte positions. I substituted the next line’s positions for 1, 23, 112 and finally all 2,240 entries.

| Read method | Median per document | Flags when all offsets changed |
|---|---:|---:|
| Read the working index | 0.147 ms | No check |
| Read and rescan the original lines | 2.814 ms | 2,240 |
| Read and compare every offset against a frozen copy | 0.191 ms | 2,240 |
| Read, compare every offset and check the source digest | **0.635 ms** | **2,240** |
| Read and sample 300 offsets | 0.302 ms | At most 300 |

The frozen copy was built separately from raw bytes by a second parser. Building it took 3.351 ms. With a trusted frozen copy, checking the full index and file digest cost **77% less per repeat read** than rescanning. Including setup, it became cheaper on the second read. The packed copy needs 17,952 bytes. The timed Python objects occupied roughly 269 KB. Timings are medians of 51 shuffled in-memory runs and exclude protecting the copy.

All four fault sizes were detected exactly by the two full offset checks. Reading through the same damaged index twice detected none. Sampling 300 positions without replacement has a 13.4% chance of catching one wrong position and a 96.4% chance of catching at least one of 23. Sampling was slower here than comparing the whole offset table.

**Trust boundary.** A changed byte after freezing triggered the digest even when both readers agreed. A source already wrong at freeze time can pass every comparison. In the separate energy and clock replay, reading raw text caught 72/72 metadata faults and missed 24/24 shared source faults. Use a separately sourced observation when the original is in doubt. The frozen check assumes immutable bytes and a protected reference. It cannot replace parsing when the format, meaning or decoder changes.

## 3. Does shared storage pay?

All sizes include dictionaries and use zlib level 9. The formats reconstruct the same seven fields in order.

| Data | Inline | Shared frames | Column dictionaries with byte codes |
|---|---:|---:|---:|
| 1,000 periodic synthetic assertions | 7,497 B | 7,115 B | **688 B** |
| 50 Garden mappings | 827 B | **802 B** | 880 B |

The periodic input favors columns. The second result reverses the ranking. Choose by workload. The 25-byte saving on Garden’s file gives little reason to mandate a storage layout.

## 4. Decision

Keep the existing 6/10/24 foundation. Apply the enclosed Rev 4 corrections to the candidate. The 14 new local tests cover grounded recursion, interval and four-event coherence, bounded branching, escalation and a single transactional executor. They provide no distributed authorization guarantee.

**Promotion remains open.** Require independently authored cases where the correct answer changes with scope, time, consent or source dependency. Compare wrong definite answers, unnecessary holds, authoring effort and total cost at the same coverage. For now the strongest result is a reusable integrity check available to every implementation. No GSL-specific efficiency or reliability advantage has been established.

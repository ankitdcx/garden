# G16-NCL-001 — historical experiment ledger

Status: synthetic research evidence, not independent replication or Garden runtime certification. See [controlling candidate](../../../design_deltas/v16/GARDEN_NCL_001_CANDIDATE.md). Values transcribed from inspected conversation benchmark receipts; original current sources/results are archived byte-for-byte in [originals](originals/). Hashes below identify originals. The 2026-12-18 archival recheck is separately documented; no neural training rerun is claimed. [Detailed lineage](../../../design_deltas/v16/GARDEN_NCL_001_HISTORY.md).

## Storage / deterministic / incremental probes

Dictionary training: 300 synthetic records, shared uncompressed dictionary and registry both 2045 bytes. 1000 held-out structured records: raw 359164 bytes; zlib 240285; zlib+dictionary 44837 (377 shared compressed dictionary); NCL 196209 (799 shared compressed registry). Median encode/decode 10.605 vs 55.05 ms, respectively. 1000 unseen-surface records: raw 213683; dictionary 147228; NCL 251482. All round trips passed. Single example: raw 357, zlib 236, NCL packet 193, full NCL with registry 992, dictionary with dictionary cost 421. Not a trained general-language codec.

Controlled rule parser: 20000 records, 2839126 input bytes, seed 161226, 9 timing runs. All arms 20000 correct, six malformed cases rejected, zero neural calls. Median ms hybrid 33.970, typed compiled 72.554, typed interpreted 112.611. Excludes archive IO, external verification, neural processing/training. Status counts REQUIRED 2129, NOT_REQUIRED 13142, UNKNOWN 4729.

Earlier functional DAG synthetic microbenchmark: 512 queries, 5000 updates, 2560512 output comparisons, zero reported discrepancies; 11-run medians 9.955 ms optimized conventional, 9.978 ms prototype; 37 sampled independent oracle states. No demonstrated gain; earlier reported result, not rerun here.

## Neural toy experiment and cached rerun

One-layer causal Transformer, width 48, 4 heads, vocab 30, FFN width 96, 23742 parameters; training 5000 tuples, holdout 1600 disjoint tuples drawn by weighted mod-5 partition from same synthetic task, seeds 10 and 20, identical test set across seeds. Four 0–9 values A,B,C,D and two bits exemption/double; ADD(C,D) if A>B and not exempt else SUB; then DOUBLE or INC. Same task facts; conventional fixed order removes repeated role labels, role-tagged input duplicates explicit labels with role embeddings. Expanded trace synthetic symbols, not natural CoT. Approximate matched training-forward MAC budgets ~4.47–4.49 billion, not exact total training FLOPs. No full GSL, BLT, PAL, learned encoder or real text. Entire task has a deterministic zero-neural solution.

Cached rerun receipt (CPU evaluation of 1600 items in batches of 128, three alternating runs per mode; median times below; MACs logical estimates, not measured hardware FLOPs):

| Arm | Seed | Correct /1600 | Exact trace /1600 | Prefix | Generated | Cached MAC/item | Uncached MAC/item | Cached median ms | KV payload bytes/item |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| expanded | 10 | 1005 | 955 | 14 | 12 | 528000 | 4887168 | 107.512 | 9600 |
| roles | 10 | 1570 | 1567 | 14 | 5 | 374112 | 1655520 | 64.319 | 6912 |
| packed | 10 | 1600 | 1600 | 8 | 5 | 245952 | 1020480 | 54.033 | 4608 |
| decisions only | 10 | 1598 | 1598 | 8 | 2 | 183168 | 345600 | 30.572 | 3456 |
| expanded | 20 | 986 | 932 | 14 | 12 | 528000 | 4887168 | 112.062 | 9600 |
| roles | 20 | 1576 | 1572 | 14 | 5 | 374112 | 1655520 | 67.114 | 6912 |
| packed | 20 | 1600 | 1600 | 8 | 5 | 245952 | 1020480 | 60.493 | 4608 |
| decisions only | 20 | 1408 | 1391 | 8 | 2 | 183168 | 345600 | 24.350 | 3456 |

All cached/uncached predictions identical. Decision-only removes predetermined argument IDs and EOS; no extra task info; failed >=99% accuracy screen. Conventional packed beats semantic roles on both accuracy and cached MACs. Relative to expanded low-accuracy trace, packed MAC reduction 53.42%, not 79.56% from earlier uncached proxy. No matched-quality general-language/production saving. MAC formula full(n)=n*(8W^2+W*V)+W*n*(n+1); cached total full(p)+sum_{i=1..g-1}(8W^2+W*V+2W*(p+i)). Includes projection/attention MAC proxies; excludes elementwise, memory traffic, offline encoding and executor costs. CPU timings include tensor construction, decoding and answer scoring. Ceiling effect on packed arm; only two seeds.

## Original artifact identities

SHA-256 (exact original saved conversation artifacts, now present in originals/):

| File | SHA-256 |
|---|---|
| gsl_fe_microbenchmark.py | 1761a41b111323d2d2cf68078a0e9d3aaef6ea6c3cd001583a9c591be226c91e |
| gsl_ncl.py | edf587ca0d3edfaeff0e13942627d01052accaba2aed452ffb8014609d0f3b96 |
| gsl_ncl_results.json | 0b065b499687e72fcd64e19a57854983434245075de39e8750515952bdd60498 |
| ncl_review_benchmark.py | 981bc6e1ddfb7268fb0c02c09544eeb1bd80e47d17b9c0b623811570bdb87e4e |
| ncl_review_benchmark.json | e61efb44bb116950170e3d9b8fc4f79db075c96682a910cc073e4308af72b570 |
| ncl_v12_probe.py | 23d4b6d8c290da0999ce371b0af107930d7698e14f0684f3e85c7d698e3c7cbd |
| ncl_v12_probe_results.json | ab0a4f006423a5a71a33c58a3a695378bc56c04c416a96d3fb6eb92c0ed3cafc |
| ncl_v13_oracle.py | 1cb4b4e21b69cd4597e6d0a0e20d0c7bbeac5eeb587ee42044e3a2ca2ed777eb |
| ncl_v13_oracle_results.json | ad111b02a87ee1b492f62adaa6fbaaac8d8c5eee9da4d63e97285c811bea5398 |
| ncl_v21_cached_probe.py | 2888a58fb80271a2f01637377cffb7d1dc57f386eae9553ce84df54063d5d7da |
| ncl_v21_cached_probe_results.json | ea2b61c301547c12174a5b663ad8a7625fcb764db69ba6ea61ce25c807f8c0d8 |

The complete set of 15 distinct current source/results attachments found for the December 16 research is now archived. See [checksum manifest](ARTIFACT_MANIFEST.json), including GSL-UT/GUDR artifacts, ZIP members and duplicate alias, and [bounded local recheck](recheck_2026-12-18/README.md). Unavailable historical prose and older revised bytes are specifically disclosed in the lineage; independent replication, neural reruns and runtime certification remain pending. Do not interpret receipt transcription or local recheck as certified execution.

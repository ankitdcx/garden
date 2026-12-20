# G16-GSL-MAP-001 · Rev 4 replay kit

See the [pilot results](GSL_MAP_Rev4_Pilot.md) and the [corrected Rev 4 candidate](../../../design_deltas/v16/GARDEN_GSL_MAP_001_CANDIDATE.md). The local examples confer no execution authority. They preserve the original measurements under [results](results/).

Run inside this folder on Python 3.12 with the packages in requirements.txt installed. Leave assertions enabled. The results folder preserves the original run.

```sh
python -B -m unittest -v
python -B compare.py > comparison_replay.json
python -B cost.py > cost_replay.json
```

- compare.py uses the historical GARDEN_v13_5_LEGACY_50_MODULE_COVERAGE_2026-08-22(1).csv, projected to the two tested fields in [data/coverage.csv](data/coverage.csv) in the original row order. The historical IDs describe a fixture only. No natural-language parsing. The second projection selects positional columns instead of column names and shares the CSV parser. The upstream variant substitutes the target in both projections. The untouched original is only the scoring key for that variant. The four downstream mutations each affect one field. A mismatch flags the entire row. The output records silent mismatches and unintended direct assertions.
- The Rev 4 fragment uses the original normalize and export_content helpers with the module ID bound in the interpretation scope. The RDF variants represent one report resource per case, with PROV wasDerivedFrom and local terms for module, target, version and mode. OWL RL derives mapsTo from csvTarget. The explicit REPORT and ASSERT rule is the entire tested modal fragment.
- cost.py uses the [repository Annexure](../../../canonical/current/Garden_Annexure_v15.5_FULL_2026-09-12.txt) directly. The version is checked against raw_check.ANNEXURE. Seed 164 controls offset selection and 1,000 sample draws per fault size. The exact hit probability for K damaged positions out of N at sample size m is 1 − choose(N−K,m)/choose(N,m). Times use warm immutable bytes. Fault counts use entrywise diagnostics. Timing uses whole-table equality on clean reads. The source digest covers every byte. The working index uses a line splitter. The protected reference uses regex positions. The fixture simulates protection by keeping a separate immutable tuple in process. Replacing both together defeats the check.
- Storage includes all per-column dictionaries, assumes a known field order and at most 256 distinct values per column, and preserves record order. The real projection is module ID, mapsTo, target, source row, REPORT, source filename and v13.5. Sizes are payload bytes. No database indexes or access control are charged.
- repair.py checks a finite propositional fragment and LP results with rational primal and dual witnesses. Solver limits and failed rational reconstruction yield INCOMPLETE. fence.py tests a single SQLite resource and uses simulated time and connectivity. It imports the Rev 4 transaction helper. The old helpers bundled for reproducibility retain their original narrow semantics. Use repair.grounded for the new recursion examples and fence.py for the new effect examples.
- Original outputs are in results. All tests and probes were written in this project. Measured timings will vary. No external executor, independent author, full Garden runtime, neural model or production service was tested.

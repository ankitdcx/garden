# Bounded archival recheck — 2026-12-18

Not independent reproduction, production validation, or a new neural efficiency claim. Python 3.12.16 in this workspace, standard library only. All original artifacts retained unchanged. Scripts executed on temporary copies; outputs recorded here. Historical scripts include hard-coded /mnt/data output paths and/or overwrite results beside the script; use a disposable copy/controlled workspace with that destination before running. Never execute untrusted codec packets or use the trusted flag without independent validation. The prototypes are not hardened production components.

| Original script | Recheck result |
|---|---|
| gsl_core_translator.py demo | 2,011 exact round trips; demo JSON byte-identical |
| gsl_ncl.py demo | 3,006 exact round trips, 1,000 numeric lexical tests, seven malformed inputs rejected; demo JSON byte-identical |
| gudr.py demo (from original ZIP) | 11 cases exact, 1,000 random/repetitive + 200 structured round trips, six malformed rejected, direct sums verified; all non-timing JSON fields identical |
| gsl_fe_microbenchmark.py | 2,560,512 output comparisons; 37 sampled oracle checks; median 9.723 ms conventional vs 9.459 ms candidate in this run. Small fluctuation, not evidence of a robust improvement; historical medians 9.955/9.978 ms. |
| ncl_v12_probe.py | all 20,000 results per arm exact; six malformed inputs per arm rejected; all non-timing JSON fields identical |
| ncl_review_benchmark.py | all 2,000 held-out document round trips per arm and original example exact; all non-timing JSON fields including payload/registry/storage totals identical |

All archived Python files parse via AST; JSON receipts parse and original ZIP passes CRC check; the extracted two duplicate ZIP members match separate originals. PyTorch not installed; ncl_v13_oracle.py and ncl_v21_cached_probe.py were not executed. Neural result files are original historical observations only.

Reproduction from a disposable directory containing all files in originals/ (not the repository originals themselves):

```sh
python gsl_core_translator.py demo > translator_rerun.json
python gsl_ncl.py demo > ncl_rerun.json
python gudr.py demo > gudr_rerun.json
python gsl_fe_microbenchmark.py > fe_rerun.txt
python ncl_v12_probe.py > v12_rerun.json
# With /mnt/data writable in the disposable environment:
python ncl_review_benchmark.py > dictionary_rerun.json
```

Neural probes additionally require PyTorch with scaled_dot_product_attention; run ncl_v13_oracle.py and ncl_v21_cached_probe.py on disposable copies with writable /mnt/data. Historical runtimes and platform-specific performance should not be expected to reproduce precisely. No new dependency version or reproducibility environment is implied.

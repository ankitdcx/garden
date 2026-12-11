# RCIO historical synthetic fixtures — noncanonical evidence

Controlling design: [G16-RCIO-001 Rev 5](../../../design_deltas/v16/GARDEN_RCIO_001_CANDIDATE.md). Original scripts and recorded text summaries, not production implementations or completed acceptance tests. Python 3 and NumPy required for Rev 3/4. Run in isolated scratch environment; Rev 3 writes JSON to its original absolute path /mnt/data/rcio_rev3_results.json (ensure directory exists); Rev 4 writes JSON alongside script. Rev 2 wall-clock timings vary; compare non-timing results. No new replay by this integration commit.

| Fixture | Scope |
|---|---|
| [rcio_fixture.py](rcio_fixture.py) | Rev 2, 302 problems / 1,510 evaluations; equal depth-2 utility, known pruning gain, parity failure |
| [rcio_rev3_fixture.py](rcio_rev3_fixture.py) / [output](rcio_rev3_output.txt) | 100 base problems, 5 conditions, 7 policies; supplied hints, misspecification, same-hint equality |
| [rcio_rev4_smoke.py](rcio_rev4_smoke.py) / [output](rcio_rev4_smoke_output.txt) | 100 fresh problems, 5 conditions, 5 policies; eight scoped assertions, negative hybrid comparison |

Raw JSON outputs are regenerable and not duplicated. Original SHA-256 Rev 3 JSON: `0d3210f16c49c470b1aed31be310f02d56b427401bc6ca491e8e0ee51eaf52a5`; Rev 4 JSON: `d14561b7b2bae3e0b6cfe388a29f367140f09b9bc5a2ac8c82f4ac5d0296eaab`. Reproduction depends on compatible Python/NumPy. Candidate lists source hashes. No inference, energy, monetary or Garden-specific performance claim validated.

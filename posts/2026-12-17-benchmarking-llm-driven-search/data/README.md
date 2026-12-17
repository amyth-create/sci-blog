# Data files

| File | Rows | Columns | Description |
|---|---|---|---|
| `campaign_summary.csv` | 450 | `sample`, `search`, `campaign`, `first_injection_found`, `crf_first_injection`, `best_crf_at_25`, `truncated_injections` | One row per campaign of the cold-start comparison: 3 samples (`easy`, `medium`, `hard`) × 3 searches (`random`, `bo`, `llm`) × 50 campaigns of 25 injections. `first_injection_found` is the first injection whose best score so far is within 1 % of the optimum (CRF ≥ 0.99); empty if the campaign never found it. `truncated_injections` counts injections with a compound still on the column at 42 min. **Simulated data**, derived from `results/crf_over_runs.csv` in [gradient-llm](https://github.com/amyth-create/gradient-llm), which holds every injection. |

The figures in `../figures/` are drawn from the run data of the same project.
`file_tokens.png`, `peaks_gallery.png`, `method53_models.png` and
`reading_by_release.png` come from 113 measured oligolactide runs; the export
files themselves are not public.

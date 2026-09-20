# Stage 2 Context Distance Exploratory Analysis

This analysis reads existing Stage 2 results and NPZ traces only. No Qwen3-8B inference was run.

## Definitions

- Embeddings: local `facebook/contriever-msmarco` checkpoint.
- Pooling: attention-mask mean pooling followed by L2 normalization, matching the Stage 2 Most Distant implementation.
- Distance: `1 - cosine_similarity`.
- Gold token: the first/canonical alias token sequence saved in `gold_aliases[0].token_ids`; this is the existing trace alignment, not a new evaluation definition.
- Logit metrics are computed from the saved full-vocabulary `zp_minus_zm`, `zp`, and `zm` arrays.

## Distance distributions

See `method_statistics.csv`.
Figures were not generated because matplotlib is unavailable in the research environment; no package was installed.
- random: N=100, mean=0.733702, std=0.065649, median=0.742073, min=0.501186, max=0.854867.
- fixed: N=100, mean=0.745894, std=0.057730, median=0.748218, min=0.600163, max=0.854521.
- fixed_permutation: N=100, mean=0.749054, std=0.059442, median=0.747270, min=0.592843, max=0.883867.
- most_distant: N=100, mean=0.875345, std=0.023378, median=0.872464, min=0.836628, max=0.935039.

## Correlations

Pearson and Spearman values are descriptive correlations, not causal evidence. See `correlations.csv`. P-values are unavailable because scipy is not installed.
- random `cosine_distance` vs `logit_l2_mean`: N=100, Pearson=0.15623032670755263, p=None, Spearman=0.17479747974797477, p=None.
- random `cosine_distance` vs `gold_delta_zp_minus_zm_mean`: N=100, Pearson=-0.033925692533559, p=None, Spearman=-0.07168316831683168, p=None.
- random `cosine_distance` vs `top10_overlap_mean`: N=100, Pearson=-0.03623564178130775, p=None, Spearman=-0.0019148637215482068, p=None.
- fixed `cosine_distance` vs `logit_l2_mean`: N=100, Pearson=0.23557222942104383, p=None, Spearman=0.24781278127812778, p=None.
- fixed `cosine_distance` vs `gold_delta_zp_minus_zm_mean`: N=100, Pearson=0.09398889754428559, p=None, Spearman=0.02447044704470447, p=None.
- fixed `cosine_distance` vs `top10_overlap_mean`: N=100, Pearson=-0.12864796305493814, p=None, Spearman=-0.1317455180779216, p=None.
- fixed_permutation `cosine_distance` vs `logit_l2_mean`: N=100, Pearson=0.14774573185839637, p=None, Spearman=0.1632043204320432, p=None.
- fixed_permutation `cosine_distance` vs `gold_delta_zp_minus_zm_mean`: N=100, Pearson=0.12697568634703546, p=None, Spearman=0.011509150915091507, p=None.
- fixed_permutation `cosine_distance` vs `top10_overlap_mean`: N=100, Pearson=-0.11831632975813731, p=None, Spearman=-0.11445928469338781, p=None.
- most_distant `cosine_distance` vs `logit_l2_mean`: N=100, Pearson=0.15771239289918204, p=None, Spearman=0.1384218421842184, p=None.
- most_distant `cosine_distance` vs `gold_delta_zp_minus_zm_mean`: N=100, Pearson=0.0688378005017587, p=None, Spearman=-0.011173184357743058, p=None.
- most_distant `cosine_distance` vs `top10_overlap_mean`: N=100, Pearson=-0.08838273767986418, p=None, Spearman=-0.05556739784343819, p=None.
- pooled_400 `cosine_distance` vs `logit_l2_mean`: N=400, Pearson=0.12671282642586376, p=None, Spearman=0.13798623741398383, p=None.
- pooled_400 `cosine_distance` vs `gold_delta_zp_minus_zm_mean`: N=400, Pearson=0.05191884319851167, p=None, Spearman=0.027493495933170627, p=None.
- pooled_400 `cosine_distance` vs `top10_overlap_mean`: N=400, Pearson=-0.07169177216014791, p=None, Spearman=-0.05971384278435281, p=None.

## Fixed versus Fixed + Permutation

Fixed distance mean=0.745894; permutation distance mean=0.749054.
Fixed mean logit L2=1117.329581; permutation mean logit L2=1269.317688.
Fixed mean gold delta=2.497211; permutation mean gold delta=2.524804.
These are paired descriptive comparisons; they do not establish why the values differ.

## What this dataset can support

The 400 records are sufficient to identify whether distance distributions and within-method correlations are worth follow-up. They are not sufficient to establish a causal effect of semantic distance, because the four c- constructions differ in more than one property and the gold-token alignment is operational.

## Files

- `sample_metrics.csv`: one row per example and method with step-aggregated metrics.
- `step_metrics.csv`: one row per decoding step.
- `correlations.csv`: pooled and per-method correlations.
- `method_statistics.csv`: distance distribution statistics.
- `paired_comparison.csv`: same-example comparison across methods.

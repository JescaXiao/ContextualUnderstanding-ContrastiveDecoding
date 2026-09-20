# Full Stage 2 Distance -> Δz Analysis

This is an offline analysis of the existing 400 Stage 2 records only. No new Qwen3-8B inference was run.

## Scope

- Effective NQ dataset: 597 valid examples.
- Available for this analysis: 4 methods × 100 shared example_ids = 400 records.
- Decoding-step rows: 5974.
- The remaining 497 examples × 4 methods = 1988 Qwen3-8B inferences have not been run.
- Embedding: local Contriever-MS MARCO; attention-mask mean pooling, L2 normalization, cosine distance = 1 - cosine similarity.
- Gold token: existing canonical alias token alignment from `gold_aliases[0].token_ids`.

## Distance distributions

- random: N=100, mean=0.733702, std=0.065649, median=0.742073, range=[0.501186, 0.854867].
- fixed: N=100, mean=0.745894, std=0.057730, median=0.748218, range=[0.600163, 0.854521].
- fixed_permutation: N=100, mean=0.749054, std=0.059442, median=0.747270, range=[0.592843, 0.883867].
- most_distant: N=100, mean=0.875345, std=0.023378, median=0.872464, range=[0.836628, 0.935039].

## Correlations

P-values are computed with scipy. These are exploratory correlations and are not causal estimates.
- pooled_step_400x15 distance vs logit_l2: N=5974, Pearson r=0.088785 (p=6.221e-12), Spearman rho=0.094334 (p=2.752e-13).
- pooled_step_400x15 distance vs gold_token_delta_z: N=2080, Pearson r=0.027978 (p=0.2021), Spearman rho=-0.013590 (p=0.5356).
- pooled_step_400x15 distance vs top10_overlap: N=5974, Pearson r=-0.034136 (p=0.008323), Spearman rho=-0.029346 (p=0.02332).
- pooled_sample_400 distance vs mean_logit_l2: N=400, Pearson r=0.126713 (p=0.01119), Spearman rho=0.137986 (p=0.005704).
- pooled_sample_400 distance vs mean_logit_l1: N=400, Pearson r=0.126062 (p=0.01162), Spearman rho=0.143141 (p=0.004122).
- pooled_sample_400 distance vs mean_logit_linf: N=400, Pearson r=0.094798 (p=0.05819), Spearman rho=0.092503 (p=0.06457).
- pooled_sample_400 distance vs mean_gold_delta_z: N=400, Pearson r=0.051919 (p=0.3003), Spearman rho=0.027493 (p=0.5835).
- pooled_sample_400 distance vs mean_abs_gold_delta_z: N=400, Pearson r=0.102173 (p=0.04111), Spearman rho=0.148619 (p=0.002886).
- pooled_sample_400 distance vs mean_top10_overlap: N=400, Pearson r=-0.071692 (p=0.1524), Spearman rho=-0.059714 (p=0.2334).

## Fixed vs Fixed + Permutation

Mean distance: Fixed=0.745894; Permutation=0.749054.
Mean sample-level ||Δz||2: Fixed=1117.329581; Permutation=1269.317688.
Mean sample-level gold Δz: Fixed=2.497211; Permutation=2.524804.

## Interpretation limits

- The four methods produce different distance ranges, so pooled correlations may reflect method composition; method-wise correlations are reported separately.
- A distance/logit correlation does not establish that semantic distance causes the logit change.
- This analysis cannot be generalized to all 597 valid examples because 1988 full-model inferences are missing.
- Gold-token values use the existing canonical-alias step alignment and are not teacher-forced causal measurements.

## Figures

- `distance_vs_delta_z_l2.png`: one point per decoding step.
- `distance_vs_gold_delta_z.png`: valid aligned gold-token steps.
- `distance_vs_topk_overlap.png`: one point per decoding step.
- `distance_vs_delta_z_by_method.png`: same observations with method markers/colors.
- `binned_distance_vs_delta_z.png`: fixed-width distance bins; error bars are standard deviation.

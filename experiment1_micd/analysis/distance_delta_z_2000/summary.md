# Full Stage 2 Distance -> Δz Analysis

This is an offline analysis of the existing 2,000 formal Stage 2 records only. No new Qwen3-8B inference was run.

## Scope

- Effective NQ dataset: 597 valid examples.
- Available for this analysis: 4 methods × 500 shared example_ids = 2,000 records.
- Decoding-step rows: 29,882.
- These 2,000 records combine the previous 400 records with 1,600 new formal records.
- Embedding: local Contriever-MS MARCO; attention-mask mean pooling, L2 normalization, cosine distance = 1 - cosine similarity.
- Gold token: existing canonical alias token alignment from `gold_aliases[0].token_ids`.

## Distance distributions

- random: N=500, mean=0.732888, std=0.069395, median=0.742750, range=[0.395476, 0.902121].
- fixed: N=500, mean=0.742267, std=0.056238, median=0.744525, range=[0.420025, 0.883120].
- fixed_permutation: N=500, mean=0.746698, std=0.057377, median=0.748226, range=[0.561063, 0.883867].
- most_distant: N=500, mean=0.874163, std=0.022698, median=0.871873, range=[0.823413, 0.949693].

## Correlations

P-values are computed with scipy. These are exploratory correlations and are not causal estimates.
- pooled_step_2000 distance vs logit_l2: N=29882, Pearson r=0.036068 (p=4.471e-10), Spearman rho=0.038681 (p=2.251e-11).
- pooled_step_2000 distance vs gold_token_delta_z: N=11024, Pearson r=0.066225 (p=3.4e-12), Spearman rho=0.037641 (p=7.715e-05).
- pooled_step_2000 distance vs top10_overlap: N=29882, Pearson r=-0.025107 (p=1.421e-05), Spearman rho=-0.019075 (p=0.0009755).
- pooled_sample_2000 distance vs mean_logit_l2: N=2000, Pearson r=0.054363 (p=0.01504), Spearman rho=0.064194 (p=0.004079).
- pooled_sample_2000 distance vs mean_logit_l1: N=2000, Pearson r=0.051369 (p=0.0216), Spearman rho=0.063298 (p=0.004628).
- pooled_sample_2000 distance vs mean_logit_linf: N=2000, Pearson r=0.053116 (p=0.01752), Spearman rho=0.049857 (p=0.02577).
- pooled_sample_2000 distance vs mean_gold_delta_z: N=2000, Pearson r=0.090890 (p=4.689e-05), Spearman rho=0.087857 (p=8.346e-05).
- pooled_sample_2000 distance vs mean_abs_gold_delta_z: N=2000, Pearson r=0.109351 (p=9.487e-07), Spearman rho=0.116850 (p=1.603e-07).
- pooled_sample_2000 distance vs mean_top10_overlap: N=2000, Pearson r=-0.054793 (p=0.01426), Spearman rho=-0.044190 (p=0.04816).

## Fixed vs Fixed + Permutation

Mean distance: Fixed=0.742267; Permutation=0.746698.
Mean sample-level ||Δz||2: Fixed=1177.737994; Permutation=1333.580455.
Mean sample-level gold Δz: Fixed=2.750293; Permutation=2.844863.

## Interpretation limits

- The four methods produce different distance ranges, so pooled correlations may reflect method composition; method-wise correlations are reported separately.
- A distance/logit correlation does not establish that semantic distance causes the logit change.
- This analysis cannot be generalized to all 597 valid examples; 97 examples per method remain outside this 500-example-per-method analysis.
- Gold-token values use the existing canonical-alias step alignment and are not teacher-forced causal measurements.

## Figures

- `distance_vs_delta_z_l2_2000.png`: one point per decoding step.
- `distance_vs_gold_delta_z_2000.png`: valid aligned gold-token steps.
- `distance_vs_topk_overlap_2000.png`: one point per decoding step.
- `distance_vs_delta_z_by_method_2000.png`: same observations with method markers/colors.
- `binned_distance_vs_delta_z_2000.png`: fixed-width distance bins; error bars are standard deviation.

## Comparison with the previous 400-record analysis

The previous analysis used 400 formal records; this analysis uses 2,000 formal records. Correlations are descriptive and not causal.

### Previous 400

- pooled_step_400 distance vs logit_l2: Pearson r=0.08878523423445267, Spearman rho=0.09433427957904983, N=5974.
- pooled_step_400 distance vs gold_token_delta_z: Pearson r=0.02797783193572967, Spearman rho=-0.013590287057001015, N=2080.
- pooled_step_400 distance vs top10_overlap: Pearson r=-0.034136251675461526, Spearman rho=-0.029345902973967906, N=5974.

### Current 2,000

- pooled_step_2000 distance vs logit_l2: Pearson r=0.03606794566051352, Spearman rho=0.0386806086520542, N=29882.
- pooled_step_2000 distance vs gold_token_delta_z: Pearson r=0.06622461145490996, Spearman rho=0.037641111035265816, N=11024.
- pooled_step_2000 distance vs top10_overlap: Pearson r=-0.025106779048449365, Spearman rho=-0.019074659733190884, N=29882.

## Scope limits

- These are 2,000 formal records, not all 597 valid NQ examples.
- The analysis does not include smoke directories.
- Correlation does not establish a causal effect of semantic distance.

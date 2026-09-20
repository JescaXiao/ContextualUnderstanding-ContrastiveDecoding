# MICD mechanism analysis v1

This is a read-only descriptive analysis. It uses the shared contains-answer evaluator from evaluation_v2. It does not establish a causal mechanism.

## A. Direct observations

- Experiment 1 C/B groups are defined as Open-book wrong/correct versus MICD correct/wrong under the shared substring evaluator.
- At each Experiment 1 first-divergence step, raw NPZ logits are used directly; probabilities and ranks are computed from the full vocabulary.
- The gold token is the token at the same decoding step from the canonical gold alias tokenizer sequence. This is an operational alignment, not proof that the model's free generation is teacher-forced onto the gold answer.
- Experiment 2 has no full logits; only saved top-k probabilities and CAD/MICD top-k score/probability are used.

## B group statistics

- M_open: n=18, mean=-22.36127387152778, median=-23.9375, sd=15.095677737728778, positive_fraction=0.0.
- M_micd: n=18, mean=-16.16997612847222, median=-12.4375, sd=18.022000606987255, positive_fraction=0.1111111111111111.
- delta_M: n=18, mean=6.191297743055555, median=4.90625, sd=7.8831969689742625, positive_fraction=0.6666666666666666.
- gold_context_gain: n=18, mean=9.900444878472221, median=4.96875, sd=11.322362322954914, positive_fraction=0.8888888888888888.
- gold_contrastive_gain: n=18, mean=11.320909288194445, median=5.34375, sd=12.536812254506048, positive_fraction=0.8333333333333334.
- open_context_gain: n=18, mean=10.597222222222221, median=7.5, sd=12.068798306598692, positive_fraction=0.7222222222222222.
- open_contrastive_gain: n=18, mean=5.826388888888889, median=1.625, sd=13.695019683592534, positive_fraction=0.6111111111111112.
- First divergence: n=29, steps={0: 15, 1: 3, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 2, 9: 3, 12: 1}.
## C group statistics

- M_open: n=15, mean=-18.445833333333333, median=-16.375, sd=12.54311463323129, positive_fraction=0.0.
- M_micd: n=15, mean=-6.303515625, median=-6.875, sd=16.414527232124303, positive_fraction=0.4.
- delta_M: n=15, mean=12.142317708333334, median=10.52734375, sd=10.033657350213167, positive_fraction=0.9333333333333333.
- gold_context_gain: n=15, mean=10.615364583333333, median=9.125, sd=10.620602801311927, positive_fraction=0.7333333333333333.
- gold_contrastive_gain: n=15, mean=14.957682291666666, median=12.4375, sd=10.605932527829205, positive_fraction=1.0.
- open_context_gain: n=15, mean=10.808333333333334, median=7.75, sd=11.210831284754851, positive_fraction=0.8.
- open_contrastive_gain: n=15, mean=3.0083333333333333, median=0.0, sd=7.9564196153318925, positive_fraction=0.4666666666666667.
- First divergence: n=19, steps={0: 13, 1: 3, 6: 1, 7: 1, 8: 1}.

## C/B versus A/D background

- `margin_analysis.csv` includes all Experiment 1 groups. Statistics below use only rows with a reliable canonical gold-token alignment at first divergence.
- A: aligned margin rows delta_M n=31, mean=7.567666330645161, positive_fraction=0.7741935483870968; gold context_gain mean=4.148823399697581; gold contrastive_gain mean=6.389876827116935.
- B: aligned margin rows delta_M n=18, mean=6.191297743055555, positive_fraction=0.6666666666666666; gold context_gain mean=9.900444878472221; gold contrastive_gain mean=11.320909288194445.
- C: aligned margin rows delta_M n=15, mean=12.142317708333334, positive_fraction=0.9333333333333333; gold context_gain mean=10.615364583333333; gold contrastive_gain mean=14.957682291666666.
- D: aligned margin rows delta_M n=122, mean=6.427126024590164, positive_fraction=0.7622950819672131; gold context_gain mean=2.5869620901639343; gold contrastive_gain mean=4.415215163934426.

## B. Statistical associations

- The detailed C/B margin, rank, probability, and gain values are in `margin_analysis.csv`, `correction_token_analysis.csv`, and `regression_token_analysis.csv`.
- `mechanism_summary.csv` compares first divergence and length/EOS statistics for A/B/C/D, not just C/B.
- A positive delta_M means the MICD combined score margin for the aligned gold token over the Open-book-selected token is larger than the Open-book z+ margin at the first divergence step.
- A positive gain means z+ is larger than the corresponding baseline direction for that token; it does not by itself imply selection.

## C. Mechanism hypotheses consistent with the observations

- If C has positive gold delta_M and positive gold contrastive/context gains relative to B, that pattern would be consistent with MICD improving the relative status of the aligned gold token.
- If wrong-candidate gains are negative or smaller in C, that would be consistent with suppression of the Open-book candidate.
- These are hypotheses consistent with the saved distributions, not proofs of causal mechanism.

## D. Not established by these files

- Experiment 2 cannot establish raw-logit directions outside stored top-k because full logits were not saved.
- Canonical gold-token step alignment does not reveal what the model would have generated under gold-prefix teacher forcing.
- First divergence association does not prove that the listed score change caused the final answer correction.
- Unequal trajectory lengths and EOS make later-step paired comparisons unavailable when one method has stopped.

## Next useful plots

- C versus B distributions of delta_M and gold/wrong-token context_gain and contrastive_gain.
- Gold rank change and probability change at first divergence.
- First divergence step histograms for A/B/C/D.
- Open/MICD length difference and EOS indicators by group.

## Experiment 2 direction check

Experiment 2 C/B validation rows: 8. Raw z0/z+/z- scores are marked unavailable; see `experiment2_validation.csv`.

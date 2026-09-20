# First descriptive analysis: Experiment 1 vs Experiment 2

This report uses only completed `results.jsonl`, available CSVs, and Experiment 1 trace NPZ files. It reports descriptive observations and does not claim a mechanism for MICD. Primary paired categories use normalized exact match recomputed from the stored answers and aliases; original per-record `exact_match` fields are retained but are not assumed to have identical definitions across experiments.

## Input structure

- Experiment 1: 300 records; no `token_analysis.csv`, `topk_analysis.csv`, or `metadata.json` was present. Full logits are available in per-method NPZ traces with z0/zp/zm and differences.
- Experiment 2: 100 records; token/top-k CSVs are present. No full-vocabulary logits were saved; z0/z+/z- raw score fields are unavailable where absent from results.
- Trajectory lengths differ by method in both datasets; all aligned token summaries use only `step < min(open_book_length, micd_length)`.

## experiment1_fixed_cminus

Sample count: 300. MICD paired outcomes: A_correct_correct=0 (0.0%), B_open_correct_micd_wrong=0 (0.0%), C_open_wrong_micd_correct=0 (0.0%), D_wrong_wrong=300 (100.0%).
CAD paired outcomes: A_correct_correct=0 (0.0%), B_open_correct_micd_wrong=0 (0.0%), C_open_wrong_micd_correct=3 (1.0%), D_wrong_wrong=297 (99.0%).
Unique negative examples: 1; self-negative count: 0; c- equal c+ count: 0.

## experiment2_random_cminus

Sample count: 100. MICD paired outcomes: A_correct_correct=48 (48.0%), B_open_correct_micd_wrong=3 (3.0%), C_open_wrong_micd_correct=3 (3.0%), D_wrong_wrong=46 (46.0%).
CAD paired outcomes: A_correct_correct=48 (48.0%), B_open_correct_micd_wrong=3 (3.0%), C_open_wrong_micd_correct=4 (4.0%), D_wrong_wrong=45 (45.0%).
Unique negative examples: 89; self-negative count: 0; c- equal c+ count: 0.

## C/B cases

Correction cases (Open-book wrong -> MICD correct): 3. Regression cases (Open-book correct -> MICD wrong): 3.

### Corrections

- experiment2_random_cminus index=20 example_id=-2385757550383917711 question=in the song i drive your truck who is he talking about | open=the brother who died in the united states army | micd=his brother | cad=the brother who died in the united states army | first divergence=0
- experiment2_random_cminus index=42 example_id=2142753216627246962 question=isdn uses b & d channels. what is d channel use for | open=carrying control and signaling information | micd=control and signaling information | cad=carrying control and signaling information | first divergence=0
- experiment2_random_cminus index=91 example_id=1321443496772706078 question=when did indoor toilets become common in america | open=1920s | micd=after world war i | cad=After World War I | first divergence=0

### Regressions

- experiment2_random_cminus index=13 example_id=1420146296895908944 question=where did the battle of issus take place | open=southern Anatolia | micd=near the mouth of the Pinarus River | cad=southern Anatolia | first divergence=0
- experiment2_random_cminus index=38 example_id=-6480140677271403639 question=how many jimmy johns are there in the us | open=more than 2,500 | micd=over 2,500 | cad=more than 2,500 | first divergence=0
- experiment2_random_cminus index=75 example_id=618673237462258667 question=the world famous corn belt is in which country | open=United States | micd=United States of America | cad=United States | first divergence=2

## Token-level observations

- Experiment 1 supports exact raw score/probability extraction from NPZ for z0, z+, z-, z+-z0, z+-z-, CAD, and MICD at aligned steps.
- Experiment 2 supports stored top-k probabilities and CAD/MICD top-k scores/probabilities, but not raw z0/z+/z- scores or full-vocabulary gold-token probabilities when the token is absent from stored top-k.
- The next useful comparison is the distribution of first Open-book/MICD token divergence by C versus B, together with gold-token probability changes where the underlying score data exists.
- These observations describe associations in the saved trajectories; they do not establish why MICD is effective.

## Questions not answerable from current files

- Experiment 2 raw z0/z+/z- score changes for arbitrary vocabulary tokens cannot be recovered because full logits were not saved.
- Experiment 2 exact gold-token probabilities for MICD/CAD cannot be guaranteed when the gold token is outside stored top-k.
- A causal explanation of a token choice cannot be established from top-k snapshots alone.

## Recorded-field cross-check

The primary paired categories in `paired_outcomes.csv` use normalized exact match recomputed from stored answers and aliases. The following counts use the original per-record fields exactly as saved, and are shown only to expose evaluation-implementation differences.
- `experiment1_fixed_cminus` recorded `exact_match`: closed_book=0/300, open_book=0/300, cad=1/300, micd=0/300.
- `experiment1_fixed_cminus` recorded `contains_answer`: closed_book=32/300, open_book=99/300, cad=104/300, micd=89/300.
- `experiment2_random_cminus` recorded `exact_match`: closed_book=15/100, open_book=51/100, cad=52/100, micd=51/100.
- `experiment2_random_cminus` recorded `contains_answer`: closed_book=21/100, open_book=59/100, cad=62/100, micd=60/100.
- `experiment1_fixed_cminus` recorded exact_match MICD paired outcomes: D_wrong_wrong=300.
- `experiment2_random_cminus` recorded exact_match MICD paired outcomes: D_wrong_wrong=46, A_correct_correct=48, B_open_correct_micd_wrong=3, C_open_wrong_micd_correct=3.

- Experiment 2 source indices contained in Experiment 1: 100/100; this permits source-row matching, but c- and generation outputs differ.


# Method, result and limits of a test of Insight Engine 1.5.3 against the nine tradecraft standards of ICD 203

**Date** 2026-12-20.
**Engine** `insight-engine` 1.5.3; `engine-package.sha256` holds the SHA-256 checksum and the file name of the package used.
**Writer model** Opus 5.5 for every analysis.
**Rater models** Opus 5.5 and Fable 5.2: each analysis was scored once by each.

## What was done

- **Cases.** Ten cases written from public reports, each with a case account, a question and a statement of criteria (`design/case-N.md`, `question-N.md`, `criteria-N.md`), which every writer and rater was given, and a list of public sources (`case-N-sources.md`), which only the raters were given.
- **Analyses with the engine.** For each case, one Opus 5.5 instance carried out the analyse skill of 1.5.3 in one pass, with web search; under a standing deferral, the instance put no gate question to the operator and recorded a default answer to each (`design/instruction-E.md`).
- **Analyses without the engine.** For each case, one Opus 5.5 instance, given the same case account, question and statement of criteria, and web search, but not the skill files, wrote an analysis that answers the question (`design/instruction-B.md`).
- **Scoring.** Each of the 20 analyses was scored by one Opus 5.5 rater and one Fable 5.2 rater, who were not told whether the engine was used (`design/rater-instruction.md`). On the scale, a rater gives 0, 1 or 2 points on each of the nine tradecraft standards of ICD 203, section D.6.e, for a total out of 18. The operator approved the scale before any run started.
- **Key.** In `KEY.json`, each run is listed with its case and the kind of analysis. `runs/` holds each run's instruction and analysis; `scores/` holds each rater's scores and reasons.
- **Figures.** `analyse.py` computes every figure below from `scores/` and `KEY.json`, and writes `RESULTS.json`.

## Result

| | With the engine | Without the engine |
|---|---|---|
| Mean total out of 18 (10 analyses, each scored by 2 raters) | 15.55 | 14.30 |
| As a percentage of 18 | 86.4% | 79.4% |

- On the mean of the two raters' totals, the analysis written with the engine scored higher in 7 of the 10 cases, the same in 1, and lower in 2. The mean difference over the cases was 1.25 points.
- A paired t-test on the ten differences gives p = 0.030; a Wilcoxon signed-rank test gives p = 0.027; a sign test, which uses only the direction of each difference, gives p = 0.18.
- The analyses written with the engine scored higher on standards 1, 2, 3, 4, 5 and 8, and lower on standards 6, 7 and 9. Of those three, the difference was largest on standard 9, visual information: a mean of 1.15 with the engine and 1.70 without it.
- With the Opus 5.5 rater's scores alone, the analyses written with the engine scored 1.1 points higher on average; with the Fable 5.2 rater's scores alone, they scored 1.4 points higher.
- On each standard, the two raters gave the same score to between 15 (standards 2 and 8) and 20 (standard 7) of the 20 analyses. The two raters gave the same total to 6 of the 20 analyses.

## Limits

- The test had ten cases, and one analysis of each kind per case.
- The raters are language models, from the same company as the writer model, and one of the two raters of each analysis is the same model as the writer.
- A rater could recognise an analysis written with the engine from its receipt line and its grade marks; one analysis written without the engine also contains [V] and J marks, and its writer wrote its own definition of [V] (see `PROTOCOL-DEVIATIONS.md`).
- The scale was written for this test. It is not the scale of T-ICD-001, whose scale is not recorded, so the figures of this test cannot be compared with the 92% and 75% reported in T-ICD-001.
- The test is not a formal compliance review.

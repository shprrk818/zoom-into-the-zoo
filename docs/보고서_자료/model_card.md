# Model card: ZOOm in the ZOO (A2-G9)

The kiosk uses two models. Both run locally on the Raspberry Pi 5.

## 1. Animal engine (`animal20q/engine.py`)

| Item | Description |
|---|---|
| Task | Identify which of 23 representative animals (37 species) the player is thinking of |
| Input | Button answers (yes/no, 3-choice, 4-choice, "I don't know"), age band, response time |
| Output | Probability of each animal; next question or guess |
| Method | Bayesian update with expected-information question selection |
| Source of probabilities | Team-made workbook (`data/Animal_20Q_RaspberryPi_Data.xlsx`) and answer trust by observation difficulty (0.95 / 0.85 / 0.72) |
| On-device learning | After each game in which the animal becomes known, the answers are added to a count table (`learn.json`), which shifts later answer probabilities |
| Guess rule | Top probability ≥ 0.85, lead ≥ 0.45, at least 4 questions. Set during design, not tuned on a validation set |

**Results**

| Test | Engine | B2 strict filter | B1 fixed order |
|---|---|---|---|
| Simulated games, 10% answer noise, 20-question mode (n = 740 per method) | 98.5% | 82.2% | 61.1% |
| Real kiosk games, 10-question mode (n = 28 completed) | 78.6% (95% CI 60.5–89.8%) | 39.3–64.3% (replay range) | not run |
| Same, without 9 games answered only with the first button (n = 19) | 68.4% (95% CI 46.0–84.6%) | 47.4–63.2% (replay range) | not run |

- The simulated test starts with an empty learning table, so it does not measure the benefit of learning from players.
- The two rows use different modes and must not be compared directly.
- B2's replay range is explained in `실측/실측결과_요약.md`, section 5.

## 2. Age-band model (`animal20q/age_lr.py`)

| Item | Description |
|---|---|
| Task | Estimate age (3–14) and age band (3–6 / 7–10 / 11–14) to choose the starting difficulty |
| Input | Height, face width, inter-pupil width, (height − 130)²/100, missing-face flag |
| Method | Multinomial logistic regression, 12 classes, numpy only |
| Exported file | `data/age_lr_default.json`: trained 1 December 2026 on 20,000 synthetic reference children, no real samples |
| Evaluated version | Trained on the 20,000 reference children plus 1,600 simulated booth cases (weight 20), tested on 400 held-out simulated cases |

**Results of the evaluated version (n = 400, synthetic)**

| Model | Accuracy | Macro-F1 |
|---|---|---|
| A0 fixed height cutoffs | 81.8% | 0.820 |
| Logistic regression | 83.8% | 0.841 |

The difference in macro-F1 is +0.021 (95% bootstrap CI −0.001 to +0.046), so the improvement is inconclusive. The exported file was not scored separately on this test set.

## Intended use and limits

- For a supervised zoo exhibit. Estimated age is only a starting difficulty and must not be read as a measure of ability.
- Neither model has been evaluated with identified children. Players in the 28 real games were not recorded.
- Workbook labels are provisional.
- Without a camera, or if the caregiver declines it, the age band is chosen with the buttons.

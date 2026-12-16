# Labelling Protocol — animal–question table (workbook D1)

This protocol describes how the team labels the workbook, as it is set up in the workbook's own instruction sheets (`읽어 주세요`, `애매한 칸 확인`, `뺀 질문`, `1단계 구분 확인`). Section 5 reports the agreement check of 15–16 December 2026.

## 1. Unit of labelling

- One cell = one representative animal × one question.
  - Stage 1: 23 animals × 71 questions.
  - Stage 2: species × 43 questions.
- The question is about what a child can **see** at the enclosure. Examples: size compared with the child, number of legs, fur or scales, colour and pattern.

## 2. Allowed values

| Value | Meaning | How the model uses it |
|---|---|---|
| `예` (yes) | Clearly true when the animal is seen | Expected answer = yes |
| `아니요` (no) | Clearly false | Expected answer = no |
| `애매` (ambiguous) | Hard to judge by eye, or depends on viewing | Not used to separate animals (every answer equally likely) |
| `종마다 다름` (differs by species) | True for some species of this representative animal, false for others | Not used in Stage 1; Stage 2 uses species-level values |
| Option name (3-choice / colour / pattern) | Which option a child would pick | Expected option(s) |

## 3. Rules

1. **Observable only.** Knowledge questions such as "Is it a mammal?" are removed from the game. They become fun facts after the answer (sheet `뺀 질문`).
2. **Observation difficulty** is set per question:
   - easy: children rarely get it wrong; the model trusts the answer about 95%;
   - normal: about 85%;
   - hard: easily missed; about 72%.
   The model's tolerance for wrong answers follows this difficulty.
3. **If in doubt, mark `애매`** and add the cell to the sheet `애매한 칸 확인` with the reason and what to check. Do not force a yes/no.
4. **Site-dependent questions must be checked on site.** Examples: D05 "indoor exhibit" and E08 "several animals".
5. **Separability check.** Sheet `1단계 구분 확인` counts, for the most confusable pair of animals, how many questions tell them apart. The target is 3 or more questions for every pair.
6. **Team check column.** Each Stage 1 row has a "팀 확인" value: confirmed / site check needed / keeper check needed / needs fixing.

## 4. Current status (from the workbook, 11 Dec 2026)

- Ambiguous or species-dependent cells listed for checking: 114 (108 in Stage 1, 6 in Stage 2). Recorded check results: 0.
- Team check column, Stage 1:
  - 4 rows: site check needed
  - 2 rows: keeper check needed
  - 3 rows: needs fixing
  - 62 rows: no status yet
  - 0 rows: confirmed

## 5. Agreement check (15–16 December 2026)

| Item | Result |
|---|---|
| Sample | 164 of 1,633 Stage 1 cells (10.04%), random, seed 20261215, 68 distinct questions, drawn from the archived 6 December v5 workbook |
| Raters | Two team members labelled the same items |
| Exact agreement, all pairs | 105/164 (64.0%) |
| Exact agreement, without 15 pairs containing "unknown" | 105/149 (70.5%) |
| Agreement on 136 eligible yes/no-format pairs | 98/136 (72.1%); expected by chance 58.8% |
| Cohen's kappa on those 136 pairs | 0.32 (limited agreement beyond chance) |
| Disagreements | 59, split 30/29 between the raters for a follow-up review |
| Follow-up outcome | 29 definite, 28 unknown, ambiguous or species-dependent, 1 deferred, 1 question recommended for removal |

The follow-up outcomes were 6 yes, 17 no, 6 multiple-choice, 16 unknown, 11 ambiguous, 1 species-dependent, 1 deferred (S050) and 1 recommended for future question removal (S070, question A31).

**Kappa rule:** start from the 151 yes/no-format pairs, leave out 15 that contain "unknown", and count "differs by species" as "ambiguous" for both raters.

**Files** (`labeling_validation/`)

| File | Content |
|---|---|
| `Rater_A_final_164.xlsx`, `Rater_B_final_164.xlsx` | Original ratings, unchanged |
| `G9_Kappa_results.xlsx` | Paired ratings, kappa calculation, disagreements |
| `G9_Adjudication_59_Review_Combined.xlsx`, `Adjudication_review_59.md` | Follow-up review of the 59 disagreements |
| `Labeling_review_AB.md` | Note on the paired review |
| `APPROVAL_2026-12-16.md` | Approval record; replaces the "pending" status in the earlier notes |

**How to read this**

- Rater A used AI assistance, and the follow-up review was also AI-assisted. This is an assisted review, not a fully independent reliability test.
- Both raters approved the follow-up outcomes on 16 December. The outcomes are provisional, not verified ground truth.
- No benchmark label, question or difficulty setting was changed, so the reported simulation results are unaffected.
- The archived v5 workbook was checked against its recorded SHA-256 (`ad6ec0360da10eb614b6350ec799028ba17db3d3e248439f5e2168a8ff040a`).
- It has not been confirmed that the v5 workbook is identical to the workbook used for the 11 December benchmark.

## 6. Still open

- The 114 flagged cells have no recorded check result, and no Stage 1 row is marked confirmed.
- Site-dependent questions still need a check at the zoo or with a keeper.
- Label reliability is therefore not established.

# Safety and privacy summary

This page summarises the design and what was tested. It is not the signed homeroom safety and privacy check.

## Privacy by design

| Question | Answer |
|---|---|
| What could the sensors capture? | The tablet camera sees the child and caregiver. The buttons record answers and response times. |
| What is stored? | Question IDs, answers, times and results. Numeric age samples (height, face width, inter-pupil width, actual and predicted age) only if the caregiver agrees. |
| What is not stored? | Photos, video, voice and names. Souvenir photos stay in memory and in a temporary print file, and are deleted at the end of the session or after a 6-minute timeout. |
| Where is it processed? | On the Raspberry Pi 5. Logs stay on its SD card under `~/.animal20q/`; game records were copied off for the report. |
| Consent | Asked on the screen before the camera is used, with a "no camera" choice. |

## Fail-safe states

| Situation | What the kiosk does | Evidence |
|---|---|---|
| No camera, or camera declined | Age band is chosen with the buttons | Software test `test_no_camera_goes_to_age` |
| Adult-sized height reading | Asks for a check, then age buttons | Software test `test_adult_then_age_buttons` |
| Three failed height readings | Caregiver chooses the age band | In code (`App.after_measure`) |
| Contradictory answer | Asks an easier question or a confirmation | Software test `test_contradiction_reask_and_invalidate`; 16 times in 12 of the 30 recovered games |
| No input for 120 s | Ends the session and deletes the photo | In code |

Physical tests of camera refusal, height failure and the idle reset were not recorded separately.

## Physical hazards

| Hazard | What we did | Status |
|---|---|---|
| Tipping | Polystyrene foam-board bottom with anti-slip pads, which limit sliding, not tipping. A wider 90 × 60 cm base was planned but not fitted | Stayed upright in normal use; no tipping test. A wider base or fixing to a wall is needed before public use |
| Head and neck bending | Internal supports and a thicker top plate | Observed only; no load test |
| Exposed or loose wiring | Wiring closed behind the button panel; loose connections soldered | Shown in the demonstration |
| Tripping on the power cable | Cable routed behind the kiosk | Confirmed by the team |
| Sharp edges | Sanded | Confirmed by the team |

Tipping, load and electrical tests are needed before public use.

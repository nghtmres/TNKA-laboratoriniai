# Oz defence / Ozo gynimas

Select a NEW short excerpt outside chapters I–XII from the same original book, approximately150–250 words with clear actors/actions. The lecturer reads it and prepares3 source-supported facts first; no need to know the whole plot. Keep it out of the recorded validation/test set.

1. Student identifies3 facts and writes a short expected summary without AI.
2. Predict which facts Lead-2/ranking/T5 may preserve, then run the student's methods.
3. Change only generation length32→64 OR insert one neutral opening sentence; explain why this is an inference/input change, not training.
4. Verify a specific actor, goal, cause or negation against the actual source. Do not repair an output silently using remembered plot details.

A wrong prediction is acceptable if the student can trace and explain the result. Grade the stated rubric, not whether T5 wins or whether prose is eloquent. Target6–8 minutes; actual group scheduling is separate.


Embedding check:student explains the384D sentence vectors,normalized mean and one actual cosine score,then shows why those2 source sentences were selected. Selection does not train weights. Compare with T5 generated wording and source-supported facts.

## Own correction / Savarankiškas pataisymas

Ask the student to show the original weakness, the exact code change and the validation before/after evidence. Ask why it helped or failed and whether it could harm a different passage. No improvement is required. Assess within the existing experiment/defence criteria; do not increase the overall grade weights. / Studentas parodo trūkumą, konkretų kodo pakeitimą ir validavimo rezultatus prieš / po; paaiškina, kodėl padėjo arba nepavyko ir kada galėtų pakenkti.

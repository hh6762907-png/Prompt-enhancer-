# Prompt diagnostic rubric

Score the **source prompt** in seven dimensions, 0–4 each. Cite a brief phrase/evidence for each rating. This is structured judgment, not a validated predictor of model performance or outcome quality.

| Dimension | Weight | 0 | 2 | 4 |
|---|---:|---|---|---|
| Intent and clarity | 20% | Goal absent/conflicting | Goal identifiable; success/scope vague | Outcome, audience, success and scope clear |
| Context | 15% | Essential context absent | Some useful context; material gaps | Relevant inputs/environment identified |
| Constraints and boundaries | 15% | Critical boundaries absent/conflict | Partial requirements/permissions | Musts, preferences, prohibitions and authority clear |
| Execution/actionability | 15% | No usable direction | Broad steps; gaps in dependencies | Proportionate sequence, decisions and stop handling |
| Deliverable specification | 10% | No identifiable output | Type known, format/handoff unclear | Output shape and handoff clear |
| Verifiability | 15% | No completion evidence | General quality language | Observable checks/evidence |
| Risk and uncertainty | 10% | Material risks ignored | Some uncertainty/risk named | Relevant privacy, safety, assumptions and fallback addressed |

Ratings 1 and 3 are intermediate judgments between the listed anchors. Compute `sum(weight × rating ÷ 4)` for a total out of 100. If a dimension is genuinely not applicable, omit it and renormalize remaining weights proportionally; state the omission. Do not round in a way that suggests precision. Interpret bands only as discussion aids: 0–39 substantial redesign likely; 40–69 notable gaps; 70–84 targeted fixes; 85–100 relatively well-specified. A high total does not validate facts, safety, or downstream results.

Use this score only when the user asks for a diagnosis or the numeric rubric is useful; do not add it by default to a simple rewrite. Optimize for fidelity, safety, and task-specific acceptance—not for a higher rubric total. When evaluating a proposed rewrite, cite concrete text that supports each material improvement and note any tradeoff or newly introduced assumption. Do not describe the score as measured model performance, predict that it will improve outputs, or treat a higher score as evidence that it will.

If the user specifically asks whether a rewrite improves actual model responses, a rubric score alone cannot answer that. When testing is authorized and practical, compare the original and revised prompts on representative inputs using the same model and settings and the same task-specific criteria. Report the cases and limitations; a small comparison is evidence only about those conditions, not proof of general improvement. Do not run prompts against external systems unless authorized.

## Worked calculation (illustrative)

Source prompt: “Fix the login bug in my app.” It has a recognizable goal, but no observed failure, desired behavior, environment, authority, or acceptance checks. Ratings below use the anchors above and are reasoned judgments, not objective measurements.

| Dimension | Rating | Calculation | Points | Evidence / diagnosis |
|---|---:|---|---:|---|
| Intent | 2/4 | 20 × 2 ÷ 4 | 10.00 | “Fix” is goal-like; bug and success are undefined. |
| Context | 0/4 | 15 × 0 ÷ 4 | 0.00 | No app/repository or symptom context. |
| Constraints | 0/4 | 15 × 0 ÷ 4 | 0.00 | No scope or permissions. |
| Execution | 1/4 | 15 × 1 ÷ 4 | 3.75 | Generic action only. |
| Deliverable | 1/4 | 10 × 1 ÷ 4 | 2.50 | A fix is implied, no handoff shape. |
| Verifiability | 0/4 | 15 × 0 ÷ 4 | 0.00 | No test/evidence criterion. |
| Risk/uncertainty | 0/4 | 10 × 0 ÷ 4 | 0.00 | Authentication and production boundaries absent. |
| **Total** |  |  | **16.25 / 100** | Highest-impact gap: symptom and expected behavior; next, local scope/authority and regression evidence. |

A better prompt asks for the symptom/expected behavior, bounds work to authorized local code, requests a focused regression check, and forbids production access/deployment absent authorization (see [coding walkthrough](../examples/coding.md)). This demonstrates the rubric's use; it does not establish that the rewritten prompt produces a better real-world result.

Prioritize fixes by impact and likelihood: resolve scope/permission and high-consequence ambiguity first, then success criteria and output; leave cosmetic preferences last. Reviewers may reasonably differ; consistent anchors and cited evidence make disagreement inspectable.

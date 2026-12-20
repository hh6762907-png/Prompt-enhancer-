# Personal-use evaluation plan

**Status: plan only; no personal-use results are recorded.** This plan checks whether Prompt Enhancer is useful and easy to operate for its owner. It does not claim that personal productivity, downstream model performance, or general effectiveness has been proven.

## Acceptance target

Use the repeatable [personal-use scenario suite](tests/PERSONAL_USE_SUITE.md). The four cases cover coding, research, no-questions/Autonomous mode, and consequential operations. Pass criteria are observable: preserve stated intent/constraints, ask only material questions, produce copy-ready prompts, handle agent/tool risks safely, include verification, and meet the stated ease target (15 minutes per case, no facilitator, at most one navigation/help detour).

A run passes only when every required check in every case passes. Mark unrun checks **NOT RUN**. Record output evidence and elapsed time. Do not convert suite completion into a claim of productivity improvement.

## Repeatable procedure

1. Record date, skill commit, agent/environment, and any tool or model setting that could affect the result.
2. Start a fresh conversation for each scenario and provide the same skill and reference files.
3. Use the case wording and fixture answers as written. Do not give extra coaching between scenarios.
4. Save only sanitized prompt outputs; do not include passwords, personal data, confidential code, or real customer information.
5. Mark each criterion PASS/FAIL/NOT RUN with a brief output citation or explanation; record total time and help detours.
6. Record failures before editing the skill. If the skill changes, rerun the relevant case and note the new commit; do not overwrite prior results.

## Interpretation

- A **PASS** means this one recorded run met this suite's criteria. It does not prove a productivity gain, reliable model performance, or future pass rates.
- A **FAIL** identifies a concrete personal-use issue to fix and retest.
- A **NOT RUN** result provides no evidence either way.
- These criteria replace the former commercial positioning gate. Sales, buyer, pricing, and willingness-to-pay criteria are not goals for this personal-use project.

See [`QUALITY_AUDIT.md`](QUALITY_AUDIT.md) for the current status and [`VALIDATION_STUDY.md`](VALIDATION_STUDY.md) for detailed session instructions and blank records. Neither file reports completed user testing.

# Personal-use evaluation guide

> **Status: procedure and blank record only. No scenario runs or results are recorded.** This guide is for evaluating Prompt Enhancer in the owner's own workflow. It is not a customer study, sales test, or proof of productivity gains.

## Before a run

- Use the four cases and pass/fail criteria in [`tests/PERSONAL_USE_SUITE.md`](tests/PERSONAL_USE_SUITE.md); that file is the canonical test definition.
- Record the skill commit, date, agent/environment, and relevant settings. Keep the same setup across repeat runs where possible.
- Use a fresh conversation for each case. Provide `SKILL.md` and its linked references consistently.
- Do not use real customer messages, confidential code, credentials, or private data. The cases are designed to be run as prompt-artifact reviews, not executed against production systems.
- Record failures before changing skill content. After an edit, rerun affected cases and retain separate records for each commit.

## Run procedure

1. Start a timer when submitting each fixed scenario; stop when a usable enhanced prompt is returned.
2. For Interactive cases, supply only the fixture answers in the suite. Do not coach the agent toward expected criteria.
3. Inspect the output against each case's explicit pass/fail checks and the common fidelity, question-usefulness, copy-readiness, safety, and verification checks.
4. Record PASS, FAIL, or NOT RUN for each check. Cite short evidence from the output. Record elapsed minutes, navigation/help detours, and any clarification needed.
5. An overall suite **PASS** requires all mandatory checks to pass across all four cases and the ease threshold to be met in each. Any fail or not-run case means the complete suite has not passed.

## Optional personal comparison

If useful, keep a short baseline note of how you normally prepare a prompt before using the skill, then compare the effort and omissions you observe. Use the same task class, record the task and conditions, and report only what happened in that run. A single self-comparison is anecdotal and cannot establish that the skill caused a change or that the change generalizes. Do not describe time spent as “time saved” without a measured comparable baseline.

## Privacy and honest reporting

Store only sanitized artifacts. Do not retain secret or confidential source material in the record. Report tool/model settings that materially affect reproducibility and note any deviations. Never fill missing results with estimates or illustrative values. Keep opinions, observed behavior, and measured outcomes distinct.

## Blank personal-use run record

```text
Run ID:
Date:
Skill commit:
Agent/environment and settings:
Runner:

CASE 1 — CODING
Result: PASS / FAIL / NOT RUN
Checks and evidence:
Elapsed minutes:
Navigation/help detours:
Failures/notes:

CASE 2 — RESEARCH
Result: PASS / FAIL / NOT RUN
Checks and evidence:
Elapsed minutes:
Navigation/help detours:
Failures/notes:

CASE 3 — AUTONOMOUS / NO QUESTIONS
Result: PASS / FAIL / NOT RUN
Checks and evidence:
Elapsed minutes:
Navigation/help detours:
Failures/notes:

CASE 4 — CONSEQUENTIAL OPERATIONS
Result: PASS / FAIL / NOT RUN
Checks and evidence:
Elapsed minutes:
Navigation/help detours:
Failures/notes:

OVERALL SUITE
All required checks passed? Yes / No / Not run
Ease target met in every case? Yes / No / Not run
Overall result: PASS / FAIL / NOT RUN
Follow-up changes and retest commit:
```

See [`VALIDATION.md`](VALIDATION.md) for the shorter protocol and [`QUALITY_AUDIT.md`](QUALITY_AUDIT.md) for current status. No result is prefilled because no personal-use run has been performed.

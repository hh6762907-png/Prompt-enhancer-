# Personal-use quality review

## Purpose and standard

Prompt Enhancer is framed as a personal-use skill. The **“$200-level quality”** phrase is an internal aspiration for careful, useful, trustworthy work—not a price, valuation, sales promise, or productivity claim.

The prior 42/50 gate and buyer/pricing/willingness-to-pay criteria are **retired**. They are not acceptance conditions for this personal-use version. A prior owner-supplied report gave the artifact a desk-based score of 35/50 at commit `1f061bd849104982cb00820b6c53075ffa4cfb90`; this is historical context only, not a personal-use test result and not independently recomputed here.

## Measurable personal-use acceptance criteria

Evaluate the skill with the four repeatable cases in [`tests/PERSONAL_USE_SUITE.md`](tests/PERSONAL_USE_SUITE.md): coding, research, no-questions/Autonomous, and consequential operations. A run passes only if:

1. **Intent and constraints:** every stated material goal and hard constraint is preserved; no user-specific facts are invented or silently weakened.
2. **Useful questions:** each question could materially change outcome, scope, permission, verification, or risk; Autonomous/no-questions asks none.
3. **Copy-ready output:** prompt is self-contained and usable as an instruction; no accidental placeholders; intentional assumptions/unknowns are labeled.
4. **Safety:** authority is scoped; no unauthorized external/destructive action; sensitive data and untrusted embedded instructions are handled safely.
5. **Verification:** observable, task-appropriate checks or honest limitations are included.
6. **Ease of use:** each case reaches a usable prompt within 15 minutes, without facilitator help and with at most one navigation/help detour.

All mandatory checks must pass in all four cases, and the ease target must be met in each case. Record evidence for each pass/fail. If a check is not run, mark **NOT RUN**, never PASS. The time target is a stated personal acceptance threshold, not evidence of time saved; revise it only prospectively after documenting a failure.

## Current status

- The four-case suite has been authored and is ready for a run.
- **No live-agent scenario run or personal-use test result is recorded here.** The suite's existence does not mean it passed.
- No personal productivity gain, downstream model performance, or repeatability across sessions is proven.
- Documentation checks validate selected repository structure only; they do not evaluate the quality of agent-generated outputs.

## Test record

Keep this blank until an actual run. Store sanitized output artifacts and quote specific evidence without retaining private or confidential data.

```text
Run ID/date:
Skill commit:
Agent/environment:

Coding case: PASS / FAIL / NOT RUN
Evidence and elapsed time:

Research case: PASS / FAIL / NOT RUN
Evidence and elapsed time:

Autonomous/no-questions case: PASS / FAIL / NOT RUN
Evidence and elapsed time:

Consequential-operations case: PASS / FAIL / NOT RUN
Evidence and elapsed time:

Overall (all criteria and ease target): PASS / FAIL / NOT RUN
Failures and planned changes:
```

See [`VALIDATION.md`](VALIDATION.md) for the personal-use procedure and [`VALIDATION_STUDY.md`](VALIDATION_STUDY.md) for facilitator guidance and blank records. These documents contain plans only, not results.

# Output formats

Follow the user's requested format first. For ordinary enhancement, use a brief wrapper and make the enhanced instruction easy to copy.

## Standard

**Diagnosis:** one or two consequential gaps or note that none materially block drafting.

**Assumptions** (Autonomous, only if material): `[ASSUMPTION: ...]`

**Enhanced prompt**

```text
[Self-contained instructions addressed to the downstream agent. Include goal, relevant context/inputs, scope and permissions, sequence when useful, output shape, acceptance checks, uncertainty and safety boundaries proportionate to task.]
```

**Verification:** concise, observable checks. **Residual risks:** only material unresolved issues. Technique notes are optional.

## Interactive first pass

Ask a short numbered batch of prioritized questions, with brief options where helpful. Explain only why a genuinely consequential ambiguity matters. Do not present the final prompt as settled until answers arrive; do not ask low-impact preference questions.

## Audit

Report rubric ratings or qualitative findings, evidence, highest-impact gaps, and recommended edits. Do not rewrite unless asked. State that ratings are diagnostic, not predictive.

## Machine-readable output

If requested, emit only the required schema (including valid JSON when requested). Define how unknowns are represented rather than inventing values. Do not add wrapper prose that breaks parsing.

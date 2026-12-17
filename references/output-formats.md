# Output formats

Follow the user's requested format first. For ordinary enhancement, use a brief wrapper and make the enhanced instruction easy to copy.

## Standard

**Diagnosis:** one or two consequential gaps or note that none materially block drafting.

**Assumptions** (in any mode, only when a material inference affects the prompt): `[ASSUMPTION: ...]`. In Interactive mode, prefer asking about material unknowns when the answer could change the result; if an assumption remains, label it. In Autonomous mode, never ask and state only material, bounded assumptions.

**Enhanced prompt**

```text
[Self-contained instructions addressed to the downstream agent. Include goal, relevant context/inputs, scope and permissions, sequence when useful, output shape, acceptance checks, uncertainty and safety boundaries proportionate to task.]
```

**Verification:** concise, observable checks. **Residual risks:** only material unresolved issues. Technique notes are optional.

## Missing source with no questions

Return these labeled parts, without inventing task content:

- **Blocker:** “No source prompt/task was provided, so I cannot faithfully enhance it.”
- **Blank scaffold (not an enhanced prompt):** `[Goal/outcome]; [context/inputs]; [constraints/permissions]; [deliverable]; [success checks].`
- **Minimum input for a true rewrite:** the rough prompt or task description.

Keep the scaffold visibly generic and do not ask a question when questions are prohibited.

## Interactive first pass

Ask a short numbered batch of prioritized questions, with brief options where helpful. Explain only why a genuinely consequential ambiguity matters. Do not present the final prompt as settled until answers arrive; do not ask low-impact preference questions. If material assumptions remain in any mode, label them; in Interactive mode prefer clarifying them when the answer could materially change the result.

## Audit

Report rubric ratings or qualitative findings, evidence, highest-impact gaps, and recommended edits. Do not rewrite unless asked. State that ratings are diagnostic, not predictive.

## Machine-readable output

If requested, emit only the required schema (including valid JSON when requested). Define how unknowns are represented rather than inventing values. Do not add wrapper prose that breaks parsing.

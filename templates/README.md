# Templates and finalization

Templates are starting points, not mandatory forms. Choose the closest domain file, copy it, and keep only sections that affect the task.

## Finalize before use

1. Fill essential facts from the user or trusted supplied context. Do not guess user-specific facts.
2. Separate **must** requirements from preferences; remove irrelevant sections and resolve contradictions.
3. Replace every `[bracketed field]`. If a value is optional and unknown, remove the field or state it remains unknown. Never leave an accidental placeholder in a production prompt.
4. Mark consequential inferred defaults exactly as `[ASSUMPTION: ...]`; do not label supplied facts as assumptions. Use `[UNKNOWN: ...]` for an unresolved material value, and a named runtime field such as `[RUN_DATE: YYYY-MM-DD]` only when the user/downstream agent must supply it; say whether missing values require stopping. In no-questions mode, use safe assumptions only; if an essential fact has no safe default, state the blocker and provide a bounded scaffold.
5. Check permissions, recipient/data scope, and approval before external or irreversible action. A template does not grant authority.
6. Confirm the output and acceptance checks are observable and appropriate; request concise evidence, not hidden reasoning.

**Essential varies by task:** the outcome and scope are always essential; context, permissions, deliverable details, and verification become essential when their absence changes correctness or risk. Tone/length preferences are often optional. See [general](general.md), [coding](coding.md), [research](research.md), [automation and operations](automation-operations.md), and [creative](creative.md).

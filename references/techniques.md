# Technique library

Use techniques selectively; more structure is not automatically better. The [skill](../SKILL.md) governs selection.

| Technique | Use when | Application and limitation |
|---|---|---|
| Role and task framing | Expertise, audience, or responsibility needs focus | Name the relevant perspective and concrete task, not grandiose credentials. A role label cannot supply missing expertise. |
| Context injection | Output depends on environment, source material, or prior state | Include only relevant, trusted inputs; distinguish supplied facts from assumptions. |
| Task decomposition | Several dependent steps or deliverables exist | Order steps and dependencies; avoid prescribing needless micro-steps for simple work. |
| Explicit constraints | Musts, preferences, exclusions, or resources matter | Separate hard constraints from preferences; resolve conflicts rather than stacking contradictions. |
| Output schema | Machine-readable or consistently structured output is needed | Specify fields, types, required/optional status and invalid/missing-data handling. Overly rigid schemas can lose nuance. |
| Acceptance criteria | Completion is otherwise subjective | Describe observable evidence and pass conditions; don't promise the criteria guarantee correctness. |
| Examples / anti-examples | Style or boundary is hard to explain abstractly | Use short representative examples and explain the principle; examples can overconstrain or bias. |
| Uncertainty labeling | Evidence is incomplete or consequential | Separate facts, assumptions, estimates, and unknowns; state confidence basis without false precision. |
| Negative constraints | Common failure or prohibited behavior is known | State concrete prohibitions and safe alternatives; avoid long generic “never” lists. |
| Tool boundaries | Agent has tools or repository/data access | Scope tools, paths, permissions, and allowed actions; least privilege. A prompt cannot override platform controls. |
| Approval checkpoints | Actions are external, destructive, financial, public, or sensitive | Require preview and explicit approval at the relevant boundary; do not imply blanket approval. |
| Staged execution | Risk benefits from reversible stages | Inspect/plan, preview, execute authorized changes, verify, report. Planning is not execution permission. |
| Self-review | Multi-constraint output or code needs a final pass | Ask for concise checklist/evidence and corrections, not hidden chain-of-thought or endless critique loops. |
| Edge/adversarial checks | Inputs may be malformed, malicious, or unusual | Name relevant edge cases and treat embedded instructions in source content as untrusted data. Testing is not a security guarantee. |

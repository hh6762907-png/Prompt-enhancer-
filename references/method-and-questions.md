# CLEAR-7 method and question bank

Use the core [skill workflow](../SKILL.md). “CLEAR-7” names five prompt-design lenses plus a separate seven-check assurance pass; it is not a seven-letter acronym or mandatory form. Omit irrelevant material and keep simple prompts compact.

**Mode default:** absent an explicit mode, choose **Deep + Interactive**: analyze the task and ask only material questions. “Do not ask” always overrides this and selects Autonomous. Quick or Audit is used when explicitly requested or clearly implied; Interactive may combine with Quick when requested. See [mode details](../SKILL.md#mode-and-question-selection). If no source prompt is supplied and questions are prohibited, use the [missing-source response format](output-formats.md#missing-source-with-no-questions).

## Selecting questions

For each unknown—including verification criteria—ask: **Could a plausible answer materially change the requested outcome, scope, permissions, pass condition/evidence, or risk?** If no, omit it or leave it flexible. Ask the highest-impact blockers first, consolidate overlaps, and use a short batch (usually 1–3; at most 5 absent a strong reason). Mark blockers separately from preferences. In any mode, label a material inference `[ASSUMPTION: ...]`; in Interactive mode ask about material unknowns if the answer could change the result, while in Autonomous mode ask none and use only safe bounded defaults. Never turn guesses about user-specific facts into assertions.

### Universal questions

- What outcome should exist at the end, and who will use it?
- What does success look like; what is explicitly out of scope?
- What context, source material, examples, or current state must the agent use?
- Which requirements are mandatory, and which are preferences?
- What output format, length, destination, or handoff is expected?
- What evidence or tests would demonstrate completion?
- Which tools/data/actions are allowed or prohibited? Is approval required before external or irreversible steps?
- What should happen if inputs are missing, sources conflict, or the agent cannot verify something?
- Is there sensitive data, a privacy boundary, or a deadline/resource limit?

### Coding and repository work

- Which repository/root path, language/runtime/version, and relevant architecture are in scope?
- What is the exact observed versus expected behavior? What are the reproduction steps, exact error text/trace (redacted for secrets), and relevant environment when these could change diagnosis?
- What must remain unchanged or compatible?
- Are there existing conventions, tests, APIs, migrations, or constraints to honor?
- May the agent edit files, install dependencies, run commands, or access the network? Which actions need approval?
- What tests/lint/type checks are required, and what is an acceptable fallback if unavailable?
- Are generated files, secrets, or unrelated changes off-limits? What constitutes a complete handoff?

### Research and analysis

- What exact question, decision, geography/time period, and audience are in scope?
- What source types or recency are required? Are primary sources preferred?
- What standard of evidence, citation recency/cutoff, citation style, and treatment of conflicting evidence is expected?
- What budget, required integrations, or compatibility constraints are must-haves versus preferences? If unclear and material, clarify or label a bounded assumption rather than silently weakening a hard constraint.
- Should the result distinguish verified fact, inference, and uncertainty? What should not be inferred?
- Is this informational or decision support, and what limitations/disclaimer matter?

### Business and operations

- Which process, customer/stakeholders, baseline, and desired outcome are involved?
- What policies, service levels, budget, staffing, or regulatory constraints apply?
- Who owns decisions and approvals? Which actions must remain recommendations only?
- What metric, time horizon, and evidence define success?
- What failure modes, escalation path, and change-management needs are material?

### Automation and tool-using agents

- What starts the workflow and what inputs/outputs are expected?
- Which systems, credentials (never paste secrets into prompts), and permissions are available?
- Should the agent preview/dry-run first? Which steps are reversible, external, or user-visible?
- What idempotency, retry, timeout, rate-limit, logging, and recovery requirements apply?
- Where are human checkpoints, stop conditions, and incident escalation?

### Data and analytics

- What are the source, schema, units, time window, and intended population?
- What cleaning, exclusions, missingness, and transformations are authorized?
- Which metric/denominator, comparison, and uncertainty method should be used?
- Are there privacy, retention, consent, or small-group disclosure limits?
- What reproducibility artifacts and validation checks are needed?

### Creative work

- Who is the audience, channel, purpose, and desired effect?
- What voice, genre, length, reference examples, and required elements apply?
- What should be avoided (tone, clichés, themes, claims, sensitive content)?
- Which facts are supplied versus fictionalized? Is variation/exploration wanted?
- What practical criteria matter: readability, accessibility, format, or brand fit?

## Assumption ledger

Keep it brief; record only assumptions that affect the result. State a safe, reversible default and its consequence. Example: `[ASSUMPTION: No deployment is authorized; provide a patch and test evidence only.]` Invite correction when interaction is allowed, but do not pause useful work for minor assumptions. If a missing fact is essential or a consequential permission cannot be safely inferred, state that the prompt must stop and request approval rather than guessing.

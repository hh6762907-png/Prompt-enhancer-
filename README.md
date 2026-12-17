# Prompt Enhancer

A portable instruction set for people who **repeatedly delegate coding, research, or operational work to AI agents** and want a more reliable brief before handing off. The initial buyer hypothesis is a solo consultant, developer, or small team; it is not market-validated. This is a practical skill and toolkit, not a model, agent platform, or promise of better outcomes.

The design differentiator is the workflow as a whole: adaptive question selection and a no-questions path feed an explicit assumption ledger, bounded agent authority, copy-ready prompt, and observable verification. That is a design intent, not a claim of superiority or proven results.

## First use

1. Keep this repository's files together. Start with [`SKILL.md`](SKILL.md) and give your agent that file **and the linked `references/` files**. Templates and examples are optional. The skill depends on those relative references for its full question bank, rubric, and guidance.
2. In your agent's supported instruction/skill mechanism, ask it to use `SKILL.md` on the actual rough prompt. This repository does not provide or claim a platform-specific installer. If your agent only accepts one file, use `SKILL.md` alone as a compact version; detailed reference links will not be available unless copied into its context.
3. Choose a mode: **Quick** for simple low-risk work; **Deep** for complex or consequential work; **Audit** for diagnosis only; **Interactive** to clarify first; **Autonomous** for no questions. Say “don't ask questions” to force Autonomous.
4. Check the result: confirm the source goal is preserved, assumptions are labeled, approval boundaries match your intent, and the enhanced prompt is copy-ready. Resolve or remove placeholders before handing it off.

**Try it:** “Use this skill in Autonomous mode. Improve the following prompt without asking questions: ‘Fix my app.’ If the request is too underspecified, give me a bounded scaffold rather than inventing a bug.” See the full [coding walkthrough](examples/coding.md).

## Troubleshooting

- **Agent cannot open references:** provide `SKILL.md` and the linked `references/` files together or use only the core file with the understanding that detail is omitted.
- **Agent asks questions despite ‘don't ask’:** repeat that Autonomous mode is required; the skill says this takes precedence.
- **Source prompt is missing:** the agent should ask for it if allowed. If questions are prohibited, it should explain the blocker and offer a blank scaffold—not invent a task.
- **Output is too long:** request Quick mode, a concise prompt, and only material assumptions/risks.
- **Agent claims execution or verification:** check which actions and tests were actually performed; a generated prompt itself does not authorize execution.

## Product scope and evidence status

The repository delivers the skill, references, templates, and **illustrative** worked walkthroughs. Its examples demonstrate how to apply the written method, not measured model performance or customer outcomes. Local checks cover documentation links and whitespace only; no live agent trials, integrations, platform installation, or customer research have been conducted. The rubric is a structured judgment aid, not a validated predictor.

No claim is made that customers will pay $200 or that outcomes are guaranteed. Product readiness and willingness to pay are separate questions. See [validation protocol](VALIDATION.md) for a responsible way to gather evidence; it is a plan, not completed research.

## Map

- [`SKILL.md`](SKILL.md) — authoritative portable instruction.
- [`references/`](references/method-and-questions.md) — method, question bank, techniques, safety, rubric, output formats, failure patterns.
- [`templates/`](templates/README.md) — general and domain prompt scaffolds plus finalization guide.
- [`examples/`](examples/README.md) — three illustrative end-to-end walkthroughs.
- [`QUALITY_AUDIT.md`](QUALITY_AUDIT.md) — iterative repository review record.
- [`VALIDATION.md`](VALIDATION.md) — uncompleted evidence-gathering protocol.
- [`LICENSE`](LICENSE) — terms included in this repository; provenance caveat applies.

## Limitations and provenance

Prompt quality depends on the task, agent, and tools. The repository cannot enforce permissions or validate downstream work. Before commercial redistribution, confirm that the distributor has rights to all included contributions and that the license is appropriate; this repository does not establish ownership or provide legal advice. See [LICENSE](LICENSE).

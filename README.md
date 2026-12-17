# Prompt Enhancer

A portable instruction set for people who **repeatedly delegate coding, research, or operational work to AI agents** and want a more reliable brief before handing off. The initial buyer hypothesis is a solo consultant, developer, or small team; it is not market-validated. This is a practical skill and toolkit, not a model, agent platform, or promise of better outcomes.

The method is **CLEAR + 7 checks**: five prompt-design lenses (Core intent, Landscape, Edges, Action path, Result shape) followed by a separate seven-check assurance pass. Adaptive question selection and a no-questions path feed an assumption ledger, bounded agent authority, copy-ready prompt, and observable verification. This is a design choice, not a claim of proven superiority or results.

## First use

1. Keep this repository's files together. Start with [`SKILL.md`](SKILL.md) and give your agent that file **and the linked `references/` files**. Templates and examples are optional. The skill depends on those relative references for its full question bank, rubric, and guidance.
2. In your agent's supported instruction/skill mechanism, ask it to use `SKILL.md` on the actual rough prompt. This repository does not provide or claim a platform-specific installer. If your agent only accepts one file, use `SKILL.md` alone as a compact version; detailed reference links will not be available unless copied into its context.
3. Choose a mode: **Quick** for a fast, low-risk pass; **Deep** for thorough analysis; **Audit** for diagnosis only; **Interactive** to clarify first; **Autonomous** for no questions. By default, the skill uses **Deep + Interactive**. Saying “don't ask questions” overrides that default and selects Autonomous. Explicitly name another mode to override the default.
4. Check the result: confirm the source goal is preserved, assumptions are labeled, approval boundaries match your intent, and the enhanced prompt is copy-ready. Resolve or remove placeholders before handing it off.

**Try it:** “Use this skill in Deep + Interactive mode to improve: ‘Fix the login bug in my app.’ Ask only the highest-impact questions, then produce a bounded, verifiable prompt.” See the [coding walkthrough](examples/coding.md). For a no-questions example, follow the Autonomous behavior in [`SKILL.md`](SKILL.md#mode-and-question-selection).

## Troubleshooting

- **Agent cannot open references:** provide `SKILL.md` and the linked `references/` files together or use only the core file with the understanding that detail is omitted.
- **Agent asks questions despite ‘don't ask’:** repeat that Autonomous mode is required; the skill says this takes precedence.
- **Source prompt is missing:** the agent should ask for it if allowed. If questions are prohibited, it should explain the blocker and offer a blank scaffold—not invent a task.
- **Output is too long:** request Quick mode, a concise prompt, and only material assumptions/risks.
- **Agent claims execution or verification:** check which actions and tests were actually performed; a generated prompt itself does not authorize execution.

## Product scope and evidence status

The repository delivers the skill, references, templates, and **illustrative** worked walkthroughs. Its examples demonstrate how to apply the written method, not measured model performance or customer outcomes. The local checker covers selected documentation structure and consistency; no live agent trials, integrations, platform installation, or customer research have been conducted. The rubric is a structured judgment aid, not a validated predictor.

No claim is made that customers will pay $200 or that outcomes are guaranteed. Product readiness and willingness to pay are separate questions. See [validation protocol](VALIDATION.md) for a responsible way to gather evidence; it is a plan, not completed research.

## Map

- [`SKILL.md`](SKILL.md) — authoritative portable instruction.
- [`references/README.md`](references/README.md) — index to method/questions, techniques, safety, rubric, formats, and failure patterns.
- [`templates/README.md`](templates/README.md) — template index and placeholder finalization guide; links to five templates.
- [`examples/README.md`](examples/README.md) — four illustrative examples, including three end-to-end walkthroughs.
- [`QUALITY_AUDIT.md`](QUALITY_AUDIT.md) — subjective iterative repository review record.
- [`VALIDATION.md`](VALIDATION.md) — proposed, uncompleted evidence-gathering protocol.
- [`CHANGELOG.md`](CHANGELOG.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md) — maintenance history and contribution guidance.
- [`scripts/check_docs.py`](scripts/check_docs.py) — optional, dependency-free structural checks and focused self-tests (Python 3.9+).
- [`LICENSE`](LICENSE) — ownership/authority is unresolved. Its MIT text refers to a copyright notice that is not supplied; owner/legal review is needed before redistribution. No license choice is made here.

**Maintainer checks:** run `python3 scripts/check_docs.py`, `python3 scripts/check_docs.py --self-test`, and `git diff --check`. The checker supports a limited subset of inline links, common GFM heading IDs, fenced blocks, and pipe tables; it is not a full Markdown parser and does not validate meaning, legal rights, prompt performance, or market demand.

## Limitations and provenance

Prompt quality depends on the task, agent, and tools. The repository cannot enforce permissions or validate downstream work. Before commercial redistribution, confirm that the distributor has rights to all included contributions and that the license is appropriate; this repository does not establish ownership or provide legal advice. See [LICENSE](LICENSE).

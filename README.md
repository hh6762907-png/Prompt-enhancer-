# Prompt Enhancer

A portable prompt-enhancement skill for **personal use**: improve rough instructions before handing them to an AI agent. It is not framed as a product for sale. The quality aspiration is a **“$200-level quality” standard**—careful, trustworthy, practical, and easy to use—not a price, valuation, or claim that productivity gains are proven.

The method is **CLEAR + 7 checks**: five prompt-design lenses (Core intent, Landscape, Edges, Action path, Result shape) followed by a separate seven-check assurance pass. Adaptive question selection and a no-questions path feed an assumption ledger, bounded agent authority, copy-ready prompt, and observable verification.

## First use

1. Keep this repository's files together. Start with [`SKILL.md`](SKILL.md) and give your agent that file **and the linked `references/` files**. Templates and examples are optional. The skill depends on those relative references for its full question bank, rubric, and guidance.
2. In your agent's supported instruction/skill mechanism, ask it to use `SKILL.md` on your actual rough prompt. This repository does not provide or claim a platform-specific installer. If your agent only accepts one file, use `SKILL.md` alone as a compact version; detailed reference links will not be available unless copied into its context.
3. Choose a mode: **Quick** for a fast, low-risk pass; **Deep** for thorough analysis; **Audit** for diagnosis only; **Interactive** to clarify first; **Autonomous** for no questions. By default, the skill uses **Deep + Interactive**. Saying “don't ask questions” overrides that default and selects Autonomous.
4. Check the result: confirm your goal and constraints are preserved, questions were useful, approval boundaries match your intent, and the enhanced prompt is copy-ready. Resolve or remove placeholders before handing it off.

**Try it:** “Use this skill in Deep + Interactive mode to improve: ‘Fix the login bug in my app.’ Ask only the highest-impact questions, then produce a bounded, verifiable prompt.” See the [coding walkthrough](examples/coding.md). For no-questions behavior, see [`SKILL.md`](SKILL.md#mode-and-question-selection).

## Personal-use quality checks

Use the repeatable four-case [personal-use suite](tests/PERSONAL_USE_SUITE.md): coding, research, Autonomous/no-questions, and consequential operations. It defines explicit pass/fail checks for intent and constraint fidelity, question usefulness, copy readiness, safety, verification, and ease of use. The suite is a test plan; it contains no fabricated results. A pass on one run does not establish personal productivity gains or guarantee future outcomes.

## Scope and evidence status

The repository contains the skill, references, templates, illustrative walkthroughs, a documentation checker, blank personal-use evaluation materials, and a source-review ledger with a traceability map. The source review records its selection and dispositions; it is not a live-agent benchmark or evidence that the skill outperforms alternatives. Examples and checklists are not live-agent benchmarks. No personal productivity result is claimed. The documentation checker assesses selected structural consistency only; it cannot verify prompt quality or downstream task success.

No customer, sales, pricing, or willingness-to-pay criterion is used as a success gate. See [`QUALITY_AUDIT.md`](QUALITY_AUDIT.md) for current personal-use quality status and historical artifact-review context. See [`VALIDATION.md`](VALIDATION.md) and [`VALIDATION_STUDY.md`](VALIDATION_STUDY.md) for the personal evaluation procedure and blank run materials; neither contains results.

## Map

- [`SKILL.md`](SKILL.md) — authoritative portable instruction.
- [`references/README.md`](references/README.md) — index to the full reference set.
- [`references/traceability-map.md`](references/traceability-map.md) — maps reviewed themes to skill locations and dispositions.
- [`references/source-review.md`](references/source-review.md) — reviewed repository files, license metadata, and adoption/rejection rationale.
- [`templates/README.md`](templates/README.md) — template index and placeholder finalization guide.
- [`examples/README.md`](examples/README.md) — illustrative walkthroughs and example.
- [`tests/PERSONAL_USE_SUITE.md`](tests/PERSONAL_USE_SUITE.md) — repeatable scenario cases and binary acceptance checks.
- [`QUALITY_AUDIT.md`](QUALITY_AUDIT.md) — personal-use quality review, not a commercial gate.
- [`VALIDATION.md`](VALIDATION.md), [`VALIDATION_STUDY.md`](VALIDATION_STUDY.md) — personal evaluation protocol and facilitator/run templates; no results claimed.
- [`scripts/check_docs.py`](scripts/check_docs.py) — optional, dependency-free documentation structure checks and self-tests (Python 3.9+).
- [`CHANGELOG.md`](CHANGELOG.md), [`CONTRIBUTING.md`](CONTRIBUTING.md) — project maintenance information.

**Maintainer checks:** run `python3 scripts/check_docs.py`, `python3 scripts/check_docs.py --self-test`, and `git diff --check`. The checker supports a limited subset of inline links, common GFM heading IDs, fenced blocks, and pipe tables; it is not a full Markdown parser.

## Limits

Prompt quality depends on the task, agent, and tools. The repository cannot enforce permissions or validate downstream work. Do not treat a prompt-suite pass as proof of productivity, model performance, or guaranteed quality. The included license/provenance needs owner review before redistribution; this personal-use reframing does not resolve ownership or grant additional rights.

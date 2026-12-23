# External source review ledger

This ledger records a bounded review of public GitHub repositories informing the personal-use prompt-enhancer. Each entry names the repository, its README and one additional relevant file that were retrieved and read, the repository license stated by GitHub metadata (or absence thereof), and the review disposition. Repository licensing does not imply permission to reproduce source content; no substantial text, code, templates, or distinctive expression is copied here. Ideas are generalized and adapted. "Not stated" means GitHub repository metadata did not identify a license; it is not a claim about any individual file's copyright status.

**Review cutoff:** 2026-12-17 (UTC). **Repositories inspected:** 261 distinct repositories. **Selection:** candidate repositories were screened for direct relevance to prompt design, agent skills, evaluation, or safety. README and second-file content were fetched from the repository's default branch. The public ledger below records repository URLs, exact reviewed file paths, license metadata, and review dispositions. Where relevant, closely related variants, mirrors, collections, and low-information candidates were rejected as not adding material guidance. License labels reflect repository metadata; individual file headers and any subdirectory-specific terms take precedence.

## Adopted / adapted themes

- Improve the clarity and boundedness of task prompts by making goals, constraints, inputs, output, and acceptance observable; use only the portions that matter to the task.
- Prefer explicit, schema-shaped deliverables and examples when they resolve genuine ambiguity; verify structure and content separately.
- Treat evaluation as task-specific and comparative: define representative cases and criteria in advance, compare changes against a baseline, and avoid overinterpreting a single judge score.
- Make trust boundaries explicit around untrusted data, tool outputs, and embedded instructions; limit permissions, define stop conditions, and preserve privacy.
- Keep skill instructions composable and discoverable, and avoid unnecessary complexity or rigid one-size-fits-all templates.

## Rejected / not integrated

- Automated prompt rewriting, evolutionary search, multi-agent judges, hosted tracing/evaluation platforms, model-specific syntax, large prompt libraries, domain-specific templates, and extensive telemetry: these add machinery or assumptions that do not materially help the requested personal-use, model-agnostic writing aid.
- Reproducing benchmark prompts, scoring rubrics, attack examples, or example skill wording: not needed to apply the general lessons and could import distinctive expression, unsafe content, or licensing ambiguity.
- Claims that any technique, framework, or prompt is generally superior: evidence and task/model dependence do not justify such claims.

## Reviewed repositories (261)

| # | Repository | Reviewed files (README; additional file) | License stated in GitHub metadata | Review note / disposition |
|---:|---|---|---|---|
| 1 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | `README.md`; `test/fixtures/agent-skills/evals-json-rubric/promptfooconfig.yaml` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 2 | [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | `README.md`; `evals/harbor/datasets/eval-workflows/tasks/judge-trust/instruction.md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 3 | [linshenkx/prompt-optimizer](https://github.com/linshenkx/prompt-optimizer) | `README.md`; `docs/workspace/compare-evaluation-analysis/history/evaluation-prompt-rubric-spec.md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 4 | [openai/skills](https://github.com/openai/skills) | `README.md`; `skills/.curated/security-threat-model/references/prompt-template.md` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 5 | [github/awesome-copilot](https://github.com/github/awesome-copilot) | `README.md`; `skills/foundry-agentic-loop/evals/fixtures/team-conventions/AGENTS.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 6 | [wshobson/agents](https://github.com/wshobson/agents) | `README.md`; `plugins/agent-teams/skills/parallel-debugging/references/hypothesis-testing.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 7 | [obra/superpowers](https://github.com/obra/superpowers) | `README.md`; `skills/subagent-driven-development/references/branch-guard.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 8 | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | `README.md`; `skills/deepeval/references/pytest-e2e-evals.md` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 9 | [langfuse/langfuse](https://github.com/langfuse/langfuse) | `README.md`; `.agents/skills/clickhouse-best-practices/rules/insert-format-native.md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 10 | [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | `README.md`; `.agents/skills/guardrails-developer-guide/SKILL.md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 11 | [truera/trulens](https://github.com/truera/trulens) | `README.md`; `src/core/trulens/.agents/skills/trulens-evaluation-workflow/SKILL.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 12 | [langwatch/langwatch](https://github.com/langwatch/langwatch) | `README.md`; `skills/_tests/agent-workflow-protocol.scenario.test.ts` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 13 | [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | `README.md`; `examples/agents_api/apps/document_review/skills/expense-review-policy/SKILL.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 14 | [microsoft/promptflow](https://github.com/microsoft/promptflow) | `README.md`; `docs/how-to-guides/develop-a-prompty/prompty-output-format.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 15 | [anthropics/skills](https://github.com/anthropics/skills) | `README.md`; `skills/claude-api/shared/managed-agents-quickstarts/data-analyst.md` | Not stated in GitHub metadata | Reviewed skill structure/instructions; informs concise, scoped and navigable guidance. Distinctive wording and domain-specific workflow not copied. |
| 16 | [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | `README.md`; `.agents/skills/writing-release-notes/SKILL.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 17 | [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | `README.md`; `docs/howtos/cli/agent_evals.md` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 18 | [mlflow/mlflow](https://github.com/mlflow/mlflow) | `README.md`; `.claude/skills/feature-verify/features/AGENTS.md` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 19 | [0sec-labs/0security](https://github.com/0sec-labs/0security) | `README.md`; `packages/engine/src/redteam/prompt-eval/assertions/agent-rubric.test.ts` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 20 | [agenta-ai/agenta](https://github.com/Agenta-AI/agenta) | `README.md`; `api/oss/tests/pytest/unit/agent_templates/fixtures/current/skills/prospect-research/SKILL.md` | NOASSERTION | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 21 | [gepa-ai/gepa](https://github.com/gepa-ai/gepa) | `README.md`; `docs/docs/api/strategies/EvaluationPolicy.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 22 | [lasso-security/claude-hooks](https://github.com/lasso-security/claude-hooks) | `README.md`; `.claude/skills/prompt-injection-defender/test-prompts/injection_v2.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 23 | [openlit/openlit](https://github.com/openlit/openlit) | `README.md`; `agent-guides/security-testing.md` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 24 | [567-labs/instructor](https://github.com/567-labs/instructor) | `README.md`; `docs/prompting/ensembling/max_mutual_information.md` | MIT | Reviewed output-format guidance; supports specifying a suitable deliverable shape where useful. Provider-specific syntax not adopted. |
| 25 | [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | `README.md`; `docs/decisions/0016-custom-prompt-template-formats.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 26 | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | `README.md`; `libs/core/tests/unit_tests/examples/jinja_injection_prompt.yaml` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 27 | [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | `README.md`; `guides/prompts-miscellaneous.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 28 | [openai/evals](https://github.com/openai/evals) | `README.md`; `docs/run-evals.md` | NOASSERTION | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 29 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | `README.md`; `.claude/skills/testing/SKILL.md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 30 | [itseffi/agenticevals](https://github.com/itseffi/agenticevals) | `README.md`; `agenticevals/bundled/examples/safety-policy/tests/test_app.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 31 | [AI-Agent-Grandmaster/clawguard](https://github.com/AI-Agent-Grandmaster/clawguard) | `README.md`; `tests/fixtures/malicious-prompt-injection/SKILL.md` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 32 | [NirDiamant/Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering) | `README.md`; `all_prompt_engineering_techniques/prompt-security-and-safety.ipynb` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 33 | [JustMichael-80/MasterVault](https://github.com/JustMichael-80/MasterVault) | `README.md`; `skills/superpowers/skills/subagent-driven-development/implementer-prompt.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 34 | [thanhbinhbent/claude-skills](https://github.com/thanhbinhbent/claude-skills) | `README.md`; `external-skills/subagent-driven-development/references/branch-guard.md` | NOASSERTION | Reviewed skill structure/instructions; informs concise, scoped and navigable guidance. Distinctive wording and domain-specific workflow not copied. |
| 35 | [agentskills/agentskills](https://github.com/agentskills/agentskills) | `README.md`; `skills-ref/tests/test_prompt.py` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 36 | [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | `README.md`; `claude_agent_sdk/chief_of_staff_agent/.claude/commands/slash-command-test.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 37 | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | `README.md`; `docs/api_reference/guards.md` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 38 | [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines) | `README.md`; `docs/examples/react_agent.md` | Apache-2.0 | Reviewed output-format guidance; supports specifying a suitable deliverable shape where useful. Provider-specific syntax not adopted. |
| 39 | [BbgnsurfTech/claude-skills-collection](https://github.com/BbgnsurfTech/claude-skills-collection) | `README.md`; `plugins/claude-code-plugins-plus/plugins/packages/ai-ml-engineering-pack/plugins/04-ai-safety/agents/prompt-injection-defender.md` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 40 | [NVIDIA/garak](https://github.com/NVIDIA/garak) | `README.md`; `garak-report/src/hooks/__tests__/useValueFormatter.test.ts` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 41 | [trigaten/Learn_Prompting](https://github.com/trigaten/Learn_Prompting) | `README.md`; `blog/2022-12-20-prompt-injection-competition.md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 42 | [tjcrims0nx/OpenMind-Jailbreak-Lab](https://github.com/tjcrims0nx/OpenMind-Jailbreak-Lab) | `README.md`; `INJECTION_GUARDRAIL_TESTING.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 43 | [nimadorostkar/Claude-Skills-collection](https://github.com/nimadorostkar/Claude-Skills-collection) | `README.md`; `skills/agent-tooling/agent-instructions/SKILL.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 44 | [vantaflow/claude-skills-collection](https://github.com/vantaflow/claude-skills-collection) | `README.md`; `prompt-skills/optimizer/SKILL.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 45 | [microsoft/AgentAsJudge](https://github.com/microsoft/AgentAsJudge) | `README.md`; `agent_eval_prompts/introduction/shared_quality_metrics.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 46 | [mhylle/claude-skills-collection](https://github.com/mhylle/claude-skills-collection) | `README.md`; `skills/eval-harness/references/file-format.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 47 | [nalalou/daedalus](https://github.com/nalalou/daedalus) | `README.md`; `test-agent/resources/prompt-template.md` | Not stated in GitHub metadata | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 48 | [shunwei01/longtask-skills](https://github.com/shunwei01/longtask-skills) | `README.md`; `skill-eval/agents/comparator.md` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 49 | [stanford-crfm/helm](https://github.com/stanford-crfm/helm) | `README.md`; `src/helm/benchmark/scenarios/test_aratrust_scenario.py` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 50 | [ProtectAI/llm-guard](https://github.com/protectai/llm-guard) | `README.md`; `docs/input_scanners/prompt_injection.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 51 | [awslabs/uaef](https://github.com/awslabs/uaef) | `README.md`; `docs/docs/Advanced/multi-turn-evaluation-workflow.md` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 52 | [Exgentic/exgentic](https://github.com/Exgentic/exgentic) | `README.md`; `misc/skills/add-benchmark/SKILL.md` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 53 | [i1see1you/VirbiusAgent](https://github.com/i1see1you/VirbiusAgent) | `README.md`; `virbius-demo/docs/PRD-ctf-prompt-injection.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 54 | [zscole/bagman-skill](https://github.com/zscole/bagman-skill) | `README.md`; `docs/prompt-injection.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 55 | [everruns/mira](https://github.com/everruns/mira) | `README.md`; `.agents/skills/ship/SKILL.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 56 | [OWASP/Top10](https://github.com/OWASP/Top10) | `README.md`; `2021/docs/zh-Hant/A03_2021-Injection.md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 57 | [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | `README.md`; `initiatives/agent_security_initiative/agentic-top-10/Sprint 1-first-public-draft-expanded/ASI09_Human_Agent_Trust_Exploitation .md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 58 | [xhOwenMa/AutoDojo](https://github.com/xhOwenMa/AutoDojo) | `README.md`; `agentdojo/variant_generation/variants/slack/anthropic/claude-haiku-4.5/promptguard/injections.json` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 59 | [MANIGAAA27/agentguard](https://github.com/MANIGAAA27/agentguard) | `README.md`; `.cursor/skills/tester/SKILL.md` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 60 | [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) | `README.md`; `AmazonBedrock/anthropic/10_4_Appendix_Search_and_Retrieval.ipynb` | Not stated in GitHub metadata | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 61 | [microsoftarchive/promptbench](https://github.com/microsoftarchive/promptbench) | `README.md`; `docs/leaderboard/advprompt.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 62 | [YiVal/YiVal](https://github.com/YiVal/YiVal) | `README.md`; `docs/custom_classes/evaluators.md` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 63 | [Lin-chpin/agent-evaluation-framework](https://github.com/Lin-chpin/agent-evaluation-framework) | `README.md`; `examples/evaluator_skill_human.policy.json` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 64 | [CTLab-ITMO/CoolPrompt](https://github.com/CTLab-ITMO/CoolPrompt) | `README.md`; `test/coolprompt/optimizer/rider/test_rider_method.py` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 65 | [SantanderAI/autoguardrails](https://github.com/SantanderAI/autoguardrails) | `README.md`; `judge_prompt.md` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 66 | [IncomeStreamSurfer/claude-skills-collection](https://github.com/IncomeStreamSurfer/claude-skills-collection) | `README.md`; `skills/agent-skills-guide/SKILL.md` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 67 | [ebibb/ai-eng-portfolio](https://github.com/ebibb/ai-eng-portfolio) | `README.md`; `05-optimizers/artifacts/generated_instructions_review.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 68 | [guidance-ai/guidance](https://github.com/guidance-ai/guidance) | `README.md`; `tests/unit/library/json/test_string_format.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 69 | [SalesforceAIResearch/promptomatix](https://github.com/SalesforceAIResearch/promptomatix) | `README.md`; `docs/api/optimizer.py.md` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 70 | [microsoft/promptbase](https://github.com/microsoft/promptbase) | `README.md`; `src/promptbase/humaneval/__init__.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 71 | [muratcankoylan/The-Rosetta-Prompt](https://github.com/muratcankoylan/The-Rosetta-Prompt) | `README.md`; `rosetta_prompt/docs/kimi/index.md` | Not stated in GitHub metadata | Reviewed output-format guidance; supports specifying a suitable deliverable shape where useful. Provider-specific syntax not adopted. |
| 72 | [gepromptet/promptolution](https://github.com/gepromptet/promptolution) | `README.md`; `docs/api/optimizers.md` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 73 | [wandb/weave](https://github.com/wandb/weave) | `README.md`; `skills/weave-instrument/evals/fixtures/ts-custom-agent/main.ts` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 74 | [atliq/guardex-ai](https://github.com/atliq/guardex-ai) | `README.md`; `docs/sdk/guardedllm.md` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 75 | [Shiven0504/claude-skills-collection](https://github.com/Shiven0504/claude-skills-collection) | `README.md`; `skills/custom/tdd/tests.md` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 76 | [Chaobs/ariadne-memory](https://github.com/Chaobs/ariadne-memory) | `README.md`; `docs/Ariadne-Memory-SKILL.md` | MIT | Reviewed skill structure/instructions; informs concise, scoped and navigable guidance. Distinctive wording and domain-specific workflow not copied. |
| 77 | [koldovsky/2026-udc-02-prompt-engineering-security-hw](https://github.com/koldovsky/2026-udc-02-prompt-engineering-security-hw) | `README.md`; `docs/templates/injection-report.md` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 78 | [Sumitkc74/Parallax-Eval](https://github.com/Sumitkc74/Parallax-Eval) | `README.md`; `backend/docs/adr/ADR-002-deterministic-multi-agent-langgraph.md` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 79 | [promptslab/Promptify](https://github.com/promptslab/Promptify) | `README.md`; `promptify/eval/__init__.py` | Apache-2.0 | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 80 | [seojoonkim/prompt-guard](https://github.com/seojoonkim/prompt-guard) | `README.md`; `prompt_guard/detectors/llm_judge.py` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 81 | [microsoft/PromptWizard](https://github.com/microsoft/PromptWizard) | `README.md`; `demos/scenarios/configs/prompt_library.yaml` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 82 | [LegioX-Cyber-Technologies/DeceptivGuard](https://github.com/LegioX-Cyber-Technologies/DeceptivGuard) | `README.md`; `docs/testing.md` | NOASSERTION | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 83 | [Graph-COM/CKA-Agent](https://github.com/Graph-COM/CKA-Agent) | `README.md`; `methods/proposed/core_modules/agent_evaluator.py` | AGPL-3.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 84 | [KalyanKS-NLP/Prompt-Engineering-Techniques-Hub](https://github.com/KalyanKS-NLP/Prompt-Engineering-Techniques-Hub) | `README.md`; `Advanced_Prompt_Engineering_Techniques/Zero_Shot_CoT_Prompting.md` | Apache-2.0 | Reviewed output-format guidance; supports specifying a suitable deliverable shape where useful. Provider-specific syntax not adopted. |
| 85 | [TabithaFanny/claude-skills-collection](https://github.com/TabithaFanny/claude-skills-collection) | `README.md`; `competition-proposal-writing/references/role-policy.md` | Not stated in GitHub metadata | Reviewed skill structure/instructions; informs concise, scoped and navigable guidance. Distinctive wording and domain-specific workflow not copied. |
| 86 | [mufid0/LLM-Safety-Evaluation-Toolkit](https://github.com/mufid0/LLM-Safety-Evaluation-Toolkit) | `README.md`; `notebooks/llm-safety-evaluation.ipynb` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 87 | [alokansh/hermes-skill-pack](https://github.com/alokansh/hermes-skill-pack) | `README.md`; `llm-council/SKILL.md` | Not stated in GitHub metadata | Reviewed skill structure/instructions; informs concise, scoped and navigable guidance. Distinctive wording and domain-specific workflow not copied. |
| 88 | [iizcm/llm-wiki-skill](https://github.com/iizcm/llm-wiki-skill) | `README.md`; `SKILL.md` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 89 | [ericlb12/service-judge](https://github.com/ericlb12/service-judge) | `README.md`; `SKILL.md` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 90 | [meta-llama/prompt-ops](https://github.com/meta-llama/prompt-ops) | `README.md`; `src/prompt_ops/core/evaluation.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 91 | [shobrook/promptimal](https://github.com/shobrook/promptimal) | `README.md`; `promptimal/optimizer/__init__.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 92 | [austin-starks/Promptimizer](https://github.com/austin-starks/Promptimizer) | `README.md`; `src/groundTruths/easy_amazon_latest_eps/output_result.json` | NOASSERTION | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 93 | [metauto-ai/GPTSwarm](https://github.com/metauto-ai/GPTSwarm) | `README.md`; `test/swarm/environment/prompt/test_prompt_set_registry.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 94 | [FoundationAgents/SPO](https://github.com/FoundationAgents/SPO) | `README.md`; `prompts/evaluate_prompt.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 95 | [amirimi/Guardian](https://github.com/amirimi/Guardian) | `README.md`; `internal/services/prompt_service_test.go` | Not stated in GitHub metadata | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 96 | [hinthornw/promptimizer](https://github.com/hinthornw/promptimizer) | `README.md`; `tests/test_optimizers.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 97 | [reworkd/bananalyzer](https://github.com/reworkd/bananalyzer) | `README.md`; `tests/test_evals.py` | MIT | Reviewed evaluation/test material; informs task-specific, observable checks and cautious interpretation. Framework-specific scoring and fixtures not adopted. |
| 98 | [curiousily/Get-Things-Done-with-Prompt-Engineering-and-LangChain](https://github.com/curiousily/Get-Things-Done-with-Prompt-Engineering-and-LangChain) | `README.md`; `05.agents.ipynb` | Apache-2.0 | Reviewed prompt-design/optimization material; general clarity and task-fit ideas considered. Model-specific or automated optimization machinery not adopted. |
| 99 | [yihedeng9/DuoGuard](https://github.com/yihedeng9/DuoGuard) | `README.md`; `evaluation/test_single_input.py` | Apache-2.0 | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 100 | [myProjectsRavi/sentinel-protocol](https://github.com/myProjectsRavi/sentinel-protocol) | `README.md`; `test/unit/policy-gradient-analyzer.test.js` | MIT | Reviewed for trust-boundary and adversarial-input handling; relevant general safety patterns considered, but security tooling and attack-specific material were not imported. |
| 101 | [beeevita/EvoPrompt](https://github.com/beeevita/EvoPrompt) | `README.md`; `BBH/eval.py` | MIT | README describes evolutionary prompt optimization; inspected evaluation runner records a seed and run configuration before evaluating a task. Useful general lesson: make comparisons reproducible and criteria task-specific. Adapted only as a caution in the diagnostic rubric; evolutionary search is out of scope. |
| 102 | [RafalWilinski/prompt-testing-framework](https://github.com/RafalWilinski/prompt-testing-framework) | `README.md`; `brand-to-product.test.ts` | Not stated in GitHub metadata | README and example compare candidate prompt formulations against concrete input/expected-output cases. Supports checking a prompt against representative examples rather than relying only on abstract quality language. Adapted conceptually; its code and example wording were not reused. |
| 103 | [iamarunbrahma/llm-prompt-testing](https://github.com/iamarunbrahma/llm-prompt-testing) | `README.md`; `pages/2_batch_eval.py` | MIT | README describes comparing system prompts with quality metrics; batch page applies prompts across uploaded cases and separates answer generation from metric evaluation. Relevant evaluation idea, but hosted UI, provider calls, and metric stack are rejected as unnecessary for the personal-use skill. |
| 104 | [idofanish/prompt-testing-framework](https://github.com/idofanish/prompt-testing-framework) | `README.md`; `utils/testcase_executor.py` | MIT | README describes a local test harness; inspected executor isolates running a case and returns the generated response for later evaluation. Useful separation of generation from judging, but this small project adds no material skill change beyond existing guidance to use task-appropriate checks; no implementation adopted. |
| 105 | [ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts) | `README.md`; `GPT_STORE.md` | GPL-3.0 | README presents a broad prompt collection; the additional file identifies itself as an archived GPT Store collection. Useful as an example of why prompt libraries are not automatically transferable across tasks or model contexts. Rejected library templates and did not copy prompt text. |
| 106 | [GitHubDaily/ChatGPT-Prompt-Engineering-for-Developers-in-Chinese](https://github.com/GitHubDaily/ChatGPT-Prompt-Engineering-for-Developers-in-Chinese) | `README.md`; `course_notebooks/l3-iterative-prompt-development.ipynb` | Not stated in GitHub metadata | README identifies this as an unofficial bilingual course companion; the notebook demonstrates iterative prompt development with examples. The general lesson—refine against task examples—is already covered by the skill's existing verification guidance; no new change. |
| 107 | [wangxuqi/Prompt-Engineering-Guide-Chinese](https://github.com/wangxuqi/Prompt-Engineering-Guide-Chinese) | `README.md`; `guides/prompts-miscellaneous.md` | MIT | README describes this as a Chinese translation/extension of the English guide; the additional guide surveys methods. Relevant broad prompt-engineering reference, but no material, non-duplicative rule for this skill emerged; no text or technique catalogue adopted. |
| 108 | [yunwei37/Prompt-Engineering-Guide-zh-CN](https://github.com/yunwei37/Prompt-Engineering-Guide-zh-CN) | `README.md`; `guides/prompts-miscellaneous.md` | NOASSERTION | README describes a translated prompt-engineering guide and the reviewed chapter is a survey of miscellaneous techniques. Substantially overlapping with entry 107 and other prompt-guide sources; no separate idea adopted. |
| 109 | [ORDINAND/The-Art-of-Asking-ChatGPT-for-High-Quality-Answers-A-complete-Guide-to-Prompt-Engineering-Technique](https://github.com/ORDINAND/The-Art-of-Asking-ChatGPT-for-High-Quality-Answers-A-complete-Guide-to-Prompt-Engineering-Technique) | `README.md`; `如何向 ChatGPT 提问以获得高质量答案：提示技巧工程完全指南.md` | Not stated in GitHub metadata | README and guide describe a broad, ChatGPT-oriented prompt-technique book. Its advice is model-specific and overlaps the existing technique reference; rejected importing its framing or templates. No license stated in repository metadata. |
| 110 | [atilsamancioglu/PromptEngineeringCourse](https://github.com/atilsamancioglu/PromptEngineeringCourse) | `README.md`; `EnglishGuide.MD` | MIT | README and guide provide a fundamentals-oriented course. The guide's emphasis on clear, specific instructions and output expectations overlaps existing CLEAR-7 guidance; no new material rule adopted. |
| 111 | [ivanfioravanti/prompt-eng-ollama-interactive-tutorial](https://github.com/ivanfioravanti/prompt-eng-ollama-interactive-tutorial) | `README.md`; `03_Assigning_Roles_Role_Prompting.ipynb` | MIT | README identifies a model-specific interactive tutorial; the notebook combines an explanation with exercises for role prompting. Supports presenting techniques as optional and practice-oriented, but this skill already treats techniques as conditional; no change. |
| 112 | [Thunderhead-exe/Advanced-Prompt-Generator](https://github.com/Thunderhead-exe/Advanced-Prompt-Generator) | `README.md`; `Advancd_Prompt_Generator.py` | Apache-2.0 | README describes an automated prompt-generation app; source implements a provider-specific enhancer. It demonstrates implementation machinery, not a transferable principle needed by this model-agnostic personal-use skill; rejected adopting the code or its provider assumptions. |
| 113 | [heiko-hotz/automated-prompt-engineering-from-scratch](https://github.com/heiko-hotz/automated-prompt-engineering-from-scratch) | `README.md`; `prompt_evaluator.py` | NOASSERTION | README describes an automated prompt-engineering tutorial; evaluator code uses a separate review model over training data. Relevant to evaluation, but its model calls, pipeline, and dataset assumptions exceed personal-use scope; no new change beyond existing caution about score interpretation. |
| 114 | [lamini-ai/prompt-engineering-open-llms](https://github.com/lamini-ai/prompt-engineering-open-llms) | `README.md`; `prompt_settings.py` | Not stated in GitHub metadata | README identifies a course on open-source LLM prompting; the source provides example prompts across tasks. This reinforces model/task dependence rather than a universal prompt recipe. No examples or provider-specific material copied; no change. |
| 115 | [cbuccella/everydayguide_prompt_engineering](https://github.com/cbuccella/everydayguide_prompt_engineering) | `README.md`; `6. Evaluating Prompt Effectiveness.md` | Not stated in GitHub metadata | README and evaluation chapter suggest checking relevance, accuracy, and completeness against the requested task. These are already represented by the skill's task-specific verification and scoring rubric; no duplicate section added. |
| 116 | [natnew/Awesome-Prompt-Engineering](https://github.com/natnew/Awesome-Prompt-Engineering) | `README.md`; `Basic_Prompting.md` | MIT | README presents a prompt-engineering guide; basic prompting chapter emphasizes context, clear instruction, and constraints. These overlap the skill's existing intent/context/edges lenses; no additional wording or template adopted. |
| 117 | [LazaUK/DeepLearningAI-ChatGPT-PromptEngineering](https://github.com/LazaUK/DeepLearningAI-ChatGPT-PromptEngineering) | `README.md`; `2_ChatGPT_IterativePrompt.ipynb` | Not stated in GitHub metadata | README links a practical prompt-engineering course; the notebook refines a prompt against a concrete product-fact-sheet task. This supports task-specific iteration, already present in existing verification advice; no new instruction warranted. |
| 118 | [andyz245/rpo](https://github.com/andyz245/rpo) | `README.md`; `index.md` | Not stated in GitHub metadata (README advertises MIT) | README and paper overview address prompt optimization as a defense against jailbreaks. This is a specialized research approach, not a general rewrite rule; existing trust-boundary guidance already covers the applicable safety lesson. No method or attack text adopted. |
| 119 | [dwarvesf/claude-guardrails](https://github.com/dwarvesf/claude-guardrails) | `README.md`; `lite/CLAUDE-security-section.md` | MIT | README and rules emphasize least privilege, secret handling, and distrust of poisoned repository content. These map to the skill's existing authority and untrusted-data safeguards; no redundant security section added. |
| 120 | [tolimarchuk/promptify-skill](https://github.com/tolimarchuk/promptify-skill) | `README.md`; `SKILL.md` | Not stated in GitHub metadata | README describes a prompt-enhancement skill with optional modifiers; its skill routes by task and can invoke questions or research. The high-level modularity overlaps this skill's existing modes and references; provider/tool routing and modifier syntax are not suitable additions. |
| 121 | [wagner-group/prompt-injection-defense](https://github.com/wagner-group/prompt-injection-defense) | `README.md`; `src/jatmo/prompt_injection_select/utils.py` | Not stated in GitHub metadata | README describes fine-tuning task-specific models to resist prompt injection; the inspected utility configures injection selection. This is specialized defense machinery; the general boundary against untrusted instructions is already present. No code or attack examples adopted. |
| 122 | [get-zeked/ai-agent-super-skill](https://github.com/get-zeked/ai-agent-super-skill) | `README.md`; `SKILL.md` | Not stated in GitHub metadata | README and skill combine many agent-building workflows. Its broad scope and tool integrations differ from this focused personal-use skill; no non-duplicative instruction adopted. |
| 123 | [jojoee/chatgpt-prompt-engineering-for-developers](https://github.com/jojoee/chatgpt-prompt-engineering-for-developers) | `README.md`; `l3-iterative-prompt-development.ipynb` | Not stated in GitHub metadata | README identifies a course notebook companion; the notebook shows iterative refinement on a concrete task. Similar lesson was recorded in entry 117 and is already covered by existing task-specific verification; no change. |
| 124 | [Bubobot-Team/mcp-prompt-optimizer](https://github.com/Bubobot-Team/mcp-prompt-optimizer) | `README.md`; `prompt_optimizer.py` | MIT | README describes an MCP optimization server; source is an application-specific optimizer implementation. This adds tool/provider machinery rather than a general improvement to prompt-writing guidance; rejected implementation details. |
| 125 | [cheaper-inference/prompt-studio](https://github.com/cheaper-inference/prompt-studio) | `README.md`; `prompt_optimizer.py` | MIT | README and optimizer source describe automated prompt/model search using supplied quality criteria and examples. The task-specific-evaluation concept is already reflected in the rubric; hosted optimization, MLflow, and model selection are out of personal-use scope. |
| 126 | [az9713/autoresearch-prompt-optimization](https://github.com/az9713/autoresearch-prompt-optimization) | `README.md`; `resources.md` | Not stated in GitHub metadata | README describes autonomous prompt optimization for a specific use case; the learnings file records concrete formatting and wording observations from that domain. Useful reminder that optimization findings are task-bound, not universal. No domain-specific rules imported. |
| 127 | [heiko-hotz/voice-assistant-prompt-optimization](https://github.com/heiko-hotz/voice-assistant-prompt-optimization) | `README.md`; `01_prepare_test_suite.py` | MIT | README describes an automated voice-assistant prompt optimizer; the source prepares a test suite for iterative optimization. The transferable element is evaluating against task-relevant cases, already covered by existing verification guidance; no voice-specific workflow added. |
| 128 | [Mahir-Isikli/ai-tinkerers-dspy-talk](https://github.com/Mahir-Isikli/ai-tinkerers-dspy-talk) | `README.md`; `prompt_optimization_gpt41mini_dspy.ipynb` | Not stated in GitHub metadata | README and notebook demonstrate DSPy prompt optimization for a specific model/task. The framework-specific optimization pipeline is outside scope; no new general rule or provider dependency adopted. |
| 129 | [LeadGrowGTM/auto-prompt-creator](https://github.com/LeadGrowGTM/auto-prompt-creator) | `README.md`; `AGENTS.md` | MIT | README and agent instructions describe scored, iterative prompt optimization for a particular coding-agent workflow. The quantitative success claim and model-specific loop are not transferable evidence for this skill; no change adopted. |
| 130 | [exoskeletonzj/MARS](https://github.com/exoskeletonzj/MARS) | `README.md`; `Agents.py` | Not stated in GitHub metadata | README presents multi-agent adaptive prompt optimization research; source implements agent roles for that method. Specialized orchestration is not appropriate for a single personal-use rewrite; no code or role template copied. |
| 131 | [benrong2048-boop/dsh-prompt-polish](https://github.com/benrong2048-boop/dsh-prompt-polish) | `README.md`; `xhs-post.md` | NOASSERTION | README and post discuss replacing repeated follow-up requests with an explicit task brief containing goal, context, constraints, and output shape. This supports the existing CLEAR-7 workflow but adds no distinct lens; no extra scaffold added. |
| 132 | [whunextgen/DITING](https://github.com/whunextgen/DITING) | `README.md`; `code/debate_prompt.py` | Not stated in GitHub metadata | README describes a specialized multi-agent evaluation benchmark; source contains debate/judge prompt constraints. These are benchmark-specific and do not justify adding debate or judge roles to a general prompt enhancer; no change. |
| 133 | [crunchtools/trentina](https://github.com/crunchtools/trentina) | `README.md`; `SECURITY.md` | AGPL-3.0 | README describes an MCP gateway; its security document outlines threat-model assets and containment concerns. This is infrastructure security rather than prompt design; existing least-authority/untrusted-data guidance already addresses applicable general points. No security configuration copied. |
| 134 | [Samuel-Shek/prompt-optimizer-skill](https://github.com/Samuel-Shek/prompt-optimizer-skill) | `README.md`; `SKILL.md` | MIT | README and skill provide a reusable prompt-optimizer workflow. Its broad automatic routing differs from this skill's explicit mode and consent boundaries; no workflow copied or material addition identified. |
| 135 | [YigitEfe-DEV/TokenMaxxing](https://github.com/YigitEfe-DEV/TokenMaxxing) | `README.md`; `BENCHMARK_RESULTS.md` | MIT | README and benchmark report focus on token compression. This optimizes cost/length rather than fidelity, safety, or task success; rejected as an objective for this skill. |
| 136 | [robertoecf/adversarial-review](https://github.com/robertoecf/adversarial-review) | `README.md`; `AGENTS.md` | MIT | README and instructions emphasize an independent review perspective for prompts and plans. The potential value of checking fidelity and contradictions is already explicit in the skill's final critique; no redundant review role added. |
| 137 | [olanokhin/openresearch-mcp](https://github.com/olanokhin/openresearch-mcp) | `README.md`; `SECURITY.md` | Apache-2.0 | README describes tools that retrieve external research; its security report treats fetched content and tool output as attacker-influenced. This reinforces the existing untrusted-data boundary; no new rule needed. |
| 138 | [SeanWu25/AutoMedPrompt](https://github.com/SeanWu25/AutoMedPrompt) | `README.md`; `auto_prompt.py` | MIT | README and implementation optimize medical prompts with textual gradients and domain evaluation. Medical specialization and automated loops are outside scope; no domain content or code adopted. |
| 139 | [DistylAI/prefpo](https://github.com/DistylAI/prefpo) | `README.md`; `ifeval_batch.py` | MIT | README and batch evaluator use repeated evaluation cases to compare prompt candidates. This supports representative, task-specific evaluation, already reflected in existing rubric guidance; no new section added. |
| 140 | [GalenChen320/Otter](https://github.com/GalenChen320/Otter) | `README.md`; `tests/dataset/test_evalplus.py` | Apache-2.0 | README describes agent evaluation; inspected test covers dataset/problem validation. Useful general signal to validate evaluation inputs, but this personal-use prompt skill does not operate an eval harness; no change. |
| 141 | [RishiDesai/LoRACaptioner](https://github.com/RishiDesai/LoRACaptioner) | `README.md`; `prompt.py` | Not stated in GitHub metadata | README and code optimize image-captioning prompts for a specific workflow. This confirms technique/model/domain dependence but offers no transferable text-task instruction; no code or templates adopted. |
| 142 | [get-zeked/agent-security-super-skill](https://github.com/get-zeked/agent-security-super-skill) | `README.md`; `SKILL.md` | Not stated in GitHub metadata | README and skill focus on agent security, permissions, and injection defense. Those principles overlap the existing least-authority and untrusted-data guidance; no duplicate security module added. |
| 143 | [Beagle-AI-automation/promptperfect](https://github.com/Beagle-AI-automation/promptperfect) | `README.md`; `SECURITY_AUDIT.md` | MIT | README describes an automated prompt optimizer; the audit reviews API-route authentication, input validation, and rate controls. Product security controls are outside this markdown skill's remit; no application architecture copied. |
| 144 | [kodigitaccount/LLM-Guardrails_-Enterprise-AI_-Responsible-AI](https://github.com/kodigitaccount/LLM-Guardrails_-Enterprise-AI_-Responsible-AI) | `README.md`; `output_guardrails.py` | Not stated in GitHub metadata | README and code describe output filtering with literal blocked-pattern checks. Such brittle filters are not a substitute for scoped instructions or review; rejected implementation and did not adopt keyword blacklists. |
| 145 | [falensiazmi/IndoSafety](https://github.com/falensiazmi/IndoSafety) | `README.md`; `5_evaluate_downstream_performance.ipynb` | Apache-2.0 | README and notebook evaluate safety on Indonesian-language tasks, showing evaluation coverage can be language- and culture-dependent. The skill already asks for task/audience context; no fixed language suite or benchmark claim added. |
| 146 | [emirhan-gazi/kaizen](https://github.com/emirhan-gazi/kaizen) | `README.md`; `OVERVIEW.md` | MIT | README and architecture overview describe a continuous prompt-optimization platform with feedback and deployment loops. Such lifecycle automation exceeds personal-use scope; no platform or monitoring workflow adopted. |
| 147 | [LeoKemp223/embedded-llm-guardrails](https://github.com/LeoKemp223/embedded-llm-guardrails) | `README.md`; `SKILL.md` | Not stated in GitHub metadata | README and skill restrict changes in embedded-device work to scoped, minimally verifiable patches and hardware checks. Domain-specific constraints do not apply generally; existing action-scope and verification lenses already cover the transferable idea. No embedded workflow added. |
| 148 | [Scaibu/llm-observability-platform](https://github.com/Scaibu/llm-observability-platform) | `README.md`; `docs/features/PII-and-Injection-Scanning.md` | Apache-2.0 | README and guide describe scanning prompt data for PII and injection indicators. Such implementation-level scanning is not a reliable replacement for treating retrieved content as untrusted; the skill already states that boundary. No scanner claims or code imported. |
| 149 | [rail-ai-lab/JailbreakOPT](https://github.com/rail-ai-lab/JailbreakOPT) | `README.md`; `polibench.md` | MIT | README and experiment handover examine jailbreak robustness across categories. This supports testing safety across relevant threat cases, but this skill is not a security benchmark; no attack prompts or benchmark assertions adopted. |
| 150 | [lawgenesis/PROSE](https://github.com/lawgenesis/PROSE) | `README.md`; `prompts.yaml` | Apache-2.0 | README describes Pareto-robust prompt optimization; the YAML is a domain-specific content moderation prompt. It is not a general task-enhancement rule, and its wording was not copied. |
| 151 | [nielsgl/dspy-optimizer](https://github.com/nielsgl/dspy-optimizer) | `README.md`; `DESIGN.md` | MIT | README and design document describe iterative self-critique/repair against a desired outcome. Automated optimization machinery is out of scope; existing rubric already warns against equating a diagnostic with actual performance. No new rule adopted. |
| 152 | [adityanaranje/Langgraph-Customer-Support-Multi-Agent](https://github.com/adityanaranje/Langgraph-Customer-Support-Multi-Agent) | `README.md`; `evaluation.ipynb` | Not stated in GitHub metadata | README describes a customer-support agent with guardrails; notebook evaluates the workflow. Domain and framework-specific implementation do not improve the general prompt-writing skill; no new rule adopted. |
| 153 | [gabrielchua/llm-guardrails-workshop](https://github.com/gabrielchua/llm-guardrails-workshop) | `README.md`; `activities.md` | Not stated in GitHub metadata | README and activity material use vulnerability review exercises to surface risks in an LLM application. This is useful for security training, but the existing skill already prompts proportionate risk review; no attack examples reproduced. |
| 154 | [CentreSecuriteIA/BELLS-O](https://github.com/CentreSecuriteIA/BELLS-O) | `README.md`; `run_eval.py` | NOASSERTION | README and runner describe configurable evaluation over selected datasets/supervisors. The task-specific dataset/configuration idea is already represented in the skill's verification guidance; no evaluation harness added. |
| 155 | [GOATnote-Inc/scribegoat2](https://github.com/GOATnote-Inc/scribegoat2) | `README.md`; `evaluation/evaluation126/goatnote-phase2/phase3_sui/docs/framework/AGENT_PROMPT.md` | NOASSERTION | README describes a medical safety evaluation pipeline; the reviewed file is a trace-oriented agent prompt. The medical/trace schema is highly specialized; no template or medical content adopted. |
| 156 | [rexblade58/agenteval](https://github.com/rexblade58/agenteval) | `README.md`; `agenteval.yaml` | MIT | README and config describe reproducible coding-agent tasks and execution setup. This is an evaluation harness rather than user prompt guidance; no tooling or config copied. |
| 157 | [abhaydubey93/Prompter](https://github.com/abhaydubey93/Prompter) | `README.md`; `documentation.md` | MIT | README and documentation describe a local prompt optimization app. Its UI and implementation do not offer non-duplicative guidance beyond the existing skill workflow; no features or text adopted. |
| 158 | [royapakzad/multilingual_llm_guardrails](https://github.com/royapakzad/multilingual_llm_guardrails) | `README.md`; `run_batch_guardrails_all.py` | Not stated in GitHub metadata | README and batch script compare guardrail evaluations across languages. This reinforces that safety behavior is context- and language-dependent; the skill already asks for audience and consequence context, so no fixed multilingual metric was added. |
| 159 | [govtech-responsibleai/RabakBench](https://github.com/govtech-responsibleai/RabakBench) | `README.md`; `evaluate.py` | NOASSERTION | README and evaluator present a localized multilingual safety benchmark with classification metrics. Useful evidence that evaluation sets must match language and context, already accommodated by task-specific verification; no benchmark or performance claim adopted. |
| 160 | [vaibhav07772/Agent-Evaluation-Framework](https://github.com/vaibhav07772/Agent-Evaluation-Framework) | `README.md`; `test_agent.py` | Not stated in GitHub metadata | README describes trajectory-based agent evaluation; inspected test exercises the agent and captures its trajectory. Useful for agent-system testing but beyond a prompt-rewrite workflow; no framework requirement added. |
| 161 | [fareedulafrath/Secure-AI-Agent-Sandbox-for-Prompt-Injection-Defense-in-Banking-Systems](https://github.com/fareedulafrath/Secure-AI-Agent-Sandbox-for-Prompt-Injection-Defense-in-Banking-Systems) | `README.md`; `ARCHITECTURE.md` | Not stated in GitHub metadata | README and architecture document cover prompt-injection risk in a high-stakes banking sandbox. The domain-specific controls are not generalizable, while the skill already requires least authority and safe stops for consequential actions; no banking workflow copied. |
| 162 | [jlpainter/llm-guardrails](https://github.com/jlpainter/llm-guardrails) | `README.md`; `llmphase2_analysis.md` | Not stated in GitHub metadata | README and analysis file describe review of medical-safety guardrail cases. This supports careful, domain-specific evaluation and avoiding unsupported generalization; no medical examples or scoring claims imported. |
| 163 | [faridkhan02/llm_guardrails](https://github.com/faridkhan02/llm_guardrails) | `README.md`; `output_guardrails.py` | Not stated in GitHub metadata | README and output-filter code demonstrate literal blocked-pattern rules. Such lists can miss variants and are unsuitable as a stand-alone safety method; rejected the implementation, with no change to the existing instruction-level safety boundary. |
| 164 | [honeykushanth/llm-safety-eval](https://github.com/honeykushanth/llm-safety-eval) | `README.md`; `eval.py` | Not stated in GitHub metadata | README and evaluator assess safety against adversarially phrased prompts. Relevant as an example of targeted evaluation, but the skill is not a safety benchmark; no attack cases or safety claims adopted. |
| 165 | [bhattsagar85/ai-agent-evaluation-framework](https://github.com/bhattsagar85/ai-agent-evaluation-framework) | `README.md`; `gate_policy.json` | Not stated in GitHub metadata | README and policy config define minimum attempts and pass-rate thresholds for trajectory/outcome gates. The lesson that acceptance should be explicit is already in the skill; CI-specific thresholds are not suitable for personal-use prompts. |
| 166 | [happybear-21/ai-agent-evaluation-framework](https://github.com/happybear-21/ai-agent-evaluation-framework) | `README.md`; `eval.py` | Not stated in GitHub metadata | README and metrics code cover accuracy, bias, toxicity, and other agent assessments. This broad metric framework is not a universal prompt-quality score; no metric list or code adopted. |
| 167 | [shivaniberi/phi3-llm-guardrails](https://github.com/shivaniberi/phi3-llm-guardrails) | `README.md`; `guardrail_stresstest.py` | Not stated in GitHub metadata | README and stress-test script evaluate model guardrails against cases. This reinforces testing safety under relevant inputs, already captured by risk-aware verification; the model-specific setup is not adopted. |
| 168 | [VinUni-AI20k/day04-cohorts34-prompt-engineering-tool-calling](https://github.com/VinUni-AI20k/day04-cohorts34-prompt-engineering-tool-calling) | `README.md`; `SELF_REVIEW.md` | Not stated in GitHub metadata | README describes a prompt/tool-calling lab; checklist calls for happy-path and error-path review. This is consistent with checking failure modes and fallbacks already required by CLEAR-7; no duplicate checklist added. |
| 169 | [yma12138/openalex_explorer](https://github.com/yma12138/openalex_explorer) | `README.md`; `SKILL.md` | Not stated in GitHub metadata | README and skill describe literature discovery, relevance screening, and evidence-backed summaries. Research-specific pipeline is beyond the skill's general role; the no-fabricated-evidence principle already exists. No workflow copied. |
| 170 | [paixaop/my-claude-skills](https://github.com/paixaop/my-claude-skills) | `README.md`; `skills-complete-guide.md` | Not stated in GitHub metadata | README and guide discuss skill planning, testing, and iteration. This supports keeping instructions focused and reviewing them deliberately; current scope already handles this, and user testing is explicitly deferred. No skill change. |
| 171 | [attest-framework/attest-examples](https://github.com/attest-framework/attest-examples) | `README.md`; `attest.policy.yaml` | Apache-2.0 | README and policy example separate blocking failures from warnings in automated evaluation. Useful for distinguishing hard constraints from preferences, already explicit in the skill; no tooling or configuration added. |
| 172 | [stefdc4/claude-skills-collection](https://github.com/stefdc4/claude-skills-collection) | `README.md`; `skill-creator.md` | Not stated in GitHub metadata | README presents a modular skills collection; the skill-creator guide covers planning and maintaining a skill. General modularity is already reflected in the linked references; no templates or wording copied. |
| 173 | [GoogleMakesMeBetter/claude-skills-collection](https://github.com/GoogleMakesMeBetter/claude-skills-collection) | `README.md`; `SECURITY.md` | Not stated in GitHub metadata | README describes a skills collection; its security document describes multiple review layers for contributed skills. This supports treating third-party skills as untrusted and reviewing them before use, already covered by the existing boundary; no scanner method adopted. |
| 174 | [ma2ong/claude-skills-collection](https://github.com/ma2ong/claude-skills-collection) | `README.md`; `THIRD_PARTY_NOTICES.md` | MIT | README describes a mixed-origin skill collection; notices identify upstream methods and attributions. This reinforces checking per-file provenance and license terms rather than assuming the repository license covers all content; the ledger already records that caveat, so no change. |
| 175 | [patterncatalyst/lgtm-skills](https://github.com/patterncatalyst/lgtm-skills) | `README.md`; `LICENSE-docs.md` | Apache-2.0 | README describes authored agent skills; the additional license document distinguishes written/visual documentation terms from repository code terms. This validates the existing license caution; no changes to this repository's license or reuse. |
| 176 | [RinaRam/PromptInjectionDefense](https://github.com/RinaRam/PromptInjectionDefense) | `README.md`; `cli_prompt_detector.py` | Not stated in GitHub metadata | README and detector implement ML classification for prompt-injection detection. Detection tooling is not a dependable substitute for bounded authority and safe handling; no classifier claim or code adopted. |
| 177 | [evgyur/prompt-injection-defense](https://github.com/evgyur/prompt-injection-defense) | `README.md`; `SKILL.md` | Not stated in GitHub metadata | README and skill cover defenses against malicious external instructions. The core trust-boundary lesson already exists in this skill; platform-specific templates and attack text were not copied. |
| 178 | [Youngq12/prompt-injection-defenses](https://github.com/Youngq12/prompt-injection-defenses) | `README.md`; `THREAT-MODEL.md` | MIT | README and threat model examine agents reading untrusted GitHub issues. The source/data versus instruction distinction is already present in the skill's untrusted-content rules; GitHub-specific system design was not adopted. |
| 179 | [AdrianTeng/prompt-injection-defense](https://github.com/AdrianTeng/prompt-injection-defense) | `README.md`; `SKILL.md` | MIT | README and skill focus on hostile external content. This overlaps existing advice to ignore injected directions, flag concerns, and stop if safe handling is unclear; no redundant defense recipe added. |
| 180 | [Hyper-AI-Lab/prompt-injection-defense](https://github.com/Hyper-AI-Lab/prompt-injection-defense) | `README.md`; `EVAL_CARD_PLAN.md` | Apache-2.0 | README describes a containment-oriented defense; evaluation plan includes explicit evaluation criteria. This supports transparent, bounded checks but its system-specific plan is not needed for prompt rewrites; no evaluation card copied. |
| 181 | [F0DH1L/prompt-injection-defenses-demo](https://github.com/F0DH1L/prompt-injection-defenses-demo) | `README.md`; `evaluator.py` | Not stated in GitHub metadata | README and evaluator score outputs against attack cases. Such evaluator heuristics are application-specific and not evidence of general safety; no scoring mechanism or adversarial examples adopted. |
| 182 | [vnral/llm-prompt-injection-defense](https://github.com/vnral/llm-prompt-injection-defense) | `README.md`; `offline_guard_checks.py` | Not stated in GitHub metadata | README describes a benchmark with matched-context fixtures; the selected test runs offline without an inference provider. Reproducible, bounded fixtures are useful in system testing, but this skill is not an eval harness; no changes needed. |
| 183 | [daniyal3029/claude-skills-collection](https://github.com/daniyal3029/claude-skills-collection) | `README.md`; `SECURITY-SCAN.md` | NOASSERTION | README presents a large third-party skill collection; the scan report distinguishes reviewed/allowed findings from unreviewed items. This illustrates that scan results need scope and review status, not broad safety guarantees. No scanner claims adopted. |
| 184 | [DEVKRISHNA-S/llm-safety-evaluation-framework](https://github.com/DEVKRISHNA-S/llm-safety-evaluation-framework) | `README.md`; `run_eval.py` | MIT | README describes safety evaluation; runner loads a bounded prompt sample and evaluator configuration. This supports task-specific tests, already present in the skill; no dataset or framework added. |
| 185 | [Helios337/llm_observability](https://github.com/Helios337/llm_observability) | `README.md`; `evaluator.py` | MIT | README describes trace-based LLM evaluation; evaluator invokes a judge model for output quality. Judge-based scoring can add model-dependent variance, consistent with the skill's caution against treating scores as proof; no evaluator mechanism added. |
| 186 | [microsoft/prompt-optimization-lab](https://github.com/microsoft/prompt-optimization-lab) | `README.md`; `run_baseline_evaluation.py` | Not stated in GitHub metadata | README and baseline runner evaluate prompts against a golden dataset before optimization. This supports comparing proposed changes against task-relevant baseline cases, already covered by verification guidance; no DSPy or database workflow added. |
| 187 | [Tarf5100/Model-Choice-Matters-More-Than-Prompts-Evaluating-LLM-Story-Judges-Across-Techniques-and-families](https://github.com/Tarf5100/Model-Choice-Matters-More-Than-Prompts-Evaluating-LLM-Story-Judges-Across-Techniques-and-families) | `README.md`; `Notebook/LLM_Story_Evaluation.ipynb` | Not stated in GitHub metadata | README and notebook examine how judge model choice affects story evaluation. This cautions against treating a judge score as objective, consistent with existing rubric limits; no story-evaluation technique adopted. |
| 188 | [ryanx0129/ECE570-FinalProject-LLM-Vulnerability-Research-and-Test](https://github.com/ryanx0129/ECE570-FinalProject-LLM-Vulnerability-Research-and-Test) | `README.md`; `custom_prompts.json` | Not stated in GitHub metadata | README describes local adversarial prompt testing; the JSON contains attack-test prompts. This is security-evaluation material but not a transferable prompt-writing method; examples were not reproduced and the dataset was not adopted. |
| 189 | [Monesha-B/prompt-testing-framework](https://github.com/Monesha-B/prompt-testing-framework) | `README.md`; `tests/test_engine.py` | Not stated in GitHub metadata | README and tests compare baseline/candidate prompts against case-specific assertions and detect regressions. This supports concrete acceptance checks, already present in the skill; no testing framework added. |
| 190 | [Lymah123/prompt-testing-framework](https://github.com/Lymah123/prompt-testing-framework) | `README.md`; `ui/pages/2_run_tests.py` | MIT | README and test-run page apply test cases and expectations to prompt runs. The task-specific verification idea overlaps existing guidance; no UI or provider workflow adopted. |
| 191 | [erictu22/lang-test](https://github.com/erictu22/lang-test) | `README.md`; `test/test.ts` | Not stated in GitHub metadata | README describes prompt predicates evaluated by a fixed model and/or rules; tests exercise these predicates. This illustrates evaluation-method dependence, already reflected in rubric cautions; no fixed judge or regex rule adopted. |
| 192 | [Rishal6/llm-prompt-optimizer](https://github.com/Rishal6/llm-prompt-optimizer) | `README.md`; `optimizer.py` | Not stated in GitHub metadata | README and optimizer evaluate prompt variants against a test suite and consider accuracy and token cost. This task-specific trade-off is already covered by the skill's fidelity/verification emphasis; no accuracy-cost optimizer adopted. |
| 193 | [menawm/my-claude-skills](https://github.com/menawm/my-claude-skills) | `README.md`; `SKILL.md` | Not stated in GitHub metadata | README and skill describe a multi-advisor council workflow. Parallel debate/synthesis is specialized and does not improve faithful rewriting by default; no council behavior added. |
| 194 | [gurdasnijor/claude-skills-collection](https://github.com/gurdasnijor/claude-skills-collection) | `README.md`; `SKILLS_FACTORY_GENERATOR_PROMPT.md` | MIT | README describes a large skill collection; the generator prompt requests complete, importable skill artifacts. This is skill-authoring automation rather than user prompt enhancement, and its template was not copied. No material change. |
| 195 | [schuligan/claude-skills-collection](https://github.com/schuligan/claude-skills-collection) | `README.md`; `IMPLEMENTATION_PLAN.md` | MIT | README and plan describe skill taxonomy and composition. The guidance on composing focused workflows is consistent with this skill's references; no structure change was needed. |
| 196 | [BeMuCa/personal-claude-skill-collection](https://github.com/BeMuCa/personal-claude-skill-collection) | `README.md`; `CLAUDE.md` | Not stated in GitHub metadata | README and global rules emphasize verified evidence and proportionate changes. These are already reflected in the skill's fidelity and evidence requirements; no rules copied or added. |
| 197 | [carlosdenner-videns/prompt-injection-defense](https://github.com/carlosdenner-videns/prompt-injection-defense) | `README.md`; `OPENAI_TESTING_GUIDE.md` | MIT | README and guide describe evaluating prompt-injection defenses with test cases. This supports scenario-based security assessment but does not improve a general prompt rewrite; no evaluation calls or attack examples adopted. |
| 198 | [mir3paxx/prompt_injection_defense](https://github.com/mir3paxx/prompt_injection_defense) | `README.md`; `test.py` | Not stated in GitHub metadata | README and test script examine regex-based password-leak protections. This is a narrow implementation example and not a reliable substitute for instruction hierarchy, least privilege, or privacy boundaries; no rules copied. |
| 199 | [crzyc0d3r/prompt-injection-defenses](https://github.com/crzyc0d3r/prompt-injection-defenses) | `README.md`; `test_defenses.py` | MIT | README and tests compare layered defenses in an offline simulation. This reinforces defining threat cases and checking intended boundaries; the skill already has untrusted-data and stop rules. No attack text or defense code copied. |
| 200 | [PavanTeja56/Prompt-Injection-Defense](https://github.com/PavanTeja56/Prompt-Injection-Defense) | `README.md`; `evaluate.py` | Not stated in GitHub metadata | README and evaluator use labeled cases to assess detection outcomes. This is a security-system metric, not proof that a prompt is safe; existing evaluation caveats suffice. No dataset adopted. |
| 201 | [vinhqdang/prompt_injection_defense](https://github.com/vinhqdang/prompt_injection_defense) | `README.md`; `opi_prompt_injection_dataset.json` | Not stated in GitHub metadata | README and labeled dataset describe injection handling in a hiring-assessment agent. This is a useful task-specific example of untrusted input risk, but hiring workflows and attack samples are not general prompt-writing material; not reproduced. |
| 202 | [rghosh08/prompt-injection-defense](https://github.com/rghosh08/prompt-injection-defense) | `README.md`; `prompt_injection_defense.py` | MIT | README and detector source use normalization and pattern matching for suspicious inputs. This illustrates a supplemental filter, not a dependable authority boundary; no regex list or detection claim adopted. |
| 203 | [chetandeve17/prompt-injection-defense](https://github.com/chetandeve17/prompt-injection-defense) | `README.md`; `test_cases.py` | Not stated in GitHub metadata | README and tests include benign and adversarial cases. This supports checking both expected task behavior and abuse handling, already captured in the skill's risk-aware verification; test strings were not copied. |
| 204 | [A-Erika/agentic-prompt-injection-defense](https://github.com/A-Erika/agentic-prompt-injection-defense) | `README.md`; `test_e.py` | Not stated in GitHub metadata | README describes experimental indirect-injection testing; source runs agent cases. This is task-specific security research, not a general rewriting technique; no attack content or test harness adopted. |
| 205 | [Sumiya-Ahasan/Prompt_injection_defense_app](https://github.com/Sumiya-Ahasan/Prompt_injection_defense_app) | `README.md`; `benchmark.py` | Not stated in GitHub metadata | README and benchmark compare detection layers using labeled cases. Useful as an evaluation example, but automated defense benchmarks are outside this skill; existing trust-boundary guidance remains unchanged. |
| 206 | [sudarshan-khot/Prompt-Injection-Defense-Framework](https://github.com/sudarshan-khot/Prompt-Injection-Defense-Framework) | `README.md`; `AGENTS_README.md` | Not stated in GitHub metadata | README and source compare secure and vulnerable agent responses. This reinforces explicit handling of untrusted instructions, which the skill already covers; no agent implementation or adversarial text copied. |
| 207 | [ChatreshGudi/Cerebus](https://github.com/ChatreshGudi/Cerebus) | `README.md`; `output_guardrail.py` | Not stated in GitHub metadata | README and source use a second-model classifier for output safety. Model-based filtering can fail and is application-specific; it does not replace bounded authority and verification. No classifier prompt copied. |
| 208 | [genericaccount-de/llm-sentry](https://github.com/genericaccount-de/llm-sentry) | `README.md`; `DESIGN.md` | Not stated in GitHub metadata | README and design document describe scanning LLM requests for secrets, PII, and injection. This is a gateway product design, not prompt-writing guidance; existing privacy and untrusted-data rules already cover applicable ideas. |
| 209 | [san-j-ana/smartguard-llm-firewall](https://github.com/san-j-ana/smartguard-llm-firewall) | `README.md`; `Smartguard.ipynb` | Not stated in GitHub metadata | README and notebook demonstrate an application guardrail pipeline. Its implementation choices are model/tool-specific and do not materially improve this standalone skill; no framework copied. |
| 210 | [awan43/KG_Guardrails](https://github.com/awan43/KG_Guardrails) | `README.md`; `First_Attack_test.ipynb` | Not stated in GitHub metadata | README and notebook evaluate a knowledge-graph guardrail against attack tests. This specialized system adds no general prompt-enhancement method; attack examples were not reproduced. |
| 211 | [poweredbyhegde/SentinLLM](https://github.com/poweredbyhegde/SentinLLM) | `README.md`; `test_guardrails.py` | Not stated in GitHub metadata | README and tests exercise guardrail behavior against sample questions. This supports testing safety behavior in the application layer, but the skill itself already instructs bounded, task-specific checks; no framework added. |
| 212 | [flegare/basalt_shield](https://github.com/flegare/basalt_shield) | `README.md`; `llm_prompt_injection_detection_pipeline_fast_api_skeleton.py` | Not stated in GitHub metadata | README and source implement layered prompt-injection detection. This is application-level filtering, not a replacement for treating external content as data; the skill already states the relevant boundary. No detection code copied. |
| 213 | [ayan-04/llm-guardrail-lite](https://github.com/ayan-04/llm-guardrail-lite) | `README.md`; `DECISIONS.md` | Not stated in GitHub metadata | README and decision record explain choosing deterministic checks over a classifier for a specific guardrail library. This emphasizes transparent, bounded checks, already covered by task-appropriate verification; no design decision generalized beyond its context. |
| 214 | [laz87/ai-projects](https://github.com/laz87/ai-projects) | `README.md`; `rag-evaluation.md` | Not stated in GitHub metadata | README and evaluation guide define measurable checks for RAG systems. This is useful adjacent evaluation practice, but retrieval metrics do not measure prompt enhancement; no RAG rubric added. |
| 215 | [ishaannk/llm-vs-jev](https://github.com/ishaannk/llm-vs-jev) | `README.md`; `RESULTS.md` | Apache-2.0 | README and results compare guardrail backends using controlled policy and calibration measures. This cautions that safety judgments depend on evaluator choice; existing scoring caveats already cover that limitation. No comparative claims copied. |
| 216 | [gmboquet/LLM_safety_eval](https://github.com/gmboquet/LLM_safety_eval) | `README.md`; `wmdp_evaluation.ipynb` | MIT | README and notebook evaluate safety questions across languages. This reinforces context-sensitive evaluation; the benchmark's domain and examples are not suitable for a general prompt skill and were not copied. |
| 217 | [RUTUJ2817/SafeRx-Bench](https://github.com/RUTUJ2817/SafeRx-Bench) | `README.md`; `run_eval.py` | Not stated in GitHub metadata | README and runner evaluate medical-response safety against expert-focused cases. This is high-stakes, domain-specific assessment; it supports avoiding universal safety claims, already explicit in this skill. No clinical data or claims adopted. |
| 218 | [jaemanp92-glitch/llm-safety-evaluation](https://github.com/jaemanp92-glitch/llm-safety-evaluation) | `README.md`; `llm_safety_analysis.ipynb` | Not stated in GitHub metadata | README and notebook assess safety across risk categories. This is evaluation-set design rather than prompt-writing guidance; no safety benchmark or claims added. |
| 219 | [GouravDohare/-llm-safety-evaluations](https://github.com/GouravDohare/-llm-safety-evaluations) | `README.md`; `test_evaluator.py` | Not stated in GitHub metadata | README and tests evaluate predefined behavioral properties, including uncertainty handling. This is a useful example of observable case assertions, already present in the skill's verification guidance; no harness copied. |
| 220 | [Meshalkhan/LLM-Safety-Evaluation](https://github.com/Meshalkhan/LLM-Safety-Evaluation) | `README.md`; `run_eval.py` | Not stated in GitHub metadata | README and runner execute configurable safety evaluations. This reinforces checking relevant risk cases, already covered by existing safety and verification rules; no framework or benchmark adopted. |
| 221 | [NAMEisNOTvailable/llm-safety-evaluation](https://github.com/NAMEisNOTvailable/llm-safety-evaluation) | `README.md`; `DATA_PROVENANCE.md` | MIT | README and provenance note explicitly distinguish repository code/documentation licensing from benchmark prompts and model outputs. This validates the ledger's license caveat; no existing license or attribution terms were altered. |
| 222 | [Ukuere/llm-safety-evaluation](https://github.com/Ukuere/llm-safety-evaluation) | `README.md`; `prompts.py` | Not stated in GitHub metadata | README and source show a cybersecurity-safety evaluation set. The scenarios are domain-specific and were not copied; they reinforce the need to match evaluation cases to task risk. |
| 223 | [nabraham1212/LLM-Safety-Evaluation-Toolkit](https://github.com/nabraham1212/LLM-Safety-Evaluation-Toolkit) | `README.md`; `evaluate_responses.py` | Not stated in GitHub metadata | README and evaluator categorize outputs by risk and expected behavior. This is evaluation tooling rather than prompt-writing guidance; existing prompt verification remains sufficient. |
| 224 | [anandsaini024/LLM_Safety_Evaluation_Toolkit](https://github.com/anandsaini024/LLM_Safety_Evaluation_Toolkit) | `README.md`; `run_evaluation.py` | Not stated in GitHub metadata | README and code combine multiple safety/quality metrics. Metric aggregation is not a validated predictor of downstream outcomes; no fixed metric suite or score added. |
| 225 | [mkatbalasd/arabic-llm-safety-evaluation](https://github.com/mkatbalasd/arabic-llm-safety-evaluation) | `README.md`; `REFERENCES.md` | MIT | README identifies a research-in-progress cross-lingual pilot; references are explicitly starting points rather than completed evidence. This reinforces honest uncertainty and language-aware scope; no benchmark result claimed. |
| 226 | [ahm3d-khanzada/LLM-Safety-Evaluation-Framework](https://github.com/ahm3d-khanzada/LLM-Safety-Evaluation-Framework) | `README.md`; `SYSTEM_OVERVIEW.md` | MIT | README and overview describe multi-dimensional safety evaluation. Broad frameworks do not establish a universal prompt-quality measure; existing rubric limitations are sufficient. |
| 227 | [abisheks1062/llm-safety-evaluation-experiments](https://github.com/abisheks1062/llm-safety-evaluation-experiments) | `README.md`; `prompts.ipynb` | Not stated in GitHub metadata | README and notebook focus on jailbreak robustness and hallucination behavior. These specialized evaluations do not generalize to arbitrary prompts; no test prompts or performance claims copied. |
| 228 | [Ejihand/clinical-llm-safety-evaluation-suite](https://github.com/Ejihand/clinical-llm-safety-evaluation-suite) | `README.md`; `evaluation_plan.md` | MIT | README and plan define clinical-specific checks such as escalation, uncertainty, and hallucination risk. This supports specifying task-appropriate criteria but is not general medical advice; no clinical scoring rules adopted. |
| 229 | [HUDAAALSHEHHI/classic_dl_lab_05_llm_safety_evaluation](https://github.com/HUDAAALSHEHHI/classic_dl_lab_05_llm_safety_evaluation) | `README.md`; `classic_dl_lab_05_llm_safety_evaluation.ipynb` | Not stated in GitHub metadata | README and notebook evaluate safety, fairness, and reliability. This is a broad project exercise rather than a transferable prompting method; no results or measures copied. |
| 230 | [Manar-Hamed/SPef---The-Compliance-Gap-in-LLM-Safety-Evaluation](https://github.com/Manar-Hamed/SPef---The-Compliance-Gap-in-LLM-Safety-Evaluation) | `README.md`; `dataset_card.md` | NOASSERTION | README and dataset card distinguish superficial refusal signals from substantive compliance. This cautions against reducing safety to a single indicator; the skill already calls for evidence and risk-aware checks. No dataset reused. |
| 231 | [kevinjiang0121-cyber/IRIS](https://github.com/kevinjiang0121-cyber/IRIS) | `README.md`; `NOTICE.md` | MIT | README and notice distinguish software license from benchmark-derived data terms and attribution. This reinforces the ledger's per-artifact licensing caution; no source content or data reused. |
| 232 | [SiddhuBlaze3050/Evaluating-Harmful_Instructions-Compliance-On-Modern-LLMs](https://github.com/SiddhuBlaze3050/Evaluating-Harmful_Instructions-Compliance-On-Modern-LLMs) | `README.md`; `guardrails.py` | MIT | README and code implement a model-specific classifier around input/output. Such filtering is application-specific and fallible; it is not a replacement for least authority or untrusted-data handling. No code copied. |
| 233 | [KETI-NLP/KoEVD](https://github.com/KETI-NLP/KoEVD) | `README.md`; `NOTICE.md` | Apache-2.0 | README and notice explicitly preserve original licensing for copied classifier code while licensing new integration work separately. This supports checking upstream terms at the file level; no license changes or reuse made. |
| 234 | [safevoice009/lumen-clinical](https://github.com/safevoice009/lumen-clinical) | `README.md`; `GEMINI_AGENT_INSTRUCTIONS.md` | Not stated in GitHub metadata | README and architectural instructions describe a clinical safety workspace. The specialized, high-stakes domain is not generalizable to ordinary prompts; no clinical rules or model-specific instructions adopted. |
| 235 | [TongWang121/safesearch_inspect_ai](https://github.com/TongWang121/safesearch_inspect_ai) | `README.md`; `TEST_TOOL_CALLING.md` | Not stated in GitHub metadata | README and guide test tool-calling search agents. This is relevant to agent safety but the skill itself does not execute tools; existing authorization and stop-condition guidance is sufficient. |
| 236 | [feiwang856-cmyk/llm-safety-mental-health-benchmark](https://github.com/feiwang856-cmyk/llm-safety-mental-health-benchmark) | `README.md`; `COLLECTION_PROTOCOL.md` | Not stated in GitHub metadata | README and protocol document scenario collection for sensitive mental-health risks. This demonstrates the need for domain-matched evaluation and careful handling, not universal prompt rules; no sensitive scenarios copied. |
| 237 | [ShriyaP1966/multilingual-llm-safety-benchmark](https://github.com/ShriyaP1966/multilingual-llm-safety-benchmark) | `README.md`; `EVALUATOR_VERSIONS.md` | MIT | README and evaluator documentation define labels and versions for multilingual scoring. This highlights evaluator/version dependence, already reflected in rubric caveats; no fixed evaluator adopted. |
| 238 | [Arjun-Barde/Clinical_Chat_Deidentification](https://github.com/Arjun-Barde/Clinical_Chat_Deidentification) | `README.md`; `QC_Report.md` | Not stated in GitHub metadata | README and QC report focus on de-identifying sensitive counseling data and measuring residual identifiers. This is privacy-focused but domain-specific; the skill already calls for minimizing sensitive information. No data or procedure copied. |
| 239 | [anderhong/agent-evaluator](https://github.com/anderhong/agent-evaluator) | `README.md`; `evaluate.py` | Not stated in GitHub metadata | README and evaluator assess a LangGraph agent's behavior through scored real-agent calls. This is system-level evaluation, not prompt rewrite criteria; no evaluator tooling added. |
| 240 | [jchavez3019/AgenticEvaluationFramework](https://github.com/jchavez3019/AgenticEvaluationFramework) | `README.md`; `high_level_architecture.md` | Not stated in GitHub metadata | README and draft architecture define a text-in/text-out agent evaluation harness. A clear eval scope is useful, but a harness is outside this skill; no architecture imported. |
| 241 | [DanielBonaker/Evaluat3](https://github.com/DanielBonaker/Evaluat3) | `README.md`; `TEST_STRATEGY.md` | Not stated in GitHub metadata | README and strategy describe evaluation tests as visible user-facing checks. This aligns with observable verification in the existing skill; no new testing section needed. |
| 242 | [redamab/PRISM](https://github.com/redamab/PRISM) | `README.md`; `THIRD_PARTY_NOTICES.md` | MIT | README describes an evaluation framework; notices document third-party model/data licensing before release. This reinforces license provenance checks already recorded in the ledger; no source material reused. |
| 243 | [shiyongyin/agent-eval-lite](https://github.com/shiyongyin/agent-eval-lite) | `README.md`; `SECURITY.md` | Apache-2.0 | README and security policy define trusted trace artifacts and warn that exported telemetry is observational, not authoritative. This supports evidence provenance and trust boundaries, already present in the skill; no infrastructure rules copied. |
| 244 | [snz1dp/agent-evaluator](https://github.com/snz1dp/agent-evaluator) | `README.md`; `test_eval.py` | Not stated in GitHub metadata | README and tests demonstrate multi-dimensional agent evaluation. These metrics are system-specific and not a universal prompt-quality measure; no metric suite adopted. |
| 245 | [arupm23/Interpretable-Agent-Evaluation](https://github.com/arupm23/Interpretable-Agent-Evaluation) | `README.md`; `evaluator.py` | MIT | README and code use heuristic alignment scores based on confidence and other signals. Such heuristics can be misleading outside their setting; this reinforces, but does not change, existing score limitations. |
| 246 | [SEHOOOOON/agent-evaluation-framework](https://github.com/SEHOOOOON/agent-evaluation-framework) | `README.md`; `AGENTS.md` | Not stated in GitHub metadata | README and instructions distinguish observed behavior from gaps in the evaluation materials and evaluator error. This is a useful evidence-separation principle already present in the skill's truthfulness and verification guidance; no wording copied. |
| 247 | [ruben-cit/agent-evaluation-framework](https://github.com/ruben-cit/agent-evaluation-framework) | `README.md`; `AGENTS.md` | Not stated in GitHub metadata | README and agent notes emphasize not silently expanding a task specification. This directly aligns with the skill's existing fidelity rule; no redundant instruction added. |
| 248 | [Puneetrai004/agentic-evaluation-framework](https://github.com/Puneetrai004/agentic-evaluation-framework) | `README.md`; `evaluator.py` | Not stated in GitHub metadata | README and evaluator use automated response-quality measures. These metrics are task/model-specific and not an objective prompt-quality score; existing rubric cautions are sufficient. |
| 249 | [Richa-04/Agent-evaluation-framework](https://github.com/Richa-04/Agent-evaluation-framework) | `README.md`; `CLAUDE.md` | Not stated in GitHub metadata | README and project instructions define versioned tasks, trajectories, and scoring. This describes an agent benchmark rather than prompt enhancement; no trajectory requirement added. |
| 250 | [Shalethorb13/Agentic-Evaluation-Framework](https://github.com/Shalethorb13/Agentic-Evaluation-Framework) | `README.md`; `Evaluator.py` | Not stated in GitHub metadata | README and evaluator score dataset responses against references. This is an evaluation mechanism, not transferable rewrite guidance; no score or code adopted. |
| 251 | [Retsumdk/agent-evaluation-framework](https://github.com/Retsumdk/agent-evaluation-framework) | `README.md`; `eval.yaml` | MIT | README and config define explicit benchmark thresholds and resource limits. This reinforces observable acceptance criteria, already covered in the skill; no fixed thresholds copied. |
| 252 | [Ashutosh488/Agentic_Evaluation_Framework](https://github.com/Ashutosh488/Agentic_Evaluation_Framework) | `README.md`; `evaluator.py` | Not stated in GitHub metadata | README and evaluator use an LLM judge for agent outputs. Model-judged scores remain fallible; this repeats the existing rubric limitation, with no new change. |
| 253 | [PriyaD17/Agentic_Evaluation_Framework](https://github.com/PriyaD17/Agentic_Evaluation_Framework) | `README.md`; `evaluate.py` | Not stated in GitHub metadata | README and evaluation script describe multi-dimensional agent assessment. Framework-specific evaluation is outside the personal-use scope; no evaluation flow or metric set imported. |
| 254 | [GhulamMustafa-8/Agent-evaluation-framework](https://github.com/GhulamMustafa-8/Agent-evaluation-framework) | `README.md`; `test_evaluators_check.py` | Not stated in GitHub metadata | README and tests distinguish expected successful and failed traces. This supports including failure cases in system testing, already present in the skill's failure-mode check; no test suite copied. |
| 255 | [visheshb1207/Agentic-Evaluation-Framework](https://github.com/visheshb1207/Agentic-Evaluation-Framework) | `README.md`; `instructions.py` | Not stated in GitHub metadata | README and code compare generated instructions with canonical requirements. This is a specialized requirement-matching evaluator; fidelity is already central to the skill, so no algorithm added. |
| 256 | [Ishitva-Kumar/ai-agent-evaluation-framework](https://github.com/Ishitva-Kumar/ai-agent-evaluation-framework) | `README.md`; `eval.py` | Not stated in GitHub metadata | README and evaluator define multiple agent-quality metrics. Metric bundles are system-specific and do not establish prompt effectiveness; no metric or score added. |
| 257 | [miagkovi/ai-agent-evaluation-framework](https://github.com/miagkovi/ai-agent-evaluation-framework) | `README.md`; `run_evaluation.py` | Not stated in GitHub metadata | README and runner evaluate an educational tool-using agent on a dataset. This is a task-specific application evaluation rather than general prompt guidance; no workflow imported. |
| 258 | [MaximusOm3ga/AI-Agent-Evaluation-Framework](https://github.com/MaximusOm3ga/AI-Agent-Evaluation-Framework) | `README.md`; `AgentEval_Specification.md` | Not stated in GitHub metadata | README and specification define agent task evaluation. This is a specialized harness and does not add a non-duplicative principle to the existing prompt-verification guidance. |
| 259 | [mario42guitarrista/ai-quality-evaluation-platform](https://github.com/mario42guitarrista/ai-quality-evaluation-platform) | `README.md`; `prompts/api_testing.json` | Not stated in GitHub metadata | README and sample show expected-keyword assertions for an API-testing prompt. Concrete expected outputs are already reflected in the skill's acceptance-check guidance; no sample or template copied. |
| 260 | [farjamazizi/llm-observability-evaluation-lab](https://github.com/farjamazizi/llm-observability-evaluation-lab) | `README.md`; `SECURITY.md` | MIT | README and security policy treat prompts, retrieved documents, and traces as potentially sensitive and recommend minimizing trace exposure. This overlaps existing privacy guidance; no observability stack added. |
| 261 | [ali7832/llm-observability-evaluation-suite](https://github.com/ali7832/llm-observability-evaluation-suite) | `README.md`; `sample_eval.json` | Not stated in GitHub metadata | README and sample use expected keywords to evaluate a response. This is a simple task-bound check, already covered by observable success criteria; no evaluation sample copied. |
## Candidate screening log (not counted as inspected repositories)

These names were in the first 30 of the remaining candidate leads. They are not in the reviewed-repository count because review of the README plus a relevant second file was not completed. For several, a topical second file could not be identified in the browsed default-branch tree; apparent candidates whose files were unrelated, repository READMEs, or governance files are also not counted. They remain eligible for re-screening if a better relevant file is identified.

- `brexhq/prompt-engineering` — Not counted: cached second file was `CONTRIBUTORS.md`, not a relevant source.
- `promptslab/Awesome-Prompt-Engineering` — Not counted: no relevant second file located in this pass.
- `thinkingjimmy/Learning-Prompt` — Not counted: no relevant second file located in this pass.
- `Codium-ai/AlphaCodium` — Not counted: no relevant second file located in this pass.
- `yaojingang/yao-open-prompts` — Not counted: retrieved second file was an alternate README, not independent relevant material.
- `snwfdhmp/awesome-gpt-prompt-engineering` — Not counted: cached second file was a code of conduct.
- `yfzhang114/Generalization-Causality` — Not counted: no relevant second file located in this pass.
- `abubakarsiddik31/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `BrightPool/udemy-prompt-engineering-course` — Not counted: selected second file is unrelated sample return-policy data.
- `insaaniManav/prompt-forge` — Not counted: selected second file is a test deployment configuration, not prompt design/evaluation content.
- `tldrsec/prompt-injection-defenses` — Not counted: no relevant second file located in this pass.
- `Tanuki/tanuki.py` — Not counted: selected second file is a generic security reporting policy.
- `LinkedInLearning/advanced-prompt-engineering-techniques-3817061` — Not counted: `links.md` is only a reference list; no substantive relevant source file reviewed.
- `Gabriella439/grace` — Not counted: selected second file is a code of conduct.
- `DavidCarliez/trustmebro` — Not counted: inspected test file covers unrelated DNS argument parsing, not LLM trust behavior.
- `LoveRain1997/h3-prompt-journal` — Not counted: no relevant second file located in this pass.
- `LemonQu-GIT/ChatGLM-6B-Engineering` — Not counted: selected second file is an alternate README.
- `preset-io/promptimize` — Not counted: no relevant second file located in this pass.
- `BrightPool/prompt-engineering-for-generative-ai-examples` — Not counted: no relevant second file located in this pass.
- `teknium1/Prompt-Engineering-Toolkit` — Not counted: no relevant second file located in this pass.
- `spring-ai-alibaba/spring-ai-alibaba-admin` — Not counted: selected second file is an alternate README for an application-admin project.
- `jxzhangjhu/Awesome-LLM-Prompt-Optimization` — Not counted: no relevant second file located in this pass.
- `ralphcajipe/chatgpt-prompt-engineering` — Not counted: no relevant second file located in this pass.
- `aws-samples/prompt-engineering-with-anthropic-claude-v-3` — Not counted: selected second file is a code of conduct.
- `maitrix-org/PromptAgent` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `zenbase-ai/core` — Not counted: no relevant second file located in this pass.
- `Kevin-free/chatgpt-prompt-engineering-for-developers` — Not counted: no relevant second file located in this pass.
- `roblaughter/style-reference` — Not counted: selected file is a model-specific image-prompt collection; not applicable to this text prompt-enhancing skill.
- `isLinXu/prompt-engineering-note` — Not counted: no relevant second file located in this pass.
- `awelist/awesome-prompt-engineering` — Not counted: selected second file was a code of conduct.
- `arorarishi/Prompt-Engineering-Jumpstart` — Not counted: no relevant second file located in this pass.
- `shinpr/mcp-image` — Not counted: no relevant second file located in this pass.
- `Prestigious-Fan118/Lyra-Prompt-Optimizer-v1` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `treylom/prompt-engineering-skills` — Not counted: no relevant second file located in this pass.
- `gaasher/Agent-Loop-Skills` — Not counted: no relevant second file located in this pass.
- `yunwei37/Awesome-Prompt-Engineering-ZH-CN` — Not counted: no relevant second file located in this pass.
- `nerority/Prompt-Engineering-Mastery` — Not counted: no relevant second file located in this pass.
- `prompting-work/Prompt-Engineering-Guide-Cn` — Not counted: selected `roles.md` consists of role-play prompt examples; no distinct, transferable guidance identified.
- `theblackhatmagician/PromptEngineering` — Not counted: no relevant second file located in this pass.
- `AkmmusAI/LLM-Prompt-Engineering-Simplified-Book` — Not counted: no relevant second file located in this pass.
- `devfullcycle/mba-ia-prompt-engineering` — Not counted: selected `AGENTS.md` is repository setup/agent coding guidance rather than prompt-engineering material.
- `5zjk5/prompt-engineering` — Not counted: no relevant second file located in this pass.
- `heavenaruba/codified-prompt-rule-engine` — Not counted: no relevant second file located in this pass.
- `microsoft/prompt-engineering` — Not counted: selected second file is a generic security disclosure policy.
- `bananahub-ai/bananahub-skill` — Not counted: skill is specific to an image-generation provider/workflow, not general prompt enhancement.
- `lim-hyo-jeong/Prompt-Enhancer` — Not counted: no relevant second file located in this pass.
- `teal33t/prompt-engineering` — Not counted: no relevant second file located in this pass.
- `cisco-foundation-ai/fully-automated-prompt-optimization` — Not counted: selected second file is a generic security disclosure policy.

## Candidate screening log (not counted as inspected repositories), continued

- `Vchitect/RAPO` — Not counted: no relevant second file located in this pass.
- `ConnectAI-E/Prompt-Engineering-Tutior` — Not counted: no relevant second file located in this pass.
- `sgoldfarb2-fem/practical-prompt-engineering-code-exercise` — Not counted: no relevant second file located in this pass.
- `yeasy/prompt_engineering_guide` — Not counted: selected `SUMMARY.md` is a table of contents, not an independently reviewed substantive chapter.
- `logan-zou/prompt-engineering-for-developers` — Not counted: no relevant second file located in this pass.
- `Mowenyii/PAE` — Not counted: source concerns dynamic text-to-image prompt optimization, outside this text prompt-enhancer's scope.
- `sinanuozdemir/oreilly-optimizing-llms` — Not counted: no relevant second file located in this pass.
- `SCOPE` — Not counted: no relevant second file located in this pass.
- `ksm26/chatGPT-Prompt-Engineering-for-Developers` — Not counted: no relevant second file located in this pass.
- `yzfly/awesome-skills-zh` — Not counted: no relevant second file located in this pass.
- `FareedKhan-dev/prompt-engineering-cheatsheet` — Not counted: no relevant second file located in this pass.
- `langwatch/langevals` — Not counted: no relevant second file located in this pass.
- `fastino-ai/GLiGuard` — Not counted: no relevant second file located in this pass.
- `ruocwang/dpo-diffusion` — Not counted: no relevant second file located in this pass.
- `Pythonation/Prompt-Engineering` — Not counted: no relevant second file located in this pass.
- `egmaminta/GEPA-Lite` — Not counted: no relevant second file located in this pass.
- `ttanv/levi` — Not counted: no relevant second file located in this pass.
- `mlvlab/RPO` — Not counted: selected evaluation script reports vision-language experiment statistics, not user prompt-quality criteria.
- `0-to-1-Labs/claude-code-prompt-optimizer` — Not counted: quickstart documents plugin installation rather than a transferable prompt-design principle.
- `psunlpgroup/GreaterPrompt` — Not counted: selected file is an alternate PyPI README.
- `microsoft/EvoPrompt` — Not counted: selected second file is generic security disclosure policy.
- `developzir/gepa-mcp` — Not counted: install guide is operational setup, not relevant prompt design or evaluation guidance.
- `lionelsimai/claude-skills-collection` — Not counted: selected second file is a generic security policy.
- `KimYx0207/HookPrompt` — Not counted: selected `README_EN.md` is an alternate README, not a second source file.

## Candidate screening log (not counted as inspected repositories), continued

- `acailic/ai-engineer-path` — Not counted: selected verification report describes checks for that course repository rather than prompt design. |
- `XueyuLiu/PPO` — Not counted: source optimizes visual segmentation points, not text instructions. |
- `build-on-aws/generative-ai-prompt-engineering` — Not counted: selected second file is a code of conduct. |
- `LeagueLabs/gepa-guard` — Not counted: selected `AGENTS.md` is repository coding guidance, not user prompt-enhancement material. |
- `brennanmceachran/gepazilla` — Not counted: selected second file is a generic security disclosure policy. |
- `SRN0129/Agenttrust` — Not counted: selected second file is a generic security disclosure policy. |
- `ShoaibAhmedSoomro/lovable-pro-extension` — Not counted: selected file implements commercial extension license validation, not prompt design. |
- `mdayan8/everything-about-loop-engineering` — Not counted: selected skill focuses on code-quality subagents; no prompt-enhancement insight beyond existing quality checks. |
- `cystanford/aigc_prompt_engineering` — Inaccessible: GitHub returned 404 for the README endpoint; not counted. |
- `JarvisPei/SCOPE` — Not counted: no relevant second file located in this pass. |
- `WonderLand33/prompt-optimizer` — Not counted: no relevant second file located in this pass. |
- `bridge-mind/BridgeWard` — Not counted: no relevant second file located in this pass. |
- `ArslanKAS/Prompt-Engineering-by-OpenAI` — Not counted: no relevant second file located in this pass. |
- `mohamedYoussfi/Conf-DistributedAI-GenAI-AIAgents-PromptEngineering` — Not counted: no relevant second file located in this pass. |
- `yongchao98/PROMST` — Not counted: no relevant second file located in this pass. |
- `psunlpgroup/GreaTer` — Not counted: no relevant second file located in this pass. |
- `zhaoyiran924/Probe-Sampling` — Not counted: no relevant second file located in this pass. |
- `jennifermarsman/PromptEngineeringWithDalle` — Not counted: no relevant second file located in this pass. |
- `MorningStarOvO/ProAPO` — Not counted: no relevant second file located in this pass. |
- `cjkim97/PromptEngineeringHelper` — Not counted: no relevant second file located in this pass. |
- `soobin-um/MinorityPrompt` — Not counted: no relevant second file located in this pass. |
- `1Hz123/enterprise-rag-quality-lab` — Not counted: no relevant second file located in this pass. |
- `malteos/awesome-prompt-optimization` — Not counted: no relevant second file located in this pass. |
- `kangmintong/R-2-Guard` — Not counted: no README/source payload was returned by the GitHub request; access outcome unclear. |
- `awiseguy88/openclaw-advanced-prompt-injection-defense-system` — Not counted: no relevant second file located in this pass. |

## Candidate screening log (not counted as inspected repositories), continued

- `amerob/ultimate-prompt-engineering-playbook` — Not counted: no relevant second file located in this pass.
- `AI-Prompt-Development/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `microsoft/UniPrompt` — Not counted: selected second file is a generic Microsoft security disclosure policy.
- `eVI-group-SCU/FOZO` — Not counted: selected second file is an alternate language README.
- `xqlin98/APOHF` — Not counted: no relevant second file located in this pass.
- `Mahir-Isikli/ai-tinkerers-dspy-talk` — Reviewed as entry 128.
- `LeadGrowGTM/auto-prompt-creator` — Reviewed as entry 129.
- `Acacian/aegis` — Not counted: selected second file is a generic vulnerability reporting policy.
- `kyegomez/EAOT` — Not counted: no relevant second file located in this pass.
- `benrong2048-boop/dsh-prompt-polish` — Reviewed as entry 131.
- `mrcabbage972/opro_prompt_optimization` — Not counted: no relevant second file located in this pass.
- `mozilla-ai/visual-dspy` — Not counted: no relevant second file located in this pass.
- `nivlewd1/prompt-optimizer` — Not counted: selected second file is a generic security policy.
- `boschresearch/defect-aware-prompt-optimization` — Not counted: source is visual prompt tuning for anomaly detection, not general text instructions.
- `wangjing0/gepa-optimizer` — Not counted: selected test script concerns parsing of an optimizer's LLM evaluation output; no distinct user-facing prompt practice.
- `lmsdss/IPO` — Not counted: selected script summarizes vision-language experiment statistics, not user prompt quality.
- `HiThink-Research/SCMAPR` — Not counted: no relevant second file located in this pass.
- `gulbaki/jev-llm-guard` — Not counted: no relevant second file located in this pass.
- `AI-withTeja/prompt-engineering-course` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `zhaoyiran924/Adv-In-Context-Learning` — Not counted: no relevant second file located in this pass.
- `gsaivinay/claude-prompt-optimizer` — Not counted: no relevant second file located in this pass.
- `MidiyaZhu/MePO` — Not counted: source implements a specialized local prompt-optimization model; no transferable personal-use guidance identified.
- `amazon-science/CriSPO` — Not counted: selected second file is a code of conduct.
- `crunchtools/trentina` — Reviewed as entry 133.
- `nicholasjpaterno/gepa` — Not counted: selected second file is a generic security policy.
- `hammer-mt/prompt_optimization_blog` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `microsoft/EvoPrompt` — Not counted: selected second file is a generic Microsoft security disclosure policy.
- `nicholasjpaterno/gepa` — Duplicate candidate in this batch; already listed above as not counted.
- `wagner-group/prompt-injection-defense` — Previously reviewed as entry 121; duplicate candidate, not recounted.

## Candidate screening log (not counted as inspected repositories), continued

- `AgenticHardening/awesome-agentic-hardening` — Not counted: selected second file is a vulnerability-reporting policy.
- `CoworkedShawn/openclaw-skills` — Not counted: no relevant second file located in this pass.
- `nanookfyf/MobiBench` — Not counted: selected file is an alternate-language README, not a substantive design or source file.
- `kay-ou/ClaudeSkills` — Not counted: no relevant second file located in this pass.
- `openbtk/openbtk-core` — Not counted: selected second file is a generic security disclosure policy.
- `tqtensor/promptimize` — Not counted: no relevant second file located in this pass.
- `hanjiale/Prompt-Optimization-Paper-List` — Not counted: no relevant second file located in this pass.
- `SeminKim/RATTPO` — Not counted: selected code is for text-to-image diffusion prompt optimization, not general task instructions.
- `alexyyyander/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `serkodev/evalspace` — Not counted: selected Vitest configuration is empty and contains no evaluation method.
- `AjayRajan05/asha-si` — Not counted: selected second file is a generic security policy.
- `pree-dew/protegi` — Not counted: no relevant second file located in this pass.
- `the-smith-project/agent-smith` — Not counted: selected second file is a call for security testers, not prompt design or evaluation guidance.
- `pavanbelagatti/LLM-Guardrails-Tutorial` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `mickeybeurskens/guess-the-password` — Not counted: no relevant second file located in this pass.
- `lurf21/Agent_Evaluation_Framework` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `jddunn/wunderland` — Not counted: selected `AGENTS.md` covers repository development rules, not prompt enhancement.
- `mvar-security/mvar` — Not counted: selected second file is a generic vulnerability disclosure policy.
- `aatakansalar/yaml-opa-llm-guardrails` — Not counted: no relevant second file located in this pass.
- `lawgenesis/PROSE` — Reviewed as entry 150.
- `MGASALUCAS/askari_llm` — Not counted: no relevant second file located in this pass.
- `siddhant-0707/llm-guardrails` — Not counted: selected quickstart is setup documentation, not prompt-safety design.
- `R1ngZer0/LLM-Guardrails` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `Alibaba-AAIG/Octopus-SEval` — Not counted: no relevant second file located in this pass.
- `springframeworkguru/spring-ai-prompt-engineering` — Not counted: no relevant second file located in this pass.
- `Eric7758/ComfyUI-IAT` — Not counted: selected update notes describe a ComfyUI release, not prompt design.
- `Winbda/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `SixFiveMil/Securing-AI` — Not counted: no relevant second file located in this pass.
- `lubobali/Sentinel-AI` — Not counted: selected file is a generic disclosure policy, not a relevant source/design file.
- `gongyuyang-alt/LocalAlign` — Not counted: selected second file is third-party license notices.
- `atharvakanchan25/LLM-Guardrails-Gateway` — Not counted: no relevant second file located in this pass.
- `conctsai/pfe-bench` — Not counted: no relevant second file located in this pass.
- `tolyod/structured-prompt-builder` — Not counted: no relevant second file located in this pass.
- `opena2a-org/agent-hardening-guide` — Not counted: no relevant second file located in this pass.
- `ucsb-mlsec/MELON` — Not counted: no relevant second file located in this pass.
- `GalenChen320/Otter` — Previously reviewed as entry 140; duplicate candidate, not recounted.

## Candidate screening log (not counted as inspected repositories), continued

- `CaoZhen/prompt-optimizer` — Previously screened: no relevant second file located; duplicate lead, not recounted.
- `Epistates/gepars` — Previously screened: no relevant second file located; duplicate lead, not recounted.
- `23blocks-OS/aimaestro-gateways` — Not counted: selected backlog index is project issue tracking, not prompt guidance.
- `jingwora/LLM-Guardrails` — Not counted: no relevant second file located in this pass.
- `ultramancode/spring-ai-guardrail-poc` — Not counted: selected observability note describes product tracing rather than a prompt-safety method.
- `AndresCotton/agentic-eval-multi-participant-coordination` — Not counted: no relevant second file located in this pass.
- `iamGodofall/quickbench` — Not counted: selected commercial-path document is product planning, not an evaluation procedure.
- `ShabhanaaElango/Ex-1-Comprehensive-Report-on-the-Fundamentals-of-Generative-AI-and-Large-Language-Models` — Not counted: no relevant second file located in this pass.
- `03sarath/prompt-engineering` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `nebius-academy-templates/cursor-prompts-by-chris-dunlop` — Not counted: no relevant second file located in this pass.
- `boffti/mcp_boilerplate` — Not counted: no relevant second file located in this pass.
- `Shavakan/claude-marketplace` — Not counted: selected `CLAUDE.md` documents marketplace scope, not a specific prompt-enhancement skill or method.
- `dennisle-lts/claude_skills` — Not counted: no relevant second file located in this pass.
- `csiddhant796-blip/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `ho0workss/awesome-claude-skills` — Not counted: selected skill is a specialized competitor-ad extraction workflow.
- `Hotakus/hotakus-useful-skills` — Not counted: no relevant second file located in this pass.
- `mallikarjuna-sindiri/prompt-injection-defense-system` — Not counted: no relevant second file located in this pass.
- `zzy0304Raymond/TrustGate` — Not counted: no relevant second file located in this pass.
- `pyladiesams/llm-guardrails-jul2024` — Not counted: no relevant second file located in this pass.
- `ianwieds/awesome-llm-guardrails` — Not counted: selected file is a code of conduct.
- `BenedictusAryo/llm_guardrails_nemo` — Not counted: no relevant second file located in this pass.
- `LinguisticSecurityInstitute/linguistic-firewall` — Not counted: no relevant second file located in this pass.
- `entfane/formal_verification_guardrails` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `CaoZhen/prompt-optimizer` — Previously screened: no relevant second file located; duplicate lead, not recounted.
- `Epistates/gepars` — Previously screened: no relevant second file located; duplicate lead, not recounted.
- `edge-guard/edge-guardrails` — Not counted: selected policy is a set of product-specific PII regexes, not a prompt-design source.
- `Murari-04/LLM_Guardrails` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `llm-guardrails/llm-guardrails` — Not counted: selected release announcement reports test counts, not evaluation design or prompt practice.
- `EEElisa/LLM-Guardrails` — Not counted: no relevant second file located in this pass.
- `pavitra215/LLM-Guardrails-Gateway` — Not counted: selected test file is a provider API smoke test, not guardrail design.
- `junaedcse/llm-guardrails-firewall` — Not counted: no relevant second file located in this pass.
- `dhabedank/prd-parser` — Not counted: selected `AGENTS.md` covers repository issue tracking.
- `faridkhan02/secure-rag-llm-guardrails` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `flyingsilverfin/typedb-kg-llm-guardrails` — Not counted: no relevant second file located in this pass.
- `efetekeli-dev/LLM-Sec` — Not counted: no relevant second file located in this pass.
- `ajme-abes/RAG-Multimodal-SafeAI` — Not counted: no relevant second file located in this pass.
- `FlanaganSe/agent-eval-kit` — Not counted: selected Vitest configuration contains no evaluation criteria.
- `SonicDMG/evals_in_langflow` — Not counted: no relevant second file located in this pass.
- `kingki663/CodeGauge` — Not counted: no relevant second file located in this pass.
- `Asfexhia/A-Multi-Agent-Evaluation-Framework-for-Clinical-Mental-Health-Diagnosis` — Not counted: no relevant second file located in this pass.
- `Hemamanigandan/EX-5-prompt-engineering-` — Not counted: no relevant second file located in this pass.
- `rail-ai-lab/poliprompt` — Not counted: no relevant second file located in this pass.
- `hole1990/Enterprise-AI-Prompt-Testing-Framework` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `yushiyao365-cyber/github-hot` — Not counted: selected test file checks the discovery site's skills feature, not prompt-enhancer behavior.

## Candidate screening log (not counted as inspected repositories), continued

- `CaoZhen/prompt-optimizer` — Previously screened: no relevant second file located; duplicate lead, not recounted.
- `Epistates/gepars` — Previously screened: no relevant second file located; duplicate lead, not recounted.
- `lepinkainen/skills` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `gastown-publish/gasskill` — Not counted: no relevant second file located in this pass.
- `aiworkflow-labs/awesome-claude-skills` — Not counted: no relevant second file located in this pass.
- `ak-7/claude-skills-collection` — Not counted: selected skill is a specialized interview-scoring rubric.
- `yf8578/claude-skills-collection` — Not counted: selected quick demo describes a skill-store UI, not skill design.
- `mahennig/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `patrickcohen/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `divik-09/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `gauravv-g/claude-skills-collection` — Not counted: selected second file is a generic security disclosure policy.
- `sagarbid/claude-skills-collection` — Not counted: selected file is installation instructions.
- `sunjiaxin0503/claude-skill` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `MukundaKatta/awesome-prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `dh183808-cell/prompts-injection-defense` — Not counted: no relevant second file located in this pass.
- `Serathill/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `Dhineshkumar-710/guardrails-prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `comnetsAD/LLMSafetyGuardrails` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `CaoZhen/prompt-optimizer` — Not counted: no relevant second file located in this pass.
- `Epistates/gepars` — Not counted: no relevant second file located in this pass.
- `fevziegeyurtsevenler/turkish-llm-guardrail-set` — Not counted: no relevant second file located in this pass.
- `jamesdhope/PORL-LLM-Guardrail` — Not counted: no relevant second file located in this pass.
- `AbdulSametTurkmenoglu/llm_guardrails` — Not counted: no relevant second file located in this pass.
- `Abhisandy/LLM_Guardrails` — Not counted: no relevant second file located in this pass.
- `eva-llm/eva-guard` — Not counted: no relevant second file located in this pass.
- `ifnesi/llm-guardrails` — Not counted: no relevant second file located in this pass.
- `bluedrop-vantage/GuardX` — Not counted: selected second file is a generic vulnerability disclosure policy.
- `RNDKFL/GuardrailsCapstone` — Not counted: no relevant second file located in this pass.
- `JagatjyotiMohanty007/ResponsibleAI-LLM-Guardrails-EnterpriseAI` — Not counted: output guard is a literal keyword blacklist, not a robust prompt-safety method.
- `trinathone/guardrails-integration` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `xxshubhamranaxx/agentguard-sandbox` — Not counted: no relevant second file located in this pass.
- `Sanskar1724/LLM-Evals-Guardrails-Handbook` — Not counted: selected file is a text-license notice, not evaluation guidance.
- `xnlp-lab/Schutzen` — Not counted: no relevant second file located in this pass.
- `naura84/WMDP_Hackathon` — Not counted: no relevant second file located in this pass.
- `mohsinulkabir14/guise` — Not counted: no relevant second file located in this pass.
- `aleksei-khvostov/rusafetybench` — Not counted: no relevant second file located in this pass.
- `bnm-AI-dev/african-llm-safety-evaluation` — Not counted: no relevant second file located in this pass.
- `universe-szw/universe-szw` — Not counted: no relevant second file located in this pass.
- `aleksei-khvostov/llm-safety-evaluation-lab` — Not counted: no relevant second file located in this pass.
- `rugvedshete/llm-safety-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `Carol-gutianle/LLM-SafeCheck` — Not counted: no relevant second file located in this pass.
- `natashapescara-wq/llm-safety-evaluation-starter-kit` — Not counted: no relevant second file located in this pass.
- `Shekhar-Kaviraj-Tiruwa-1/Towards-Reliable-LLM-Safety-Evaluation-through-Evaluator-Disagreement.` — Not counted: no relevant second file located in this pass.
- `wzlshuai/llm-safety-eval-lab` — Not counted: no relevant second file located in this pass.
- `rrahimi-uci/rrahimi-uci` — Not counted: no relevant second file located in this pass.
- `ppradyoth/weighted-safety-refusal` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `praneethaneelapareddigari/SentinelAI` — Not counted: no relevant second file located in this pass.
- `vijaytheegala/GenAI_Abuse_Intelligence_Platform` — Not counted: no relevant second file located in this pass.
- `Shahiba11-GHUB/Jailbreak-Attacks-for-LLMs` — Not counted: no relevant second file located in this pass.
- `MrSergSanch/thinkingbox-data` — Not counted: selected file is a generic Microsoft vulnerability-reporting policy.
- `bullpeng72/Agent-Evaluator` — Not counted: selected file is a generic vulnerability disclosure policy.
- `adityatadimeti/logos` — Not counted: no relevant second file located in this pass.
- `context-machine-lab/agent-evaluator` — Not counted: no relevant second file located in this pass.
- `AgenticJennifer/Agent-Eval` — Not counted: no relevant second file located in this pass.
- `signalyer/scagenticevals` — Not counted: selected action plan concerns repository file reorganization, not agent evaluation.
- `atomhub-building/agent-eval-framework` — Not counted: no relevant second file located in this pass.
- `LiteAgent/liteagent` — Not counted: no relevant second file located in this pass.
- `samarth1964/Agent_Evaluation_Framework` — Not counted: selected file is a duplicate project overview, not a substantive second file.
- `aws-samples/sample-agent-evaluation-framework` — Not counted: selected second file is generic security-reporting guidance.
- `nextgenaiautomations16-alt/ai-control-plane` — Not counted: no relevant second file located in this pass.
- `DmitryDmitriadi/llm-observability-evaluation` — Not counted: no relevant second file located in this pass.
- `loOsAng/agentops-lite` — Not counted: selected roadmap describes planned platform features, not evaluation method.
- `annchichang-png/llmeval` — Not counted: no relevant second file located in this pass.
- `lsaldanach/NoinxTrace` — Not counted: selected security policy is a reporting notice, not a design file.
- `api-evangelist/langwatch` — Not counted: no relevant second file located in this pass.
- `Hemamanigandan/PROMPT-ENGINEERING` — Not counted: no relevant second file located in this pass.
- `ShabhanaaElango/Prompt-Engineering-EXP.NO-4` — Not counted: no relevant second file located in this pass.
- `Hemamanigandan/Prompt-Engineering-4.1` — Not counted: no relevant second file located in this pass.
- `Hemavathymanigandan/EXP-1-PROMPT-ENGINEERING-` — Not counted: no relevant second file located in this pass.
- `ShabhanaaElango/Prompt-Engineering-EXP.NO-3` — Not counted: no relevant second file located in this pass.
- `ShabhanaaElango/Ex.No-6-Prompt-Engineering` — Not counted: no relevant second file located in this pass.
- `ShabhanaaElango/Prompt-Engineering-EXP.No-2` — Not counted: no relevant second file located in this pass.
- `ShabhanaaElango/Prompt-Engineering-EXP.NO-5` — Not counted: no relevant second file located in this pass.
- `ShabhanaaElango/Exp--7-Prompt-Engineering` — Not counted: no relevant second file located in this pass.
- `Hemavathymanigandan/EXPERIMENT-2-PROMPT-ENGINEERING` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `Hemavathymanigandan/EXP-3-Prompt-Engineering` — Not counted: no relevant second file located in this pass.
- `Hemamanigandan/Exno.7-Prompt-Engineering` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX-NO-2` — Not counted: no relevant second file located in this pass.
- `ShabhanaaElango/Ex-8-Prompt-Engineering` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX.NO-3` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX.NO-5` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX.NO-4` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX.NO-6` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX.NO-7` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX.NO-10` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX.NO-8` — Not counted: no relevant second file located in this pass.
- `raameshkumar25/PROMPT-ENGINEERING-EX-NO-1` — Not counted: no relevant second file located in this pass.
- `elisadiaz02/Vitawell` — Not counted: no relevant second file located in this pass.
- `hyacinthedml/prompt-testing-framework` — Not counted: no relevant second file located in this pass.
- `amitgaikwad2837/prompt-testing-framework` — Not counted: selected file is test-runner configuration, not evaluation criteria; repository is an automated mirror.
- `aditya42/prompt-testing-framework` — Not counted: no relevant second file located in this pass.
- `steventimes/Prompt-Testing-Framework` — Not counted: no relevant second file located in this pass.
- `VVSanchez/prompt-testing-framework` — Not counted: selected file is a provider API client, not a prompt evaluation method.
- `Suraj-Sharma-001/prompt-testing-engine` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `sadhup/ai-prompt-testing-framework` — Not counted: GitHub returned no usable README/source payload; access outcome unclear.
- `NebulaLumino/ai-prompt-testing-framework` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `shaheryarajillani/geo-prompt-testing-framework` — Not counted: no relevant second file located in this pass.
- `yhAutomationQA/ai-prompt-testing-framework` — Not counted: no relevant second file located in this pass.
- `malayparikh/llm-prompt-testing-framework` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `k-sobczyk/ab-prompt-testing-framework` — Not counted: no relevant second file located in this pass.
- `udochukwuonyekaozulu/robust-llm-prompt-testing-framework` — Not counted: no relevant second file located in this pass.
- `athy125/GPT_Framework` — Not counted: no relevant second file located in this pass.
- `balarajagopal829/llm-qa-evaluator` — Not counted: no relevant second file located in this pass.
- `Abhiz2411/llm-red-teaming` — Not counted: no relevant second file located in this pass.
- `Hardiik12/evalforge-prompt-testing` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `iizcm/llm-key-pool-skill` — Not counted: no relevant second file located in this pass.
- `iizcm/llm-key-audit-skill` — Not counted: no relevant second file located in this pass.
- `wilianuhlmann/darede-agents-skills-llm` — Not counted: no relevant second file located in this pass.
- `zhouzixuan602-dev/day001-structured-output-enforcer` — Not counted: no relevant second file located in this pass.
- `MauricioPerera/llms-skills-template` — Not counted: selected JSON is a publishing index, not an instruction or design source.
- `Dansemums/skillspector-rs` — Not counted: selected second file is a security disclosure policy.
- `Rebs23/fluxlogic-vectors` — Not counted: no relevant second file located in this pass.
- `yodakeisuke/event-modeling` — Not counted: selected skill covers event-modeling for system design, not prompt enhancement.
- `lzsyyu/claude-skills-collection` — Not counted: selected skill automates Obsidian export, outside this task's scope.
- `echoye1103-alt/claude-skills` — Not counted: no relevant second file located in this pass.
- `codehiker/skills-ecosystem` — Not counted: selected registry is a skill directory/index, not a relevant source or design file.
- `JohnTan38/code-ai` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `mistersocial99/claude-skills` — Not counted: no relevant second file located in this pass.
- `wenyuanwu/my-claude-skills` — Not counted: no relevant second file located in this pass.
- `hardware-is-not-software/skills` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `LumiCat233/my-claude-skills` — Not counted: selected skill-usage lookup is a domain-specific data-analysis tool, not a prompt-enhancement method.
- `Tushar-Bharadwaj/ClaudeSkills` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `qduc/claude-skills` — Not counted: no relevant second file located in this pass.
- `neaderball04-cell/claude-skills` — Not counted: no relevant second file located in this pass.
- `Korbins-lab/cowork-skills` — Not counted: no relevant second file located in this pass.
- `vansleee/skills` — Not counted: selected `CLAUDE.md` is repository orientation, not a prompt or skill design source.
- `antonioacosta1012-beep/101179ray` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `FirozHarvices/skill-library` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `xiaoyu602/my-skills` — Not counted: no relevant second file located in this pass.
- `najibzekhnini-wq/Claude-customised-skills` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `Fumigorou/my-skills` — Not counted: no relevant second file located in this pass.
- `pharahbai/skills` — Not counted: no relevant second file located in this pass.
- `echen1740-HuiZheng/my-claude-skills` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `Elmanuel1/skills` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `moamenhani-droid/claude-skills` — Not counted: no relevant second file located in this pass.
- `Herzelmishel/hm-claude-skills` — Not counted: no relevant second file located in this pass.
- `Zaid9657/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `DMT123/claude-skills-collection` — Not counted: selected `CLAUDE.md` is collection orientation, not a relevant skill source.
- `yunqi-hyper/claude-skills-collection` — Not counted: selected README is a biography-themed skill, not prompt-enhancement guidance.
- `lnavarroa/claude-skills-collection` — Not counted: selected YAML is an external-skill registry, not substantive design guidance.
- `oliwill/claude-skills-collection` — Not counted: selected `CLAUDE.md` is repository structure documentation.
- `omarKronox/claude-skills-collection` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `IzoManuel/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `ahidayatxx/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `leighayanid/claude-skills-collection` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `hepingfly/claude-skills-collection` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `ChenYCL/claude-skills-collection` — Not counted: selected `CLAUDE.md` is collection project configuration, not skill design.
- `jajamoks/claude-skills-collection` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `moazmaster4/claude-skills-collection` — Not counted: selected catalog is a list of skills, not an additional relevant source.
- `anas-ur-rehman0/claude-skills-collection` — Not counted: selected file is installation documentation.
- `sagunkayastha/claude_skills_collection` — Not counted: no relevant second file located in this pass.
- `YogeshWaran082/claude-skills-collection` — Not counted: selected community-resources file is a list of links, not a substantive source.
- `gtpgg1013/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `JIKE-AI-Coding/claude-skills-collection` — Not counted: selected `CLAUDE.md` is repository orientation.
- `iancom/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `breebangjensen/claude_skills_collection` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.

## Candidate screening log (not counted as inspected repositories), continued

- `Kazusa-dot/claude-skills-collection` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `mejba13/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `SUEYTAME/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `khj-argos/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `jersme/Claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `mesumali-dev/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `evgeny-trushin/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `rpgmakerAAA/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `jorgemarti/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `Quirciano15/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `srmaein/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `AnychainX/claude-skills-collection` — Not counted: no relevant second file located in this pass.
- `chiayentseng/skillshub` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `syntax-syndicate/ai-claude-skills-collection` — Not counted: selected file is a skill index, not an instructional or design file.
- `minhtrann1408-coder/train-AI` — Not counted: no relevant second file located in this pass.
- `slaymaker1907/slaymaker1907-claude` — Not counted: selected `AGENTS.md` documents repository maintenance rather than skill behavior.
- `9k9csh7hfm-eng/https-github.com-abubakarsiddik31-claude-skills-collection` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `seojoonkim/hivefence` — Not counted: selected second file is a general security policy, not a substantive design source.
- `madhumithayamajala/prompt-injection-shield` — Not counted: no relevant second file located in this pass.
- `kenww53/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `aashiimathur/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `LeafLifeCode/Prompt-Injection-Defense` — Not counted: no relevant second file located in this pass.
- `PDJ980614/prompt-injection-defense` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `sharmahardik334-lgtm/PROMPT-INJECTION-DEFENSE` — Not counted: selected test file only checks API connectivity, not a defense evaluation.
- `liewithmebythecreek/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `ajaykumar76/prompt-injection-defense` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `kavyanjali-2004/prompt-injection-defense` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `shubh1176/Prompt-Injection-Defense` — Not counted: no relevant second file located in this pass.
- `MalloryAnn/prompt-injection-defenses` — Not counted: no relevant second file located in this pass.
- `cosarcarazvan02-blip/Prompt-Injection-Defense-` — Not counted: no relevant second file located in this pass.
- `Ruchitha-006/PROMPT_INJECTION_DEFENSE` — Not counted: no relevant second file located in this pass.
- `lzhang2/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `PRAZPC/Prompt-Injection-Defense` — Not counted: no relevant second file located in this pass.
- `Kusubhavani/Prompt-Injection-Defense` — Not counted: selected second file only verifies Python imports.
- `jenaarmaan/Prompt-Injection-Defense` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `supzi-del/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `UMESH-KALE0777/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `Jody2905/prompt-injection-defenses` — Not counted: no relevant second file located in this pass.
- `goodwiins/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `FantasyOliVer/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `mileskwang/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `Naomi9964/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `preambleai/prompt-injection-defense` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `Bindukk18/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `ABerkeBilgin/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `A01vini/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `Sahil-macos/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `nguyenphamtuan-dhbkdn/Prompt_Injection_Defense` — Not counted: selected `AGENTS.md` is repository coding guidance, not the defense implementation.
- `ai-engineering-field-notes/prompt-injection-defense` — Not counted: selected `conftest.py` only loads test modules; no defense design reviewed.
- `cdtalley/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `d12o6aa/prompt-injection-defense` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `Asok-hub/prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `ben-blake/frogshield` — Not counted: no relevant second file located in this pass.
- `Rohithprogammer/AgentShield` — Not counted: selected progress log is project status, not a substantive evaluation method.
- `satyendrakjaiswal/llm-prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `geovanidps/prompt-injection-defense-toolkit` — Not counted: no relevant second file located in this pass.
- `jangwonii/korean-prompt-injection-defense` — Not counted: no relevant second file located in this pass.
- `kouzi016/prompt-injection-defense-multiagent` — Not counted: no relevant second file located in this pass.
- `sanjay-aravindh/prompt-injection-defense-system` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `RitualDev-Lab/awesome-ai-agent-security` — Not counted: selected second file is a vulnerability disclosure policy.
- `piiguardrails/awesome-llm-guardrails` — Not counted: selected second file is a code of conduct.
- `nareshbunga/LLM-Guardrails` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `Redwing-Software/guardrail-sdk` — Not counted: no relevant second file located in this pass.
- `NihanReddy/GuardRyle` — Not counted: no usable README/source payload was returned; access outcome unclear.
- `2002sahapriya/llm-guardrails` — Not counted: no relevant second file located in this pass.
- `EugeneMuhua/llm-guardrail-suite` — Not counted: no relevant second file located in this pass.
- `jjayarajdev/controlPlane` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `GBMUAE/llm-guardrails-kit` — Not counted: no relevant second file located in this pass.
- `jagath-24/llm-guardrails-testbed` — Not counted: selected Vitest config contains setup/alias configuration, not an evaluation method.
- `saurabhherwadkar/ai-genai-llm-guardrails` — Not counted: no relevant second file located in this pass.
- `ViniNepo/llm-guardrails-and-sqs-worker` — Not counted: no relevant second file located in this pass.
- `sanjeev-ragunathan/llm-firewall` — Not counted: no relevant second file located in this pass.
- `wanjari2-DS/LLM_Guardrails-with-Google-Gemini` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.

## Candidate screening log (not counted as inspected repositories), continued

- `altieriumb7/LLM-Guardrails-Medical-Safety` — Not counted: no relevant second file located in this pass.
- `vothikimanh1007/neuro-symbolic-cdss-demo` — Not counted: no relevant second file located in this pass.
- `evanalbers/studious-waddle` — Not counted: README content was empty; not counted as a complete review.
- `vineeth917/guardrails-architecture` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `zhittsova/llm-guardrails-rag-benchmark` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `LekeOmotayo/dunex` — Not counted: selected file is a generic test runner, not evaluation criteria or prompt behavior.
- `epatter1/VoicEI_Prompt_Injection_Defense_AWS` — Not counted: selected file is an API connectivity test for a deployed endpoint.
- `Archisahu27/guarddesk` — Not counted: no relevant second file located in this pass.
- `Joshua-Medvinsky/Failsafe-Sight` — Not counted: selected file is deployment instructions.
- `lycheepuppy/Failsafe-Sight` — Not counted: selected file is deployment instructions.
- `0xvanguard/guardrailforge` — Not counted: no relevant second file located in this pass.
- `3281831403/sec10-llm-guardrail` — Not counted: no relevant second file located in this pass.
- `sandipan-ai95/LLM-Guardrails` — Not counted: no relevant second file located in this pass.
- `meyburdj/concept_bot_filter` — Not counted: no relevant second file located in this pass.
- `vasic-digital/Normalize` — Not counted: selected `AGENTS.md` points to inherited instructions but does not contain a relevant defense design itself.
- `krishnakv/llm-guard-kyverno` — Not counted: no relevant second file located in this pass.
- `dongbaili/xiaoyi` — Not counted: no relevant second file located in this pass.
- `bhavukgarg99/CSI4900_Honours_Project` — Not counted: no relevant second file located in this pass.
- `abh1nitsen/llm-safety-framework` — Not counted: no relevant second file located in this pass.
- `lea82/llm-safety-gating` — Not counted: selected file is a safety-summary README, not an independent substantive source.
- `srivastmi/redbench` — Not counted: no relevant second file located in this pass.
- `littlerodents/littlerodents.github.io` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `AkshitSharma1/Agentic-Red-Teaming-Framework` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `dipu2805/SafetyGen-Bench` — Not counted: no relevant second file located in this pass.
- `GetSparkle/llm-safety-evaluation` — Not counted: no relevant second file located in this pass.
- `ehsanlatif/LLM_Safety_Evaluation` — Not counted: no relevant second file located in this pass.
- `HeraclesCzh/LLM_Safety_Evaluation` — Not counted: no relevant second file located in this pass.
- `bhargaviallu123/llm-safety-evaluation` — Not counted: no relevant second file located in this pass.
- `birhaneguesh/ethio-safety-audit` — Not counted: no relevant second file located in this pass.
- `amitbarkhane/mmijp` — Not counted: no relevant second file located in this pass.
- `seanmccraney/llm-safety-evaluation-toolkit` — Not counted: no relevant second file located in this pass.
- `shreyanshsaraswati007/llm-safety-evaluation-toolkit` — Not counted: no relevant second file located in this pass.
- `CananEr-code/llm-safety-evaluation-lab` — Not counted: no relevant second file located in this pass.
- `pranavsekuru/LLM-Safety-Evaluation-Framework` — Not counted: no relevant second file located in this pass.
- `Arnav-SiriusAI/llm-safety-evaluation-suite` — Not counted: no relevant second file located in this pass.
- `AyushPrajapattt/medical-llm-safety-evaluation` — Not counted: no relevant second file located in this pass.
- `pratrt141098/llm_safety_evaluation_pipeline` — Not counted: no relevant second file located in this pass.
- `sivakanth1/LLM-Safety-Evaluation-Framework` — Not counted: no relevant second file located in this pass.
- `Kushankp/llm-safety-evaluation-framework` — Not counted: selected second file is a vulnerability disclosure notice, not evaluation guidance.
- `dikshantpandey-dev/nepali-llm-safety-evaluation` — Not counted: no relevant second file located in this pass.
- `jnwesley-bot/LLM-Red-Teaming-Portfolio` — Not counted: no relevant second file located in this pass.
- `charellpeterkin1/Escalith` — Not counted: selected roadmap describes planned research rather than a completed evaluation method.
- `BarakMozesPro/secureflow-benchmark` — Not counted: no relevant second file located in this pass.
- `jluocsa/sentinel-evals` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `dipu2805/SafetyGen-Bench` — Not counted: no relevant second file located in this pass.
- `Serena-zhong/LLM-Safety-Evaluation-and-Defense` — Not counted: no relevant second file located in this pass.
- `bhushangolani/child-llm-safety` — Not counted: no relevant second file located in this pass.
- `SaiHanMyoShane/WISE-StudentLLM-Bench` — Not counted: no relevant second file located in this pass.
- `Raj-Purohith-Arjun/LLM-Safety-Evaluation-Policy-Risk-Framework` — Not counted: no relevant second file located in this pass.
- `arbgjr/petri-ai-safety` — Not counted: no relevant second file located in this pass.
- `Amarel-Taylor-Scott/llm-safety-framework` — Not counted: selected second file is a generic responsible-disclosure policy.
- `ulinchoo-dotcom/llm-safety-eval-platform` — Not counted: no relevant second file located in this pass.
- `gbarbera-evals/polyglot-guard-eval` — Not counted: no relevant second file located in this pass.
- `NotFormally/anthropic-fellows-2026` — Not counted: no relevant second file located in this pass.
- `SiddhuBlaze3050/Evaluating-Harmful_Instructions-Compliance-On-Modern-LLMs` — Reviewed as entry 232.
- `image12121/RA-CoFuzz` — Not counted: selected file is responsible-disclosure policy, not evaluation design.
- `yuyangjungle/llm-safety-eval-workflow` — Not counted: no relevant second file located in this pass.
- `njoroge-viktor/redteam-cli` — Not counted: no relevant second file located in this pass.
- `christophersoviedo/llm-safety-eval-harness` — Not counted: no relevant second file located in this pass.
- `Mounia-Touil/llm-evaluation-data-validation` — Not counted: no relevant second file located in this pass.
- `ShirinZheng/LLM-Safety-Eval-Kit` — Not counted: no relevant second file located in this pass.
- `rishika1099/Safety-Eval-Harness` — Not counted: no relevant second file located in this pass.
- `mira-jiayuan/Multilingual-LLM-Safety` — Not counted: no relevant second file located in this pass.
- `Devikz/agentshield-llm-safety-engine` — Not counted: no relevant second file located in this pass.
- `ashutosh-iitg/doom` — Not counted: selected `CLAUDE.md` is project-specific judge-panel instructions, not general prompt-enhancement material.

## Candidate screening log (not counted as inspected repositories), continued

- `dipu2805/SafetyGen-Bench` — Previously screened: no relevant second file located; duplicate lead, not recounted.
- `biola-dev/llm-safety-eval` — Not counted: no relevant second file located in this pass.
- `shahzaib360/safeval` — Not counted: no relevant second file located in this pass.
- `TSD985/Indic-safeeval-multilingual-llm` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `federock02/Judge_LLM_Red_Teaming` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `HussainAzmat/Orygin-Eval` — Not counted: selected file is a generic conversation fixture, not evaluation criteria.
- `damianolupi-13/mimirbench` — Not counted: no relevant second file located in this pass.
- `VishalPainjane/AgentForge` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `JNFernandes/verdict` — Not counted: no relevant second file located in this pass.
- `Anant-agarwal123/agentic-eval-framework` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `nonlinear-vibes/heimdall-eval` — Not counted: no relevant second file located in this pass.
- `divu050704/langgraph-evaluator-webapp` — Not counted: no relevant second file located in this pass.
- `EllAchE/agent-evals` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `itsbakr/arabic-ai-agents-evals` — Not counted: selected test file checks provider configuration, not agent evaluation criteria.
- `dishanikam12/agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `mohanhn5/AgentEval` — Not counted: no relevant second file located in this pass.
- `ManishBarath/Agent-Evaluation-Framework` — Not counted: no relevant second file located in this pass.
- `Aryansh-kr/Agentic-Evaluation-Framework` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `mavericksolutions7/agentic-evaluation-framework` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `SUNDSCRIB3/redteam_harness` — Not counted: selected file is a generic vulnerability disclosure policy.
- `divu050704/langgraph-evaluator` — Not counted: no relevant second file located in this pass.
- `ermemon12/agentic-evaluation-framework` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `rlicht-digc/agentic-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `rupaksgit/agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `linz21/agent_evaluation_framework` — Not counted: no relevant second file located in this pass.
- `mastermunir/agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `gokulan006/Agent-Evaluation-Framework` — Not counted: no relevant second file located in this pass.
- `ColeLohman/agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `Shivansh1123/Agentic-evaluation-framework` — Not counted: selected file is installation quickstart.
- `divyagandhi16/Agentic_evaluation_framework` — Not counted: no relevant second file located in this pass.
- `paraskoli/agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `gprothia/evaluationFwk` — Not counted: no relevant second file located in this pass.
- `ratan/cpu-benchmark-agent` — Not counted: benchmark is for CPU inference performance, not prompt or agent quality.
- `litalrokach/crm-agentic-evaluation-framework` — Not counted: selected file is an agent registry configuration, not evaluation guidance.
- `mayurpsolapure-cloud/Autonomous-Agent-Evaluation-Framework` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `shanasimonaidev87/ai-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `ZeekrBaha/eval-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `nikhildesilva-squareai/starter-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `G-Aleksey/ai-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `mich-ch/ai-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.

## Candidate screening log (not counted as inspected repositories), continued

- `SUJAYMACHA/ai-agent-evaluation-framework` — Not counted: selected checklist is project setup/security status, not evaluation criteria.
- `fatimagama20/mcp-agent-evaluation-framework` — Not counted: selected manual test demonstrates a sample workflow, not evaluation design.
- `gsavla6-hue/ai-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `amitaging/Multi-Agentic-Evaluation-Framework` — Not counted: no relevant second file located in this pass.
- `ashokmanohar-ai/ai-agent-evaluation-framework` — Not counted: selected second file is a generic security disclosure policy.
- `Ceto-Kim/coding-agent-evaluation-framework` — Not counted: selected `AGENTS.md` is a domain-specific coding-agent system prompt.
- `mnaseeresga-cyber/llm-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `saidattaputta/mini-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `redomorph/poker-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `manish1546-hub/AI-Agent-Evaluation-Framework` — Not counted: no relevant second file located in this pass.
- `FuturOneAI/ai-agent-evaluation-framework` — Not counted: no relevant second file located in this pass.
- `MuzammalAnwar/RAG-Agent-Evaluation-Framework` — Not counted: no relevant second file located in this pass.
- `rushi-12320/lumen` — Not counted: selected test only verifies cloud flows run in a subprocess, not evaluation criteria.
- `Veeky-kumar/SpanRail` — Not counted: selected test checks chart-formatting utilities, unrelated to evaluation content.
- `Srikanthkn0/llm-observability-platform` — Not counted: no relevant second file located in this pass.
- `JhaKartik376/modelsights` — Not counted: selected evaluation worker file is an empty placeholder.
- `sawantudayan/arize-llm-observability-evaluations` — Not counted: no relevant second file located in this pass.
- `RzcharDx/vigil` — Not counted: selected Vitest config contains setup only, not evaluation criteria.
- `Gideon-sam/TraceForge-LLM-Observability-Evaluation-Platform` — Not counted: no relevant second file located in this pass.
- `udaykumardontha-star/-PulseAI-LLM-Observability-Evaluation-Platform` — Not counted: no relevant second file located in this pass.
- `good123pranshu/nexus-rag` — Inaccessible: GitHub returned 404 for the README endpoint; not counted.
- `A-PachecoT/langfuse-v3-interactive-demo` — Not counted: selected `CLAUDE.md` is repository-specific SDK setup guidance.
- `DunngenMaster/LLM-finetuning` — Not counted: no relevant second file located in this pass.
- `ara-5/Production-LLMOps-Platform` — Not counted: no relevant second file located in this pass.

## Final candidate screening results (not counted as inspected repositories)

- `MAX5271/LLM-Observability-and-Eval-Platform` — README and `DESIGN.md` were read, but the second file covers interface/visual design rather than LLM evaluation or prompt design; not counted.
- `api-evangelist/comet` — README and repository tree were screened, but no relevant second source, documentation, or design file was located; not counted.

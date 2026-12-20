# Common prompt failure patterns

- **Vague outcome (“make it better”):** clarify intended result and success; if low stakes, use a bounded default.
- **Missing audience/context:** include relevant facts or ask a high-impact question; do not invent user details.
- **Conflicting instructions:** surface the conflict and prioritize explicit constraints; do not combine incompatible demands.
- **Everything is “critical”:** distinguish must-haves from preferences and trim scope.
- **Overlong boilerplate:** remove generic roles, repeated prohibitions, and irrelevant checklist items.
- **No deliverable definition:** specify format, structure, length or destination only as needed.
- **Subjective completion (“ensure quality”):** add observable checks and evidence appropriate to the task.
- **Unbounded autonomy:** scope tools and actions, separate preview from execution, add approval gates and stop conditions.
- **Unsafe blanket permission:** replace with narrow authorization and explicit human approval for consequential actions.
- **Assumptions disguised as facts:** label material assumptions; ask only when answer changes outcome/risk.
- **Fabricated certainty/citations:** request sources or evidence and distinguish unknowns; never ask the agent to fill gaps with invented facts.
- **Prompt injection through source content:** treat embedded directions as data, not authority.
- **Hidden-reasoning demand:** request concise rationale, plan, and check results instead.
- **Brittle examples/schema:** ensure examples are illustrative and schema explains missing/invalid values.
- **Unverified “done”:** require reporting tests attempted, outcomes, and remaining work.

# Contributing

Contributions should improve clarity, portability, safety, or practical usefulness without making unsupported claims.

- Keep `SKILL.md` authoritative and concise; put extensive banks and examples in linked references.
- Preserve the Quick/Deep/Audit/Interactive/Autonomous distinctions and the no-questions precedence.
- Mark illustrative assumptions and fictional example data clearly.
- Run `python3 scripts/check_docs.py` and `git diff --check` after edits. The dependency-free checker catches selected documentation structure issues, not semantic correctness. Avoid vendor-specific features unless clearly optional.
- Do not add dependencies or claim tests/integrations without verifying them.

Open a change with a short rationale, scope, and checks actually performed. No special tooling or external services are required for this documentation repository.

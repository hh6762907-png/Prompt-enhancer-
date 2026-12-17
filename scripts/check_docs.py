#!/usr/bin/env python3
"""Dependency-free structural checks for this Markdown-first repository."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
MARKDOWN = sorted(ROOT.rglob("*.md"))


def heading_slug(line: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", line.lstrip("#").strip().lower())
    text = re.sub(r"[^\w -]", "", text).replace(" ", "-")
    return re.sub(r"-+", "-", text)


def check_links(path: Path, text: str) -> None:
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        relative, _, fragment = target.partition("#")
        destination = (path.parent / relative).resolve() if relative else path.resolve()
        if not destination.exists():
            ERRORS.append(f"{path.relative_to(ROOT)}: missing link target {target}")
            continue
        if fragment and destination.suffix.lower() == ".md":
            headings = {
                heading_slug(line)
                for line in destination.read_text(encoding="utf-8").splitlines()
                if line.startswith("#")
            }
            if fragment not in headings:
                ERRORS.append(f"{path.relative_to(ROOT)}: missing fragment {target}")


def check_structure(path: Path, text: str) -> None:
    rel = path.relative_to(ROOT)
    if not text.endswith("\n"):
        ERRORS.append(f"{rel}: missing final newline")
    if len(re.findall(r"^```", text, re.MULTILINE)) % 2:
        ERRORS.append(f"{rel}: unbalanced fenced code blocks")

    table_rows: list[tuple[int, int]] = []
    for number, line in enumerate(text.splitlines(), start=1):
        if line.strip().startswith("|") and line.strip().endswith("|"):
            table_rows.append((number, line.count("|")))
        elif table_rows:
            if len({count for _, count in table_rows}) > 1:
                ERRORS.append(f"{rel}: inconsistent table row widths near line {table_rows[0][0]}")
            table_rows = []
    if table_rows and len({count for _, count in table_rows}) > 1:
        ERRORS.append(f"{rel}: inconsistent table row widths near line {table_rows[0][0]}")


def main() -> int:
    for path in MARKDOWN:
        text = path.read_text(encoding="utf-8")
        check_links(path, text)
        check_structure(path, text)

    reference_index = ROOT / "references/README.md"
    if reference_index.exists():
        index = reference_index.read_text(encoding="utf-8")
        for reference in sorted((ROOT / "references").glob("*.md")):
            if reference.name != "README.md" and f"]({reference.name})" not in index:
                ERRORS.append(f"references/README.md: missing index entry for {reference.name}")
    else:
        ERRORS.append("references/README.md: missing reference index")

    rubric = (ROOT / "references/scoring-rubric.md").read_text(encoding="utf-8")
    weights = [int(value) for value in re.findall(r"\| [^|]+ \| (\d+)% \|", rubric)]
    if len(weights) != 7 or sum(weights) != 100:
        ERRORS.append(f"scoring rubric: expected seven weights totaling 100; got {weights}")

    for example in sorted((ROOT / "examples").glob("*.md")):
        if example.name == "README.md":
            continue
        text = example.read_text(encoding="utf-8")
        for block in re.findall(r"```text\n(.*?)\n```", text, re.DOTALL):
            for value in re.findall(r"\[([^]]+)\]", block):
                if value == "UNKNOWN" or value.startswith(("RUN_DATE:", "UNKNOWN:", "ASSUMPTION:")):
                    continue
                ERRORS.append(f"{example.relative_to(ROOT)}: unresolved prompt placeholder [{value}]")

    if ERRORS:
        print("Documentation checks failed:")
        print("\n".join(f"- {error}" for error in ERRORS))
        return 1
    print(
        f"PASS: {len(MARKDOWN)} Markdown files; links/fragments, final newlines, "
        "fences, table widths, reference index, rubric weights, and example placeholders."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

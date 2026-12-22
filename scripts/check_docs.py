#!/usr/bin/env python3
"""Dependency-free, intentionally partial checks for this Markdown repository.

Supports simple inline Markdown links, GitHub-style heading fragments, fenced
blocks using backticks or tildes, and pipe tables. This is not a full CommonMark
parser: nested link destinations, reference-style links, HTML-generated anchors,
and every GitHub slug edge case are outside scope. Run with --self-test for
focused parser-boundary tests.
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
MARKDOWN = sorted(ROOT.rglob("*.md"))
TEXT_SUFFIXES = {".md", ".py", ".txt", ".json", ".yml", ".yaml", ".toml"}
TEXT_FILENAMES = {".gitignore", "LICENSE"}


def without_fences(text: str) -> str:
    """Mask fenced blocks, preserving line numbers; handles ``` and ~~~ fences."""
    output: list[str] = []
    fence_char: str | None = None
    fence_size = 0
    for line in text.splitlines(keepends=True):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line.rstrip("\r\n"))
        if fence_char is None and match:
            fence_char, fence_size = match.group(1)[0], len(match.group(1))
            output.append("\n" if line.endswith("\n") else "")
            continue
        if fence_char is not None:
            if match and match.group(1)[0] == fence_char and len(match.group(1)) >= fence_size and not match.group(2).strip():
                fence_char = None
                fence_size = 0
            output.append("\n" if line.endswith("\n") else "")
        else:
            output.append(line)
    return "".join(output)


def heading_base(line: str) -> str:
    """Approximate GitHub's auto-heading ID for common plain/inline headings."""
    text = re.sub(r"^ {0,3}#{1,6}\s+", "", line).strip()
    text = re.sub(r"\s+#+\s*$", "", text)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"!?\[([^]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.lower()
    # GFM keeps underscores/hyphens; whitespace becomes hyphens; most punctuation is removed.
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"\s+", "-", text.strip())
    return re.sub(r"-+", "-", text)


def heading_ids(text: str) -> set[str]:
    visible = without_fences(text)
    counts: defaultdict[str, int] = defaultdict(int)
    result: set[str] = set()
    for line in visible.splitlines():
        if not re.match(r"^ {0,3}#{1,6}\s+", line):
            continue
        base = heading_base(line)
        suffix = counts[base]
        counts[base] += 1
        result.add(base if suffix == 0 else f"{base}-{suffix}")
    return result


def local_destination(source: Path, target: str) -> tuple[Path | None, str]:
    """Resolve simple local link target; return (path, fragment) or None on escape."""
    decoded = unquote(target)
    path_part, _, fragment = decoded.partition("#")
    destination = (source.parent / path_part).resolve() if path_part else source.resolve()
    try:
        destination.relative_to(ROOT)
    except ValueError:
        return None, fragment
    return destination, fragment


def check_links(path: Path, text: str) -> None:
    visible = without_fences(text)
    for target in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", visible):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        destination, fragment = local_destination(path, target)
        if destination is None:
            ERRORS.append(f"{path.relative_to(ROOT)}: link escapes repository root: {target}")
            continue
        if not destination.exists():
            ERRORS.append(f"{path.relative_to(ROOT)}: missing link target {target}")
            continue
        if fragment and destination.suffix.lower() == ".md":
            if fragment not in heading_ids(destination.read_text(encoding="utf-8")):
                ERRORS.append(f"{path.relative_to(ROOT)}: missing fragment {target}")


def unescaped_pipe_count(line: str) -> int:
    count = 0
    for index, char in enumerate(line):
        if char != "|":
            continue
        backslashes = 0
        cursor = index - 1
        while cursor >= 0 and line[cursor] == "\\":
            backslashes += 1
            cursor -= 1
        if backslashes % 2 == 0:
            count += 1
    return count


def check_structure(path: Path, text: str) -> None:
    rel = path.relative_to(ROOT)
    if not text.endswith("\n"):
        ERRORS.append(f"{rel}: missing final newline")
    if re.search(r"\r\n|\r", text):
        ERRORS.append(f"{rel}: CRLF or bare-CR newline found; use LF")
    for number, line in enumerate(text.splitlines(), start=1):
        if line.rstrip(" \t") != line:
            ERRORS.append(f"{rel}:{number}: trailing whitespace")

    fence_char: str | None = None
    fence_size = 0
    for number, line in enumerate(text.splitlines(), start=1):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence_char is None and match:
            fence_char, fence_size = match.group(1)[0], len(match.group(1))
        elif fence_char is not None and match and match.group(1)[0] == fence_char and len(match.group(1)) >= fence_size and not match.group(2).strip():
            fence_char = None
            fence_size = 0
    if fence_char is not None:
        ERRORS.append(f"{rel}: unclosed fenced code block")

    visible_lines = without_fences(text).splitlines()
    for index, line in enumerate(visible_lines):
        if line.strip():
            continue
        previous = next((visible_lines[pos] for pos in range(index - 1, -1, -1) if visible_lines[pos].strip()), "")
        following = next((visible_lines[pos] for pos in range(index + 1, len(visible_lines)) if visible_lines[pos].strip()), "")
        if (previous.strip().startswith("|") and previous.strip().endswith("|")
                and following.strip().startswith("|") and following.strip().endswith("|")):
            ERRORS.append(f"{rel}:{index + 1}: blank line splits a Markdown table")

    rows: list[tuple[int, int]] = []
    for number, line in enumerate(visible_lines, start=1):
        if line.strip().startswith("|") and line.strip().endswith("|"):
            rows.append((number, unescaped_pipe_count(line)))
        elif rows:
            if len({count for _, count in rows}) > 1:
                ERRORS.append(f"{rel}: inconsistent table row widths near line {rows[0][0]}")
            rows = []
    if rows and len({count for _, count in rows}) > 1:
        ERRORS.append(f"{rel}: inconsistent table row widths near line {rows[0][0]}")


def check_indexes() -> None:
    for folder in ("references", "examples", "templates"):
        index_path = ROOT / folder / "README.md"
        if not index_path.exists():
            ERRORS.append(f"{folder}/README.md: missing index")
            continue
        text = without_fences(index_path.read_text(encoding="utf-8"))
        linked: set[Path] = set()
        for target in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path_part = unquote(target.split("#", 1)[0])
            destination = (index_path.parent / path_part).resolve()
            try:
                destination.relative_to(ROOT)
            except ValueError:
                continue
            linked.add(destination)
        for item in sorted((ROOT / folder).glob("*.md")):
            if item.name != "README.md" and item.resolve() not in linked:
                ERRORS.append(f"{folder}/README.md: missing index link for {item.relative_to(ROOT)}")


def check_rubric() -> None:
    rubric_path = ROOT / "references/scoring-rubric.md"
    weights = [int(value) for value in re.findall(r"\| [^|]+ \| (\d+)% \|", rubric_path.read_text(encoding="utf-8"))]
    if len(weights) != 7 or sum(weights) != 100:
        ERRORS.append(f"scoring rubric: expected seven weights totaling 100; got {weights}")


def check_example_placeholders() -> None:
    for example in sorted((ROOT / "examples").glob("*.md")):
        if example.name == "README.md":
            continue
        text = example.read_text(encoding="utf-8")
        for block in re.findall(r"```text\n(.*?)\n```", text, re.DOTALL):
            for value in re.findall(r"\[([^]]+)\]", block):
                if value == "UNKNOWN" or value.startswith(("RUN_DATE:", "UNKNOWN:", "ASSUMPTION:")):
                    continue
                ERRORS.append(f"{example.relative_to(ROOT)}: unresolved prompt placeholder [{value}]")


def run_self_tests() -> int:
    assert unescaped_pipe_count(r"| left \| inside | right |") == 3
    assert heading_ids("# Repeat\n# Repeat\n```md\n# Hidden\n```\n") == {"repeat", "repeat-1"}
    masked = without_fences("[visible](ok.md)\n```text\n[not a link](missing.md)\n```\n")
    assert "[visible](ok.md)" in masked and "[not a link]" not in masked
    source = ROOT / "README.md"
    inside, _ = local_destination(source, "SKILL.md#first-use")
    outside, _ = local_destination(source, "../../outside.md")
    assert inside == ROOT / "SKILL.md" and outside is None

    saved_errors = ERRORS.copy()
    ERRORS.clear()
    split_table = "# Table test\n\n| A | B |\n|---|---|\n\n| x | y |\n"
    check_structure(source, split_table)
    assert any("blank line splits a Markdown table" in error for error in ERRORS)
    ERRORS.clear()
    ERRORS.extend(saved_errors)
    print("PASS: checker self-tests (escaped pipes, duplicate headings, fenced-code exclusion, root boundary, split-table detection).")
    return 0


def main() -> int:
    if "--self-test" in sys.argv[1:]:
        return run_self_tests()
    for path in MARKDOWN:
        text = path.read_text(encoding="utf-8")
        check_links(path, text)
        check_structure(path, text)
    for path in sorted(ROOT.rglob("*")):
        if path.is_file() and (path.suffix.lower() in TEXT_SUFFIXES or path.name in TEXT_FILENAMES):
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if re.search(r"\r\n|\r", text):
                ERRORS.append(f"{path.relative_to(ROOT)}: CRLF or bare-CR newline found; use LF")
            for number, line in enumerate(text.splitlines(), start=1):
                if line.rstrip(" \t") != line:
                    ERRORS.append(f"{path.relative_to(ROOT)}:{number}: trailing whitespace")
    check_indexes()
    check_rubric()
    check_example_placeholders()

    if ERRORS:
        print("Documentation checks failed:")
        print("\n".join(f"- {error}" for error in ERRORS))
        return 1
    print(
        f"PASS: {len(MARKDOWN)} Markdown files; supported links/fragments, root boundary, "
        "newlines, fences, tables, indexes, rubric weights, and example placeholders."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

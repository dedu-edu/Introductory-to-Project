"""Markdown текстээс ```python блок гаргах (Page.body_md доторх жишээнд)."""

from __future__ import annotations

import re
from dataclasses import dataclass

OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})\s*([\w+-]*)")
OUTPUT_PREFIX = "# Гаралт:"
SKIP_MARK = "# skip-run"


@dataclass(frozen=True)
class MarkdownBlock:
    code: str
    line: int
    skip: bool

    @property
    def expected_output(self) -> str | None:
        rows = []
        for raw in self.code.splitlines():
            text = raw.strip()
            if text.startswith(OUTPUT_PREFIX):
                rest = text[len(OUTPUT_PREFIX):]
                rows.append(rest[1:] if rest.startswith(" ") else rest)
        return "\n".join(rows) if rows else None


def python_blocks(text: str) -> list[MarkdownBlock]:
    blocks: list[MarkdownBlock] = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        match = OPEN_RE.match(lines[index])
        if not match:
            index += 1
            continue
        fence, lang, start = match.group(1), match.group(2), index
        index += 1
        body = []
        while index < len(lines) and not lines[index].strip().startswith(fence):
            body.append(lines[index])
            index += 1
        index += 1
        if lang == "python":
            blocks.append(
                MarkdownBlock("\n".join(body) + "\n", start + 1, any(r.strip().startswith(SKIP_MARK) for r in body))
            )
    return blocks

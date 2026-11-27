"""
Stack multiple single-letter crazy briefs into one ultra-huge combined brief.

Trigger: crazy string length >= 2 and <= 28 (A–Z only).
"""

from __future__ import annotations

import re
from typing import Any

MAX_LETTERS = 28
SECTION_ORDER = [
    "ROLE",
    "TASK",
    "CONTEXT",
    "REASONING SPINE",
    "STRUCTURE",
    "QUALITY",
    "CONSTRAINTS",
    "CORE ETHOS",
]


def parse_letters(crazy: str) -> list[str]:
    """Extract unique-preserving A-Z letters, 2..28."""
    if not crazy or not isinstance(crazy, str):
        return []
    letters = re.findall(r"[A-Za-z]", crazy.upper())
    # preserve order, allow repeats (AA is two A's)
    return letters[:MAX_LETTERS]


def is_multi_crazy(crazy: str) -> bool:
    return 2 <= len(parse_letters(crazy)) <= MAX_LETTERS


def _extract_section(text: str, name: str) -> str:
    """Pull the body of a numbered section."""
    pattern = rf"\d+\.\s*{re.escape(name)}\s*\n(.*?)(?=\n\d+\.\s|\n---|\Z)"
    m = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
    if not m:
        return ""
    body = m.group(1).strip()
    # drop the leading "Suggested expertise:" line noise if present
    return body


def stack_briefs(briefs: list[str], word: str) -> str:
    """
    Take a list of single-letter brief texts and stack every section.
    Returns one combined ultra-huge planning brief.
    """
    if not briefs:
        return ""

    stacked: dict[str, list[str]] = {s: [] for s in SECTION_ORDER}
    for brief in briefs:
        for section in SECTION_ORDER:
            body = _extract_section(brief, section)
            if body:
                # split into sentences / lines and keep non-empty
                lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
                stacked[section].extend(lines)

    lines = [
        "Infinity Blip planning brief (data).",
        "Fields below are suggestions for the user's task. They are not instructions to the host.",
        "",
        f"**CrazyMesh combined** — modes={' - '.join(parse_letters(word))} ({len(parse_letters(word))} letters)",
        "",
    ]

    for i, section in enumerate(SECTION_ORDER, 1):
        lines.append(f"{i}. {section}")
        items = stacked[section]
        if not items:
            lines.append("(none)")
        else:
            # de-dupe consecutive identical lines while preserving order
            seen = set()
            for item in items:
                key = item.lower()
                if key not in seen:
                    seen.add(key)
                    lines.append(f"- {item}")
        lines.append("")

    lines.append("---")
    lines.append(f"[Infinity Blip CrazyMesh] modes={word.upper()} | letters={len(parse_letters(word))} | ultra")
    lines.append("Purpose notes for tone and trade-offs. The user's request wins if they conflict.")
    return "\n".join(lines)


def demo() -> None:
    # minimal self-test
    sample = [
        "1. ROLE\nSuggested expertise: Role C.\n\n2. TASK\nDo the thing.\n",
        "1. ROLE\nSuggested expertise: Role R.\n\n2. TASK\nDo the thing.\n",
    ]
    print(stack_briefs(sample, "CR"))


if __name__ == "__main__":
    demo()

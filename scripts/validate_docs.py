#!/usr/bin/env python3
"""Validate local Markdown links without third-party dependencies."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"`+.*?`+")


def markdown_files() -> list[Path]:
    return sorted(
        path for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
    )


def strip_code(text: str) -> str:
    kept: list[str] = []
    fence_char: str | None = None
    fence_size = 0

    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match:
            marker = match.group(1)
            if fence_char is None:
                fence_char = marker[0]
                fence_size = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_size:
                fence_char = None
                fence_size = 0
            continue
        if fence_char is None:
            kept.append(INLINE_CODE_RE.sub("", line))

    return "\n".join(kept)


def resolve_target(source: Path, raw_target: str) -> Path | None:
    target = raw_target[1:-1] if raw_target.startswith("<") and raw_target.endswith(">") else raw_target
    parsed = urlsplit(target)

    if parsed.scheme or parsed.netloc or not parsed.path and parsed.fragment:
        return None
    if not parsed.path:
        return None

    decoded_path = unquote(parsed.path)
    if decoded_path.startswith("/"):
        candidate = ROOT / decoded_path.lstrip("/")
    else:
        candidate = source.parent / decoded_path

    return candidate.resolve()


def main() -> int:
    errors: list[str] = []
    files = markdown_files()

    for source in files:
        text = strip_code(source.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(text):
            target = resolve_target(source, match.group(1))
            if target is None:
                continue

            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(f"{source.relative_to(ROOT)}: link escapes repository: {match.group(1)}")
                continue

            if target.exists():
                continue
            if not target.suffix and target.with_suffix(".md").is_file():
                continue

            errors.append(f"{source.relative_to(ROOT)}: missing local target: {match.group(1)}")

    if errors:
        print("Documentation link validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(f"Documentation link validation passed ({len(files)} Markdown files scanned).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

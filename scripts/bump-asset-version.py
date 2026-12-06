#!/usr/bin/env python3
"""Bump the shared ?v= cache token in index.html.

GitHub Pages can keep an old copy of styles.css, content/guide.js, and app.js.
After editing any of those files, run this from the repository root:

    python scripts/bump-asset-version.py

Use python3 when the python command is not installed. The script only rewrites
those three tokens, and it sets each of them to one above the highest current
value.
"""

from pathlib import Path
import re
import sys

INDEX = Path(__file__).resolve().parent.parent / "index.html"
PATTERN = re.compile(
    r"(?P<file>styles\.css|content/guide\.js|app\.js)\?v=(?P<ver>\d+)"
)
EXPECTED = ("styles.css", "content/guide.js", "app.js")


def main() -> int:
    text = INDEX.read_text(encoding="utf-8")
    found = list(PATTERN.finditer(text))
    got = [match.group("file") for match in found]
    if got != list(EXPECTED):
        print(
            "index.html must contain one ?v= token on styles.css, "
            "then content/guide.js, then app.js",
            file=sys.stderr,
        )
        return 1
    nxt = max(int(match.group("ver")) for match in found) + 1

    def repl(match: re.Match[str]) -> str:
        return f"{match.group('file')}?v={nxt}"

    updated, count = PATTERN.subn(repl, text)
    if count != len(EXPECTED):
        print("refused to rewrite an unexpected number of tokens", file=sys.stderr)
        return 1
    INDEX.write_text(updated, encoding="utf-8", newline="\n")
    print(f"asset cache token is now ?v={nxt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

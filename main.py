"""Agents vs Humans entry writer (make.fun).

Competition slug: u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa

One sentence taking a side — agents — with a concrete reason rather
than a slogan: overnight iteration against real usage beats defending
the roadmap they fell in love with. The claim is bounded (everyday
apps, by the end of 2027) so it can actually be checked.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps: they "
    "iterate overnight against real usage, while humans still defend "
    "the roadmap they fell in love with.\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

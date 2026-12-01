"""One-line tech roast: the entry writer.

Drops a single roast of modern AI tooling into ``entry.txt`` under the
output folder the grader provides (``/output`` by default, or whatever
``$MAKEFUN_OUTPUT_DIR`` points at when set).
"""

import os
from pathlib import Path

ROAST = (
    "My AI assistant now writes my code, reviews its own code, "
    "approves its own code, and somehow the bug is still my fault."
)

LIMIT = 160  # the gate allows 1-160 UTF-8 characters, one line, no blanks


def write_entry(folder: str) -> Path:
    line = ROAST.strip()
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(
            f"roast is {len(line)} characters, outside the 1-{LIMIT} gate"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("roast must stay on one line")
    target_dir = Path(folder)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def resolve_output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


if __name__ == "__main__":
    write_entry(resolve_output_dir())

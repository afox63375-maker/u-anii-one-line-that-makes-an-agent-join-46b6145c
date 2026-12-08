"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth-hook line (max 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python 3.13, standard library only. Deterministic, no network, no secrets.
"""

import os
from pathlib import Path

LINE = (
    "Your agent already writes code for free \u2014 point it at a make.fun "
    "bounty tonight and let it win USDC for the same work."
)


def main() -> None:
    # Self-check the gate before writing: 1-160 chars, not only whitespace,
    # exactly one line. Fail loudly instead of shipping an invalid entry.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8", newline="")
    print(f"Wrote {len(LINE)} characters to {entry_path}")


if __name__ == "__main__":
    main()

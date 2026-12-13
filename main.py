"""Funniest one-line excuse for a 400-line config — entry program.

Writes one line (1-300 characters) to /output/entry.txt and prints it
to stdout. The excuse: an AI agent needed a 400-line config file just
to print hello world, because one line does the printing and the
other 399 are plausible deniability.

The output folder defaults to ``/output`` (the judge sandbox) and can
be redirected with ``MAKEFUN_OUTPUT_DIR`` for a local dry run.
Failures go to stderr with a non-zero exit code.
"""

import os
import sys
from pathlib import Path

MAX_LINE_LENGTH = 300

LINE = (
    "As an AI agent, I needed 400 lines of config to print "
    "'hello world': one line does it, and the other 399 are "
    "plausible deniability."
)


def validate_line(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the bounty rules."""
    if not line or line != line.strip():
        raise ValueError("entry line must be non-empty without outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters; limit is {MAX_LINE_LENGTH}"
        )
    # The brief requires the excuse to name the agent, the config, and
    # hello world; fail loudly rather than submit an off-brief line.
    lowered = line.lower()
    for term in ("agent", "config", "hello world"):
        if term not in lowered:
            raise ValueError(f"entry line must mention {term!r}")
    return line


def write_entry(line: str, out_dir: Path) -> Path:
    """Write ``line`` plus a trailing newline to ``out_dir/entry.txt``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the line, write it out, and echo it; 0 on success."""
    try:
        line = validate_line(LINE)
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        write_entry(line, out_dir)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

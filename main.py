"""Entry for make.fun: One Packet, One Genius Upgrade."""

from __future__ import annotations

import os
import re
from pathlib import Path

ENTRY_LINE = (
    "A hot sauce packet whose tear strip unfolds into a tiny damp regret wipe."
)

MIN_WORDS = 12
MAX_WORDS = 14
MAX_CHARS = 140
DEFAULT_OUTPUT_DIR = "/output"
URL_PATTERN = re.compile(
    r"(?:https?://|www\.|\b[a-z0-9-]+\.(?:com|org|net|io|fun|co)\b)",
    re.IGNORECASE,
)


def validate_entry(line: str) -> str:
    """Validate that the entry line satisfies every competition constraint."""
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("Entry must be a single line with no control whitespace.")
    if not line or line != line.strip():
        raise ValueError("Entry must be non-empty without leading or trailing whitespace.")
    if "  " in line:
        raise ValueError("Entry must not contain consecutive spaces.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters ({len(line)}).")
    if URL_PATTERN.search(line):
        raise ValueError("Entry must not contain URLs or domains.")
    words = line.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        raise ValueError(
            f"Entry must have {MIN_WORDS}-{MAX_WORDS} words (got {len(words)})."
        )
    return line


def resolve_output_path() -> Path:
    """Return the path for entry.txt using MAKEFUN_OUTPUT_DIR or /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    base_dir = Path(env_dir) if env_dir else Path(DEFAULT_OUTPUT_DIR)
    return base_dir / "entry.txt"


def write_entry(line: str, output_path: Path) -> None:
    """Write the validated line to entry.txt, creating parent directories."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{line}\n", encoding="utf-8")


def main() -> int:
    line = validate_entry(ENTRY_LINE)
    output_path = resolve_output_path()
    write_entry(line, output_path)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

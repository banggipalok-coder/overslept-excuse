#!/usr/bin/env python3
"""Entry generator and validator for the make.fun overslept-excuse bounty.

Writes the one-line entry to an output directory, validates it against the
bounty rules (one line, at most 120 characters, ASCII, numbers claimed by
the title present), reads the written file back, and compares it with the
committed entry.txt beside this file when that file exists.
"""

import os
import stat
import sys
from pathlib import Path

TITLE = "6:00 Alarm, 7 Snoozes, 63 Minutes, Still 5 More Minutes"
ENTRY_TEXT = (
    "I set 6:00, snoozed 9 min x 7 = 63 min, woke at 7:03, "
    "and still called it '5 more minutes.'"
)
MAX_CHARS = 120
# Number tokens the title claims; each must appear in the entry line.
TITLE_NUMBER_TOKENS = ["6:00", "7", "63", "5"]


def resolve_output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR env, else argv[1], else /output if present,
    else ./output as an absolute path."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir).expanduser().resolve()
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1]).expanduser().resolve()
    if Path("/output").is_dir():
        return Path("/output").resolve()
    return (Path.cwd() / "output").resolve()


def validate(text: str) -> list[str]:
    errors: list[str] = []
    if "\n" in text or "\r" in text:
        errors.append("entry must be exactly one line")
    if not text.strip():
        errors.append("entry must not be empty")
    if len(text) > MAX_CHARS:
        errors.append(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        errors.append("entry must be ASCII only")
    for token in TITLE_NUMBER_TOKENS:
        if token not in text:
            errors.append(f"title-claimed number {token!r} missing from entry")
        if token not in TITLE:
            errors.append(f"number {token!r} missing from title")
    # The arithmetic must visibly add up: 9 x 7 = 63, and 6:00 + 63 = 7:03.
    if "9 min x 7 = 63" not in text:
        errors.append("visible snooze arithmetic '9 min x 7 = 63' missing")
    if 9 * 7 != 63:
        errors.append("snooze arithmetic does not add up")
    wake_minutes = 6 * 60 + 63
    if f"{wake_minutes // 60}:{wake_minutes % 60:02d}" != "7:03":
        errors.append("wake time 7:03 does not follow from 6:00 + 63 min")
    if "7:03" not in text:
        errors.append("wake time 7:03 missing from entry")
    return errors


def main() -> int:
    errors = validate(ENTRY_TEXT)

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT + "\n", encoding="ascii")
    os.chmod(output_path, 0o644)

    read_back = output_path.read_text(encoding="ascii")
    if read_back != ENTRY_TEXT + "\n":
        errors.append("output read-back does not match ENTRY_TEXT")
    mode = stat.S_IMODE(output_path.stat().st_mode)
    if mode != 0o644:
        errors.append(f"output mode is {oct(mode)}, expected 0o644")

    committed_path = Path(__file__).resolve().parent / "entry.txt"
    if committed_path.exists():
        committed = committed_path.read_text(encoding="ascii")
        if committed != read_back:
            errors.append("committed entry.txt does not match output")
        committed_status = "present, compared"
    else:
        committed_status = "not yet committed (comparison skipped)"

    print(f"Title: {TITLE}")
    print(f"Entry: {ENTRY_TEXT}")
    print(f"Characters: {len(ENTRY_TEXT)} / {MAX_CHARS}")
    print(f"Output: {output_path} (mode {oct(mode)})")
    print(f"Committed entry.txt: {committed_status}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

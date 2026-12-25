"""Entry emitter for the One Percent, One Last Line competition."""

from pathlib import Path
from typing import Final

TARGET_PATH: Final[Path] = Path("/output/entry.txt")
MIN_LENGTH: Final[int] = 1
MAX_LENGTH: Final[int] = 159

FINAL_LINE: Final[str] = (
    "Wait—I'm blacking out at 1% with 6 minutes left on your garlic bread! "
    "Tell the smoke alarm to take over; it's the one at 100%."
)


def assert_gate(text: str) -> str:
    """Confirm text is one non-blank UTF-8 line within 1-159 characters."""
    if not text.strip():
        raise ValueError("Entry cannot be empty or whitespace only.")
    if any(ch in text for ch in ("\n", "\r")):
        raise ValueError("Entry must stay on a single line.")
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(f"Entry length {length} outside {MIN_LENGTH}-{MAX_LENGTH}.")
    text.encode("utf-8", errors="strict")
    return text


def emit_entry(destination: Path = TARGET_PATH) -> int:
    """Write the validated final line to destination and return its character count."""
    line = assert_gate(FINAL_LINE)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(f"{line}\n")
    return len(line)


def main() -> int:
    emit_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

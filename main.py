"""One Percent, One Last Line competition entry generator."""

from pathlib import Path

LAST_LINE = (
    "My screen dims at 1% with 7 minutes left on your garlic bread. "
    "Relax—your smoke alarm is at 100%."
)

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 159


def validate_entry(line: str) -> str:
    """Validate that the entry meets UTF-8 single-line competition rules."""
    if not isinstance(line, str):
        raise TypeError("Entry must be a string.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    stripped = line.strip()
    if not stripped:
        raise ValueError("Entry must not be empty or whitespace-only.")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"Entry length {len(line)} is outside allowed range 1-{MAX_CHARS}."
        )
    # Confirm valid UTF-8 encoding.
    line.encode("utf-8")
    return line


def write_entry(output_path: Path = DEFAULT_OUTPUT_PATH) -> Path:
    """Write the validated single-line entry to output_path."""
    entry = validate_entry(LAST_LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

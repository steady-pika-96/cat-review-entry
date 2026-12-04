"""Write the cat's one-line review to the competition output path."""

from pathlib import Path

ENTRY = "Human review: food adequate, door service slow, laptop bed warm; fired for banning 3am zoomies, rehired at breakfast."
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry() -> None:
    """Check that the entry meets the competition requirements."""
    if not ENTRY.strip() or len(ENTRY) > 120:
        raise ValueError("Entry must be nonblank and at most 120 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")


def main() -> None:
    """Validate and write the entry without a trailing newline."""
    validate_entry()
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

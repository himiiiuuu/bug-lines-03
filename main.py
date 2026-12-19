"""Self-Incriminating Bug Lines entry: write the one line to /output/entry.txt."""

from pathlib import Path

TEXT = "Undo won't unsend my 2 a.m. email calling my boss 'Dad' — signed 'love you'"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Exact text, no trailing newline: 75 characters, within the 1-200 gate.
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write one short, funny excuse for being late to work.

The program is deterministic: it always writes the same single line.
It creates /output if needed and writes the line as UTF-8 text.
"""

from pathlib import Path

LINE = (
    "I was late because I got stuck behind a funeral procession "
    "for a traffic cone, and overtaking felt disrespectful."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Entry for 'Santa's Funniest Excuse for the Wrong Gift'.

Writes the excuse to the contest output path. The entry must be 1-200
characters of UTF-8 text, so it is validated before writing.
"""

from pathlib import Path

ENTRY = (
    "In my defense, the reindeer swapped my reading glasses for snow "
    "globes, and after midnight every chimney looked like the Hendersons'."
)
MAX_CHARS = 200


def main() -> None:
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must have no edge whitespace")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    for out in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()

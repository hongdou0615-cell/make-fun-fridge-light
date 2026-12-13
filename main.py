"""Fridge-light entry for the make.fun bounty.

The narrator is the fridge light, awake at 3 a.m. while someone
quietly raids a sibling's labeled dumplings and lets the dog take
the blame by morning. This program writes that chosen one-line
entry, followed by a trailing newline, to /output/entry.txt,
creating the output directory first if it does not exist yet.
"""

from pathlib import Path

ENTRY = (
    "3 a.m.: he's eating his sister's labeled dumplings "
    "'so they don't expire,' and by breakfast the dog will take "
    "the fall. I saw nothing; I lit the crime scene."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Fridge-light one-liner for the make.fun bounty.

Spoken by the fridge light at 3 a.m.: a concrete labeled leftover,
the excuse whispered mid-bite, who gets blamed at breakfast, and a
final turn on the light switching off. 152 characters, under the
kit's 160-character cap.

Deterministic and offline: writes the single entry line to the
kit-specified output path, creating the directory if needed.
"""

from pathlib import Path

LINE = (
    "3 a.m.: he's fork-deep in Maya's labeled tiramisu, whispering "
    "'she'd want it eaten fresh' — at breakfast he'll blame Dad. "
    "I'll go dark; his alibi won't."
)

# Kit-specified output path; the gate reads exactly this file.
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

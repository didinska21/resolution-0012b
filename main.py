"""resolution-0012b — the resolution I already broke, for make.fun.

Deterministic, stdlib-only. Writes the single entry line to
/output/entry.txt, falling back to ./output/entry.txt when /output
cannot be created, and prints the line to stdout.
"""

from pathlib import Path

ENTRY = "I resolved to be less petty in 2027; by 12:09 a.m. I'd ranked every Happy New Year text by arrival time in a spreadsheet."

# Competition gate: the resolution line must fit in 160 characters.
assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} > 160"


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

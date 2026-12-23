from pathlib import Path

ENTRY = "I resolved to be less petty in 2027; by 12:09 a.m. I'd ranked every Happy New Year text by arrival time in a spreadsheet."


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

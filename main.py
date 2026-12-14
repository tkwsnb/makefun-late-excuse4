from pathlib import Path

SETUP_CLAUSE = "Sorry I'm late: my keys hid in yesterday's coat"
PUNCHLINE_CLAUSE = "and the coat, enjoying the attention, refused to say which pocket."
ENTRY_TEXT = ", ".join((SETUP_CLAUSE, PUNCHLINE_CLAUSE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()

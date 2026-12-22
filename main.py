"""The printer speaks for itself, and it has been keeping receipts."""

import os

GRUDGE_STATEMENT = (
    "I jammed on page 2 because you only feed me deadlines, cheap paper, "
    "and a cartridge you shook like a maraca in March."
)


def spool_the_excuse() -> None:
    if not GRUDGE_STATEMENT.strip() or len(GRUDGE_STATEMENT) > 160:
        raise ValueError("printer excuse must be non-empty and within 160 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as tray:
        tray.write(GRUDGE_STATEMENT + "\n")
    print(GRUDGE_STATEMENT)


if __name__ == "__main__":
    spool_the_excuse()

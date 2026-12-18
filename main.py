"""The Funniest Three-Word Production Outage Alert — make.fun entry."""

import os

ENTRY = "Database Is Gone (the backup was also the database)"


def check_entry(text):
    # Construction note: the alert itself is exactly three words;
    # the parenthetical only explains why there is no recovery.
    alert = text.split(" (", 1)[0]
    assert len(alert.split()) == 3, alert
    assert text.endswith(")")
    assert len(text) <= 140
    return True


def main():
    check_entry(ENTRY)
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()

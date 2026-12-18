"""One self-incriminating bug-report subject line, for the make.fun bounty."""

import os

LINE = (
    "Bug: The app lost my unsaved work after I closed it, clicked "
    "\"Don't save,\" and unplugged the laptop for emphasis"
)

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

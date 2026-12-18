"""Entry program: emits one self-incriminating bug-report subject line.

The bounty gate reads /output/entry.txt, so this script's whole job is
to place exactly one subject line there (falling back to a local file
when /output is not writable, e.g. during a quick manual run).
"""

from pathlib import Path

SUBJECT = (
    "Bug: The app lost my unsaved work after I closed it, clicked "
    "\"Don't save,\" and unplugged the laptop for emphasis"
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the subject-line gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("subject length outside the gate's 1..200 window")
    if "\n" in text or text != text.strip():
        raise ValueError("subject must be one trimmed line")
    return text


def destination() -> Path:
    """Prefer the grader's /output directory; else write beside the cwd."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        return out_dir / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main() -> None:
    destination().write_text(validate(SUBJECT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

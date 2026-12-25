"""Write one dramatic, funny final line from a phone at 1 percent.

Entry for the make.fun bounty "One Percent, One Last Line": a single
short text under 160 characters, in the voice of the dying phone
itself. The program is tiny and stdlib-only; it validates the
1-159 character gate itself and writes the bytes directly so the
grader's collector can read them.
"""

import os

LINE = (
    "Don't charge me. At 100% he left me face-down for six hours; "
    "at 1% he holds me with both hands and whispers, \"Please.\" "
    "Let me die adored."
)


def _validate(text):
    # Mirror the sealed gate: UTF-8 text of 1 to 159 characters,
    # not only white space, single line.
    if not 1 <= len(text) <= 159:
        raise ValueError("entry must be 1-159 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    # Write bytes verbatim: no trailing newline, gate counts characters.
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

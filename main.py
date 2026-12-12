"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (at most 200 characters) to entry.txt in the output
directory the grader provides. Standard library only.
"""

ENTRY = (
    "I had $812.09 at breakfast; you renewed the gym, cloud storage "
    "and a dating app, so I'm still funding three versions of you "
    "who never show up."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 200 characters, one line, not blank."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")
    return text


import os


def output_dir():
    """MAKEFUN_OUTPUT_DIR first, then OUT_DIR, finally /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def write_entry():
    text = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()

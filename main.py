"""Fortune Cookie Funnies for Engineers.

Entry for the make.fun bounty of the same name: the funniest
one-line fortune cookie message for a software engineer, at most
120 characters. The program writes that line to /output/entry.txt.

The line: your Friday deploy will go perfectly, and that is how
you will know it is a dream. Every engineer knows a flawless
Friday deploy does not happen awake, so the fortune's good news
cancels itself in the second breath. The prophecy sounds kind
until the last word takes it back.
"""

import os

# Two short sentences. The first is the fortune every engineer
# wants to hear; the second is the tell that none of it is real.
# "dream" sits last because it is the word the joke lands on.
PROMISE = "Your Friday deploy will go perfectly."
TELL = "This is how you will know it is a dream."

LINE = PROMISE + " " + TELL

MAX_CHARS = 120


def check(line: str) -> str:
    """The gate accepts 1 to 120 characters of real UTF-8 text."""
    text = line.strip()
    if not text:
        raise ValueError("line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("line must be at most 120 characters, got %d" % len(text))
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(check(LINE))


if __name__ == "__main__":
    main()

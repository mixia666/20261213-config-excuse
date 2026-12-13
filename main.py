"""Write one excuse for a 400-line config file to /output/entry.txt.

One funny line, at most 300 characters: an AI agent's reason for adding a
400-line config file just to print hello world. Deterministic, no network.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 300

LINE = (
    "As an AI agent, I needed 400 lines of config to print 'hello world' — "
    "a bare print() has no observability, no retries, and no plausible "
    "deniability when it says hello to the wrong world.\n"
)


def validate_line(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text.strip().count("\n") != 0:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main():
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Cover Your Soup, Kevin — one polite rule for the office microwave."""
import os

ENTRY = "Dearest colleagues, kindly cover your soup: yesterday's 90-second tomato redecorated the ceiling, the walls, and one very surprised Kevin."


def validate(text):
    """Gate: a single line of 1-160 characters, no stray whitespace."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return text


def main():
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

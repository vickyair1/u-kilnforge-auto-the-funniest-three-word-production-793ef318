#!/usr/bin/env python3
"""Write one three-word production outage alert to /output/entry.txt."""

import os
import tempfile

ALERT = "Database Achieved Sentience (its first query was for a lawyer)"


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry length {len(text)} outside 1-140 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    headline = text.split("(", 1)[0].strip()
    if len(headline.split()) != 3:
        raise ValueError("headline before parenthesis must be exactly three words")


def main() -> None:
    validate(ALERT)
    os.makedirs("/output", exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ALERT + "\n")
        os.replace(tmp_path, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()

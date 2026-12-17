#!/usr/bin/env python3
"""Print a three-word production outage alert with a parenthetical reason."""

import os

ALERT = "Everything Is Fire (the intern found kubectl)"


def check(alert: str) -> None:
    # Gate: one line of 1-140 characters, not only whitespace.
    assert 1 <= len(alert) <= 140, "alert must be 1-140 characters"
    assert alert.strip(), "alert must not be only whitespace"
    assert "\n" not in alert, "alert must be a single line"
    # Form: exactly three words, then a parenthetical reason.
    head, sep, tail = alert.partition(" (")
    assert sep and tail.endswith(")"), "alert needs a parenthetical reason"
    assert len(head.split()) == 3, "alert head must be exactly three words"


def main() -> None:
    check(ALERT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")
    # Read back what the scorer will see and verify it byte for byte.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ALERT + "\n", "entry.txt does not match the alert"
    print(ALERT)


if __name__ == "__main__":
    main()

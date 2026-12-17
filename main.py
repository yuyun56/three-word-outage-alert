"""The Funniest Three-Word Production Outage Alert.

Prints one line, at most 140 characters: a three-word production outage
alert followed by a brief parenthetical reason, and writes the same line
to /output/entry.txt for the grader. Standard library only.
"""

import os

# Three words of alert, then the human cost: nobody deploys on a Friday
# and expects the on-call to survive the weekend unchanged.
LINE = "Friday Deploy Detected (the on-call engineer just updated their will)"


def validate(line):
    """Form first: one line, <=140 chars, exactly three words before '('."""
    if "\n" in line or not line.strip():
        raise ValueError("alert must be a single non-empty line")
    if len(line) > 140:
        raise ValueError(f"alert is {len(line)} characters, over the 140 cap")
    alert, sep, reason = line.partition(" (")
    if not sep or not reason.endswith(")"):
        raise ValueError("alert needs a parenthetical reason")
    if len(alert.split()) != 3:
        raise ValueError(f"alert must be three words, got: {alert!r}")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass  # stdout still carries the line if /output is unavailable
    print(line)


if __name__ == "__main__":
    main()

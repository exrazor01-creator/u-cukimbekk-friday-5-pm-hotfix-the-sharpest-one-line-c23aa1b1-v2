"""Friday 5 PM hotfix commit line writer.

Builds the one-line commit subject for the hotfix, runs it through
the competition gate (one line, 1-100 characters), and writes it to
the file named by OUTPUT_PATH (default /output/entry.txt) without a
trailing newline. Pure standard library only.
"""

import os
import sys

LINE = "hotfix: revert the 5pm deploy that broke prod; prod is back, I'm going home"

LIMIT = 100


def problems(line):
    found = []
    if not line.strip():
        found.append("line is blank")
    if line != line.strip():
        found.append("line has leading or trailing space")
    if any(ord(c) < 32 for c in line):
        found.append("line holds a control character")
    if "\n" in line or "\r" in line:
        found.append("line must not contain a line break")
    if len(line) > LIMIT:
        found.append("line is %d chars, limit is %d" % (len(line), LIMIT))
    return found


def main():
    bad = problems(LINE)
    if bad:
        for item in bad:
            print("error: " + item, file=sys.stderr)
        return 1
    dest = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as out:
        out.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

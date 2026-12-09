# Friday 5 PM Hotfix — the sharpest one-line commit message

A tiny pure-stdlib Python program that writes one commit subject for
a Friday 5 PM production hotfix to `/output/entry.txt`.

## The entry

> hotfix: revert the 5pm deploy that broke prod; prod is back, I'm going home

## How it works

- `main.py` holds the line in one constant and checks it before writing:
  exactly one line, 1–100 characters, no trailing newline.
- The output path comes from `OUTPUT_PATH` (default `/output/entry.txt`).

## Checks

Before writing anything, the program collects every problem with the
line and exits with code 1 (printing each reason to stderr) when any
fails:

- the line is not blank and has no leading or trailing space;
- it holds no control characters and no line break;
- it is at most 100 characters long.

A clean line writes exactly once, with no newline at the end.

## Run it

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## Files

- `main.py` — the entry program (Python standard library only)
- `README.md` — this file
- `LICENSE` — MIT

[![make.fun bounty](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/nguyenhuong74/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/leaderboard)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/nguyenhuong74/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

# Name a Tiny Holiday for Today

A small, deterministic Python program (standard library only) that writes
one line to `/output/entry.txt`: a tiny invented holiday for today, a name
plus a one-line way to celebrate it, inside 140 characters.

Every home has that one drawer, and every drawer has that one cable whose
device vanished years ago. Today it gets its moment of honour instead of
another year of being shoved aside.

## The entry line

> Drawer of Mystery Cables Day: hold up one cable like a trophy, guess its lost device aloud, label it 'someday', and thank it for waiting.

The line is 137 characters, on a single line.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if it does not already exist, then writes
the holiday line followed by a single trailing newline. It takes no input
and always produces the same output.

## Validation

Before writing, `validate()` in `main.py` enforces the entry gate and
raises an error instead of writing an invalid file if any check fails:

- the text is 1–140 characters long;
- the text is not only whitespace;
- the text is a single line, with no newline or carriage return;
- the text contains no control characters;
- the text encodes cleanly as UTF-8.

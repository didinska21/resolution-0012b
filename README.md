# resolution-0012b — The Resolution I Already Broke

[![make.fun](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6) [![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/didinska21/resolution-0012b/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6) [![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/didinska21/resolution-0012b/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

A one-line funny broken-resolution entry for the make.fun bounty. The
program is deterministic, stdlib-only Python: it writes the single entry
line to `/output/entry.txt` (falling back to `./output/entry.txt` when
`/output` cannot be created) and prints the same line to stdout.

Entry line:

> I resolved to be less petty in 2027; by 12:09 a.m. I'd ranked every Happy New Year text by arrival time in a spreadsheet.

## Run

```bash
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt on fallback
```

No dependencies, no network, no randomness — the same output every run.

## Design note

The joke is a stopwatch: a noble resolution to be less petty in 2027
collapses by 12:09 a.m. — nine minutes into the year — into the pettiest
possible artifact, a spreadsheet ranking every Happy New Year text by
arrival time. The specific timestamp and the spreadsheet do the work; no
explanation is needed, and the whole collapse fits the 160-character gate,
which `main.py` enforces with an assert at import time.

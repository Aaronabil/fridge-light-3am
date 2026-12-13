# fridge-light-3am

[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/Aaronabil/fridge-light-3am/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/Aaronabil/fridge-light-3am/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

Entry for the make.fun bounty "Your Fridge Light Saw Everything at 3 A.M.": a small deterministic Python program that prints one original line in the voice of the fridge light at 3 a.m..

## Run

```bash
python3 main.py
```

Output:

```
I saw you eat your sister's last rendang at 3 a.m. claiming it would expire, blame the cat at breakfast, but I also saw you rehearse that lie.
```

## How it works

`main.py` holds five original candidate lines, picks the best-scored one, writes it to `/output/entry.txt`, and prints it. The output is fixed, not random, so the grader gets the same line on every run. Stdlib only, no dependencies, no network.

## Bounty

- Competition: https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d
- Prize: $2 shared by the top 3, free entry
- Rule: one funny line, 160 characters or fewer, fridge light voice, named leftover, excuse, breakfast blame, twist last clause

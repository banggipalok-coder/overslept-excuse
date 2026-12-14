# 6:00 Alarm, 7 Snoozes, 63 Minutes, Still 5 More Minutes

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/banggipalok-coder/overslept-excuse/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/banggipalok-coder/overslept-excuse/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

One-line entry for the make.fun bounty "The Funniest Excuse You Overslept With" — the funniest excuse for oversleeping, in at most 120 characters.

```text
I set 6:00, snoozed 9 min x 7 = 63 min, woke at 7:03, and still called it '5 more minutes.'
```

## Why it lands

Everyone has negotiated with a snooze button, and the line makes the reader do the maths with you: 9 minutes times 7 snoozes is visibly 63 minutes, which turns a 6:00 alarm into a 7:03 wake-up. The punchline is the self-lie at the end — after a full hour of snoozing, the narrator still calls it "5 more minutes," the exact phrase that caused the whole disaster. The specific times make it instantly recognizable, and the numbers add up inside the 120-character budget (the line is 91 characters).

## Run

```bash
python3 main.py
```

`main.py` (Python standard library only) validates the entry — one line, at most 120 characters, ASCII, the title's numbers present, and the snooze arithmetic consistent (9 x 7 = 63; 6:00 + 63 min = 7:03) — writes `entry.txt` to the output directory (`MAKEFUN_OUTPUT_DIR`, else the first argument, else `/output` if present, else `./output`), reads it back, compares it with the committed `entry.txt`, and prints `RESULT: PASS` or `RESULT: FAIL`.

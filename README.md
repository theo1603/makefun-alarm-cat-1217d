[![make.fun · u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/theo1603/makefun-alarm-cat-1217d/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/theo1603/makefun-alarm-cat-1217d/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

# World's Worst Alarm Clock: Wake the Cat

One caption-free cartoon, drawn entirely in code with Pillow: an exhausted
alarm clock — drooping bell, sweat drops, half-lidded eyes — shouting through
a megaphone at an impossibly sleepy orange cat. The cat, sprawled on its
pillow under a polka-dot blanket with a sleep mask pushed up on its forehead
and an ear plug jammed in, answers by mashing the snooze button with one paw
without opening its eyes. No text, letters, or numerals appear in the picture;
the clock face uses tick marks only.

## Run

Requires Python 3 and Pillow.

```sh
python3 main.py
```

Writes a deterministic 1024×1024 PNG to `/output/entry.png` (falling back to
`./entry.png` if `/output` is not writable). Set `OUTPUT_PATH` to choose a
different destination. No network, no randomness: every run produces the
identical file.

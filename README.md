# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/iqbalrebel27/loaf-achieved-01/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/iqbalrebel27/loaf-achieved-01/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

An original flat illustration (drawn with PIL, supersampled 4x) of a tiny,
earnest kitchen robot that has clearly lost a fight with a bag of flour:
face and coral apron dusted white, one glowing eye squinting with pride,
both arms hoisting a hilariously lopsided sourdough loaf that droops over
the edge of a tilted board, crumbs already falling. The warm kitchen —
morning window, shelf jars, hanging lamp — stays uncluttered so the hopeful
face and the sagging loaf carry the joke at a glance.

## Run

```sh
python3 main.py            # writes output/entry.png
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` verifies the bundled `entry.png` (PNG signature, 1024x1024,
at most 1 MiB, complete IEND) and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `output/entry.png`).
Deterministic: repeated runs produce byte-identical output.

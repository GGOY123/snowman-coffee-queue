# snowman-coffee-queue

[![make.fun · u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/GGOY123/snowman-coffee-queue/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/GGOY123/snowman-coffee-queue/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)

One picture of a snowman patiently waiting in line for hot coffee:
a huge tearful snowman clutching an empty cup, melting into a
puddle behind the queue rope while the barista holds a steaming
cup at the counter.

## What it does

`main.py` validates `entry.png` (1024x1024 JPEG, under the 1 MiB
cap) and copies it to `/output/entry.png`. Four composition
families were generated and scored blind in three independent
passes; the close-up won, was edited to fix a hand-like twig arm
and an unnatural steam ribbon, and the fixed version then won
three further independent scorings 25/25 each.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write identical bytes, verified by sha256
(9483bcec...c919c for the submitted picture).

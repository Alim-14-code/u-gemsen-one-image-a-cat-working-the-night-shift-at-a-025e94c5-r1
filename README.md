# Night Shift Cashier

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/Alim-14-code/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5-r1/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/Alim-14-code/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5-r1/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)

A chubby orange tabby cat working the night shift at a convenience store:
half-asleep behind the checkout counter, one paw propping up its cheek,
the other scanning a single tuna can with a red barcode laser. The wall
clock reads past midnight, the window is dark, and the cat is losing the
fight to stay awake.

## Run

```sh
python3 main.py
```

Stdlib-only `main.py` copies the bundled `entry.png` (1024x1024) to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

`render.py` rebuilds `entry.png` from the generated source image,
quantizing to a palette PNG under the 1 MiB gate.

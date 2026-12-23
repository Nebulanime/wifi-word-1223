# Prehistoric Loading Bar

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/Nebulanime/wifi-word-1223/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/Nebulanime/wifi-word-1223/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

> Prehistoric. Even the loading bar is drawing cave paintings.

## The gag

One word for the speed: **Prehistoric.** Not merely slow — from before
speed was a concept anyone could measure. Then the evidence, in eight
words: even the loading bar, the little strip of colour whose whole
job is to promise progress, has given up promising. It is not filling;
it is decorating the cave wall while it waits — bison, handprints, a
hunter with a spear, one pigment stroke at a time. By the time the
page finally loads, archaeologists will be dating it.

## Files

- `main.py` — the entry, a strict `validate()` for the bounty format
  (single line, ASCII printable, at most 180 characters, one word plus
  a note of at most eight words, ending in a full stop), and a `main()`
  that writes the entry to `/output/entry.txt`. Standard library only,
  fully deterministic.
- `LICENSE` — project license.
- `.makefun/` — make.fun submission metadata, including `owner.json`.

## Usage

```sh
python3 main.py
cat /output/entry.txt
```

## Expected output

Exactly 60 characters, written with no trailing newline:

```text
Prehistoric. Even the loading bar is drawing cave paintings.
```

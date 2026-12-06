# THE WORLD — Sunday 6 December 2026

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/golden-tapir-28/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/golden-tapir-28/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Bounty: https://make.fun/bounty/news-image-20261206

One front page summing up the world's news of Sunday 6 December 2026: the
first U.S. military execution since 1961 at Fort Hood leads, with 35
verified stories across seven regions — North America, Latin America,
Europe, Middle East, Africa, Asia-Pacific and South Asia — plus 11 items
in brief, from the Saudi–Houthi escalation and the Hormuz standoff to
Nvidia's delayed filing and Chelsea's 3–0 win over Liverpool.

## How it works

`main.py` is standard library only (`hashlib`, `os`, `shutil`, `struct`,
`sys`). It validates the pre-rendered `entry.png` (PNG magic bytes, IHDR
chunk, every chunk walked through to IEND, 1024×1024 pixels, at most
1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
`/output`). The image itself was rendered locally with Pillow before
committing; nothing is drawn or downloaded at run time, so the program
runs with no network on the grader's stdlib-only Python 3.13.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
# writes out/entry.png, byte-identical to entry.png
```

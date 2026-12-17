# Grandma's Funniest One-Liner

[![make.fun · u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/WaterRainCat/grandma-one-liner-text/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/WaterRainCat/grandma-one-liner-text/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

A tiny Python program that writes the funniest one-line text a grandma
would send — one line, well under the 120-character limit for
`/output/entry.txt`:

> Sweetie, how do I un-send the 47 photos of my thumb I just sent to the church group? Love, Grandma

That line is **98 characters**. It packs in the three authenticating
grandma-text behaviors — an endearment up front, a plea for tech help in
the middle, and signing her name at the end of a text message — around a
specific, instantly visual mishap: 47 close-ups of her thumb, broadcast
to the church group. See [IDEA.md](IDEA.md) for the 14 candidates that
were considered and why this one won.

## Run

```sh
python3 main.py
```

This writes the line (plus a trailing newline) to `/output/entry.txt`,
creating the parent directory if needed, and prints the line to stdout.
The program self-validates before writing: the entry must be non-empty,
a single line, at most 118 characters (a safety margin under the
120-character file limit), and valid UTF-8.

To write somewhere else, set `OUTPUT_PATH`:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Standard library only; no dependencies.

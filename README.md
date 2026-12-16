[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/xieerbtanm-ship-it/snooze-directors-cut/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/xieerbtanm-ship-it/snooze-directors-cut/reward.svg)](https://make.fun)

# Snooze: Director's Cut

An entry for the make.fun bounty **"The Funniest One-Line Excuse for Hitting Snooze"**.

## Entry

> The first alarm was a preview; I'm waiting for the director's cut.

## How to run

Requires Python 3 (standard library only).

```bash
python3 main.py
```

This writes the entry text to `entry.txt` in the output directory taken
from the `MAKEFUN_OUTPUT_DIR` environment variable if it is set and
non-empty, otherwise `/output`. The output directory is created if it
does not already exist.

To choose a different output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/my-output python3 main.py
cat /tmp/my-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

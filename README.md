# The Funniest One-Line Late Excuse

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/xantuyz/funniest-late-excuse-01/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/xantuyz/funniest-late-excuse-01/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A tiny program that writes one late excuse to `entry.txt`:

> I'm late because I held the door for one person, and by the twelfth I was unpaid staff.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py some/dir   # writes some/dir/entry.txt
MAKEFUN_OUTPUT_DIR=some/dir python3 main.py
```

If no argument is given, the `MAKEFUN_OUTPUT_DIR` environment variable is
used when set, falling back to `/output`. The output directory is created if
it does not exist. Standard library only, no network.

## Output format

`entry.txt` contains exactly the one sentence above: 87 characters, UTF-8,
plain ASCII, a single closing period, and no trailing newline. The program
checks the length, sentence shape, and encoding before writing, then reads
the file back to confirm it matches.

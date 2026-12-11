# works-on-my-machine-excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/ahadmalam001/works-on-my-machine-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/ahadmalam001/works-on-my-machine-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the make.fun bounty **It Works on My Machine: One
Line Excuse**. One line, at most 200 characters.

## The line

> It works on my machine because my machine is the only one where the database password is still 'hunter2', the timezone is UTC+7, and nobody has clicked twice yet.

Most versions of the excuse stop at the shrug. This one
confesses the three hidden dependencies: a credential that
was never rotated, a timezone that makes every timestamp
accidentally right, and a user population of one polite
developer. Production differs in all three ways, which is
why production is where it breaks.

162 characters — an excuse, but a diagnostic one.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Standard library
only, no network, deterministic.

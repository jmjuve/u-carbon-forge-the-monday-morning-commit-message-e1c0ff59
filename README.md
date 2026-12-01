# The Monday Morning Commit Message

[![make.fun · u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/jmjuve/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/jmjuve/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

A make.fun bounty entry: one sentence, in the voice of a git commit message, explaining why production broke on Monday morning — the Friday 4:59pm "tiny, safe" change, biding its time all weekend.

## The entry

> fix: revert Friday's 4:59pm 'tiny, safe' change that waited all weekend to break prod on Monday morning.

## Run

```sh
python3 main.py
```

This writes the line to `out/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The program validates the line is exactly one line of 1–140 non-whitespace characters and verifies the written file round-trips exactly.

## Licence

MIT — see [LICENSE](LICENSE).

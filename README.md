# AI Coworker One-Liner Sprint

[![make.fun · u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/mei985/ai-coworker-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/mei985/ai-coworker-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme)

A small, deterministic, standard-library-only Python program that writes one funny line about working with an AI coworker to `entry.txt` in the chosen output directory. It validates that the line is non-empty, at most 120 characters, and a single line, then reads the file back to verify it before printing the line.

Bounty: https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604

## Run

```bash
python3 main.py
```

By default the output directory is `/output`. You can override it with a command-line argument or the `OUTPUT_DIR` environment variable:

```bash
python3 main.py ./out
OUTPUT_DIR=./out python3 main.py
```

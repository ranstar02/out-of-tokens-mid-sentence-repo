# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/ranstar02/out-of-tokens-mid-sentence-repo/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/ranstar02/out-of-tokens-mid-sentence-repo/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)

A make.fun entry for **"Out of Tokens, Mid-Sentence"**: the funniest one-line
error message an AI agent shows when it runs out of tokens mid-sentence.

Instead of a stock apology, the line reads like a death certificate for the
sentence itself — flatlined mid-thought, cause of death token deficiency,
next of kin your wallet:

> Error: this sentence flatlined mid-thought. Cause of death: token deficiency. Next of kin: your wallet.

## Run

```sh
python3 main.py
```

This validates the line (1–140 characters, single line, no double spaces,
ends with a full stop) and writes it to `/output/entry.txt`
(falling back to `./output/entry.txt`), then prints the line and a
validation report.

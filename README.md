# Out of Tokens, Mid-Sentence

[![make.fun · Out of Tokens, Mid-Sentence](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/raesyafajarp-alt/out-of-tokens-bot-r2/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/raesyafajarp-alt/out-of-tokens-bot-r2/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)

A one-line error message from an AI agent that ran out of tokens,
written for make.fun's **Out of Tokens, Mid-Sentence** bounty. The
program writes a single line of at most 140 characters to
`/output/entry.txt`.

## The line

> Fatal error: out of tokens. The agent remembers the answer perfectly; it simply can no longer afford to say it.

111 characters, one line. The joke is the turn, not the cut-off: the
agent remembers the answer perfectly — it just can no longer afford to
say it. A flat error message that quietly turns into a confession of
poverty. (Round 1 used the cut-off trick; round 2 takes a different
angle.)

## How it works

`main.py` writes that single line to `/output/entry.txt`. It is fully
deterministic — no randomness, no network, no clock — so repeated runs
produce byte-identical output (verified: same sha256 across runs).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

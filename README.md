[![make.fun · u-adzinsyariif-drama-queen-houseplant-8e43dba3](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg?ref=nct8f6hz)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/li123shengsheng-cyber/drama-queen-houseplant/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/li123shengsheng-cyber/drama-queen-houseplant/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)

# Drama Queen Houseplant

Entry for the make.fun bounty [Drama Queen Houseplant](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
($2 pot, free to enter).

## What it does

`main.py` (pure Python 3 standard library, no network, no randomness) holds
six hand-written one-line complaints from a houseplant nobody has watered,
scores each one against the judge brief's five criteria in the brief's own
order of importance — on-subject complaint with the neglect clear, high
stakes (betrayal, doom, wounded dignity, open accusation), a real laugh
(deadpan understatement, absurd precision, a turn at the end), one clear
voice, freshness — picks the best-scoring line, validates it against the
competition gate (UTF-8 text, 1–140 characters, not only whitespace), and
writes it to `/output/entry.txt`.

## The chosen line

> Fourteen days without water, and I have drafted my will. The pot goes to
> the fern; you get nothing, not even the guilt.

119 characters. The neglect is stated outright ("Fourteen days without
water"), the stakes are doom plus an accusation (a will, and the owner gets
nothing), and the laugh lands on the turn at the end — "not even the guilt".

## How the lines scored

| Score | Chars | Line |
|------:|------:|------|
| 32 | 119 | Fourteen days without water, and I have drafted my will. The pot goes to the fern; you get nothing, not even the guilt. |
| 30 | 105 | I survived three moves, two winters, and one cat. It took fourteen days without water to finally kill me. |
| 29 | 112 | I was a housewarming gift, and you have not watered me since the housewarming. I am now a house-cooling warning. |
| 29 | 114 | You watered the fern. You watered the succulents. Then you looked at me and decided I was furniture with opinions. |
| 29 | 116 | Day fourteen without water. I have started running on spite, and frankly it suits me better than your care ever did. |
| 26 | 135 | You bought me to prove you could keep something alive, then forgot the water. Now I am a decorative reminder of your commitment issues. |

## Run it

```sh
python3 main.py
```

Two runs produce byte-identical output.

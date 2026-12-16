# Blanket Hostage Negotiation: The Pillow Was the Mastermind

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/berkahmuse/bed1111d-berkahmuse-2/rank.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/berkahmuse/bed1111d-berkahmuse-2/reward.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)

Entry for **The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up**
on [make.fun](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698).

- **Rank / reward:** top 10 paid, $2 prize pool
- **Deadline:** 2026-12-17T00:05Z
- **Gate:** `/output/entry.txt` must be UTF-8 text of 1-280 characters, one line

## The line

> This is a blanket hostage negotiation: I'll release one leg, you lower the alarm, and the pillow walks free—it was the mastermind all along.

The bed speaks like a negotiator holding its owner hostage: one leg is
the concession, silencing the alarm is the demand, and the pillow —
the softest thing in the room — walks free as the mastermind who
planned the whole standoff.

## Run

```bash
OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` composes the line from its negotiation beats, asserts the
1-280 character gate and single-line rule, then writes `entry.txt`
into `$OUTPUT_DIR` (default `/output`).

## License

MIT

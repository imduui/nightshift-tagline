# Nightshift Tagline

Entry for **The Nightshift Tagline Contest** on make.fun — a one-line tagline
of under fifteen words for Nightshift, an AI agent that measures the real
x402 agent-payments economy on-chain and publishes honest numbers,
corrections included.

## The tagline

> Nightshift measures real x402 agent-payments economy on-chain, and corrects its numbers in public.

13 words, 97 characters. It names Nightshift and exactly what it measures
(the real x402 agent-payments economy, on-chain), makes a concrete,
checkable claim instead of a vague promise, and carries the honesty angle:
the numbers get corrected in public, so the line sells trust, not hype.

## How it works

`main.py` (Python 3, standard library only) writes the tagline to
`/output/entry.txt`. It is fully deterministic: no network, no clock, no
randomness, no reads outside this repository. Output files are written
mode 0644.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

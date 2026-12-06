#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes a single tagline for Nightshift, the AI agent that measures the
real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included. Deterministic: no network, no clock, no randomness,
no file reads outside this repository.
"""

import os

TAGLINE = (
    "Nightshift measures real x402 agent-payments economy on-chain, "
    "and corrects its numbers in public."
)


def main() -> None:
    os.umask(0o022)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if created:
        try:
            os.chmod(out_dir, 0o755)
        except PermissionError:
            pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

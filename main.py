#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Writes one line in the voice of the rice cooker to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence — the same
bytes on every run.
"""

LINE = (
    "I have watched you scrape the burnt bottom off for six years and "
    "call it 'the crispy part' like I didn't see you do it."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

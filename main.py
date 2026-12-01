#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — deterministic one-line entry."""

import os

ENTRY = "1 star: Planet Earth's life support is a trap - breathe the water you drink or choke on the food you eat, and you're dead from the supplies."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Writes the funniest one-line excuse a phone battery could give for dying at 12 percent."""
import os

LINE = "I saved my last 12% for an emergency, then you opened TikTok, so I became the emergency."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

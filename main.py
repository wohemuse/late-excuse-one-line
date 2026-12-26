"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

A program that writes one line to /output/entry.txt (UTF-8, one line, 1-159 characters).
"""

import os

LINE = "Sorry I'm late - my cat sat on my shoes, gave me the unblinking stare, and I chose missing the meeting over disturbing four kilos of warm authority."


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""Write the one-line late excuse entry to /output/entry.txt.

Gate: UTF-8 text, 1-140 characters, a single line. The line below is
108 characters, so it sits comfortably inside the limit.
"""

import os

LINE = "Sorry I'm late — the office printer ate the 9am client deck, so I reprinted all 40 pages and brought coffee."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()

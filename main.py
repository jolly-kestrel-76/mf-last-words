"""Last Words at 1 Percent — one line of last words from a phone at 1% battery.

Writes the entry to /output/entry.txt (UTF-8, one line, under 200 chars).
"""

LINE = "1% battery. I saw everything \u2014 the 3 a.m. searches, your ex's profile \u2014 and I forgive you. Goodbye."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

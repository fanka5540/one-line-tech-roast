"""Entry for the make.fun contest "One-Line Tech Roast".

When run, this program writes the roast line to /output/entry.txt.
"""

import os

LINE = "My smart home has 40 devices and every single one needs an update before it will let me boil water."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()

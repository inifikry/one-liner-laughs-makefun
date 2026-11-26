"""One-Liner Laughs entry: writes a single funny line to /output/entry.txt."""

import os

JOKE = "I asked AI to write my wedding vows; it said 'I do' before I did."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

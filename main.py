"""Write the competition entry sentence to /output/entry.txt."""

import os

ENTRY = "The lift doors opened on my floor before I pressed the button, and for a second the building knew where I was going."

OUTPUT_PATH = os.path.join("/output", "entry.txt")


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()

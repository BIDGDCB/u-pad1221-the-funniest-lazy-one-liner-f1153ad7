"""Standing Was the Achievement

Design choices: A fresh, likably lazy observation: the joke is not effort avoided but how low the bar has fallen, with the tracker as an unwilling witness. Tight wording, twist at the end.
The gate allows 1-200 characters in /output/entry.txt; this entry is
110 characters, a single line with no trailing newline.
"""
import os

ENTRY = "My fitness tracker congratulated me for standing, which tells you everything about the bar we're working with."
CAP = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

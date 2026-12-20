"""Write the one-line alarm clock review entry to /output/entry.txt."""

import os

ENTRY = (
    "★★★★★ Shrieks at 6:30, glows like an interrogation lamp, and its "
    "snooze button has heard me negotiate harder than my landlord."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

"""One line, in the voice of a phone battery at 3%: a tired witness
delivering a deadpan verdict on the choice that drained it."""

import os

LINE = "3% left: you used me as a flashlight to find the charger you left in the other room."


def main():
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()

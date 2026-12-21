"""Write grandpa's funniest one-liner text to /output/entry.txt."""

import os

LINE = (
    "Told your grandma I've still got it. Turns out 'it' is arthritis "
    "— and it's got me right back. Love, Grandpa"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

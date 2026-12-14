"""Write the final one-line excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, running late — my alarm worked fine, "
    "I just negotiated three five-minute extensions with myself and somehow won."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

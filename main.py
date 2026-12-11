"""Write the dying laptop's last line to /output/entry.txt."""

import os

LINE = "That screaming isn't my fan. It's me watching you see 1% and start a video."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

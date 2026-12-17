"""Write the one-line entry for 'Works on My Machine'."""

import os

LINE = (
    "I wrote 'works on my machine' because the honest README "
    "needed 40 steps, my exact laptop, and a warning not to ask "
    "why step 17 is 'restart it and look disappointed.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

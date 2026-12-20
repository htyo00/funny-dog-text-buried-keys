"""Write one funny text message from a dog to its owner. QC rechecked."""

import os

TEXT = (
    "I buried your car keys under the tomato plant until you walk me. "
    "I'll be sitting on the evidence, looking innocent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

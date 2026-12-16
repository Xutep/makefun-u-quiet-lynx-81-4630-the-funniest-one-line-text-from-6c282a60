"""Write the cat's 3 A.M. text to /output/entry.txt."""

import os

LINE = (
    "i brought you a live moth. it's asleep in your pillow. "
    "act surprised at breakfast. — management"
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

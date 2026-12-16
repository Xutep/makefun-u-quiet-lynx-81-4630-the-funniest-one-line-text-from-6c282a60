"""Write the cat's 3 A.M. text to /output/entry.txt."""

import os

LINE = (
    "3:04am: live moth in your pillow = this month's rent. "
    "breakfast in 5 minutes or i scream. — management"
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

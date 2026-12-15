"""Write the fridge-text entry to /output/entry.txt."""

import os

ENTRY = "3am. 'One spoonful' of ice cream is not a unit of measurement, and that was the serving spoon."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

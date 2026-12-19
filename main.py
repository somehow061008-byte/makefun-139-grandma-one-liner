"""Entry for the make.fun contest "Grandma's Funniest One-Liner".

Writes the confirmed one-line entry to /output/entry.txt and prints it.
"""

ENTRY = (
    "Saw your new haircut on Facebook—very brave, let me know if you "
    "need a hat for Thanksgiving, Love Grandma."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

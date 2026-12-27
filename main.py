import os

REVIEW = (
    "One star: I screamed through every course — garlic bread became "
    "charcoal, chicken became evidence, and the chef fanned smoke at me "
    "with a tea towel, calling my alarm ambience."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()

import os

ENTRY = "Feeds me well, then locks every door, steals my laptop-bed, and snores through my 3am zoomies. One star. Still his."

OUTPUT_PATH = os.path.join("output", "entry.txt")


def main():
    # One-line entry: 1-200 chars, single line, no trailing newline.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()


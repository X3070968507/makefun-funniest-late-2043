import os

ENTRY = "Sorry I'm late — my houseplant staged an intervention about my screen time, and frankly it had charts."
MIN_CHARS, MAX_CHARS = 1, 120


def main():
    count = len(ENTRY)
    assert MIN_CHARS <= count <= MAX_CHARS, f"char gate failed: {count}"
    assert "\n" not in ENTRY
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(count)


if __name__ == "__main__":
    main()
# gate check: one line, 102 of max 120 characters, validated before writing

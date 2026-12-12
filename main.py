import os

TEXT = "I did not drop you. I briefly became a lamp while the neighbour's microwave held its daily hostage negotiation."


def main():
    assert 1 <= len(TEXT) <= 200, "entry.txt gate: 1-200 characters"
    assert "\n" not in TEXT, "entry.txt gate: exactly one line"
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

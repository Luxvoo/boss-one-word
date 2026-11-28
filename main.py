import os
import sys

WORD = "micromanager"


def main() -> None:
    assert 1 <= len(WORD) <= 30 and " " not in WORD
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()

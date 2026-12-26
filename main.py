"""Entry for make.fun bounty: Two Drops Left: The Passive-Aggressive Coffee Machine Note."""

import os

LIMIT = 180
LINE = "To whoever left two drops: congratulations, you invented homeopathic coffee. Next time finish the pot or make a new one, coward."


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, over the {LIMIT}-char limit"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

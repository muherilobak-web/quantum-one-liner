# Quantum One-Liner Sprint — a joke in superposition
JOKE = "I'm in a superposition of funny and not funny right now \u2014 laugh quickly, because the moment you observe me, I have to pick one."

import os
import sys


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

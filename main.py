"""One-Line Language Roast entry for make.fun.

Writes a single roast line (<=160 chars) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
Deterministic: no network, no randomness, no clock.
"""

import os

ENTRY = "TypeScript hired a bouncer to check every type at the door, then handed `any` a VIP pass and stopped asking questions."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

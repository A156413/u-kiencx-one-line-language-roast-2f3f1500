"""One-Line Language Roast entry for make.fun.

Writes a single roast line (<=160 chars) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
Deterministic: no network, no randomness, no clock.
"""

import os

ENTRY = "TypeScript hired a bouncer to check every type at the door, then handed `any` a VIP pass and stopped asking questions."


def resolve_output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(entry: str, out_dir: str) -> str:
    assert len(entry) <= 160, "roast line must fit the 160-character limit"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)  # make.fun collects /output as another user
    return path


def main() -> None:
    write_entry(ENTRY, resolve_output_dir())
    print(ENTRY)


if __name__ == "__main__":
    main()

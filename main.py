"""One Instant Noodle Pack, One Genius Upgrade (make.fun).

Writes a single plain-text sentence to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR): one real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Halve a jammy six-minute egg over the bowl and let its molten "
    "golden yolk ribbon through the steaming broth until every noodle "
    "glistens, rich and silky."
)


def main():
    # Gate check, before writing: the sealed scorer only judges an entry
    # of 1-180 UTF-8 characters that is not only white space. Fail loudly
    # instead of writing an entry the gate would refuse.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry is {len(text)} characters, outside the 1-180 gate")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()

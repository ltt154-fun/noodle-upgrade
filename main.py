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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

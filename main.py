"""Funniest one-line excuse for being late (blind entry #502)."""

import os

ENTRY = (
    "Sorry I'm late — my GPS rerouted me through my childhood trauma, "
    "and every exit just said 'we need to talk.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

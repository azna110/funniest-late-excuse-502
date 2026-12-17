"""One-line funniest excuse for being late (make.fun entry #502).

Writes a single original excuse, at most 140 characters, to
/output/entry.txt. Pure standard library, no input required.
"""

import os

ENTRY = (
    "Maaf telat — bus yang selalu terlambat akhirnya datang tepat waktu, "
    "sementara aku masih di rumah melatih kesabaran untuk menunggunya."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()

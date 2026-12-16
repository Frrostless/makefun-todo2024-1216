"""The 2024 TODO Alibi: one line, at most 200 characters.

Hallucinated-fix alibi: the fake fix got release notes.
"""

import os

ENTRY = (
    "I hallucinated fixing it in 2024, wrote the release notes, and thanked "
    "myself in the changelog; the TODO attended the celebration."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

"""The 2024 TODO Alibi: one line, at most 200 characters.

Final-window version: promoted to legacy, wiki page, new hires
trained never to touch it again.
"""

import os

ENTRY = (
    "I didn't ignore the 2024 TODO; I promoted it to legacy, gave it "
    "a wiki page, and now new hires are trained never to touch it."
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

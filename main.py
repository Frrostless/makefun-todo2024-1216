"""The 2024 TODO Alibi: one line, at most 200 characters.

Scheduler alibi: a one-minute decline, every Monday.
"""

import os

ENTRY = (
    "I marked it 'later' and our scheduler took me literally: it reassigns "
    "it to me every Monday at 9:00 and I decline at 9:01."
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

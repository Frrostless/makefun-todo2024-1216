"""The 2024 TODO Alibi: one line, at most 200 characters.

Witness alibi: Dave promised next sprint, then left.
"""

import os

ENTRY = (
    "Dave reviewed it in 2024 and wrote 'ship it, we'll fix it next sprint'; "
    "Dave left, next sprint is now a recurring meeting with no Dave."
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

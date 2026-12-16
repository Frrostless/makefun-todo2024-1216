"""The 2024 TODO Alibi: one line, at most 200 characters.

Literal-obedience alibi: one instruction kept, 400 ignored.
"""

import os

ENTRY = (
    "My manager said 'just leave a TODO' in 2024; I have obeyed that one "
    "instruction perfectly for 2 years and ignored 400 since."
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

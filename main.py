"""The 2024 TODO Alibi: one line, at most 200 characters.

Status-report alibi: the migration count is the checkout.
"""

import os

ENTRY = (
    "Status: TODO moved from 2024 backlog to 2025 backlog to 2026 backlog; "
    "0 lines fixed, 3 migrations completed, velocity excellent."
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

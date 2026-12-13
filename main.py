"""One line: the funniest excuse for being late.

Deadpan confession, one concrete number, one rehearsed unbothered face.
"""

import os

LINE = (
    "My GPS routed me past my ex's house, so I sat in a parked car "
    "for 20 minutes rehearsing looking unbothered."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

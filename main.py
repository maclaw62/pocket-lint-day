"""A tiny holiday for today: honour the pocket lint that travelled
with you all year, then set it free outdoors like a tiny grey bird.
"""

import os

LINE = (
    "Pocket Lint Appreciation Day: empty one pocket, thank the lint "
    "for travelling with you all year, then set it free outdoors."
)


def tiny_holiday() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 123 characters, name plus celebration


if __name__ == "__main__":
    tiny_holiday()

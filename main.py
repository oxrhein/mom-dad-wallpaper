"""Mom's first text, one line (108 of 120 characters)."""

import os

ENTRY = (
    "HELLO?? Is this the family? I pressed the green button and "
    "your father is now my wallpaper. Do not call him."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

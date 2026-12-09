"""One Line, One Whole Story entry.

Writes one line holding a complete tiny story to /output/entry.txt
(falling back to a local output/ folder when /output is absent).
"""

import os

LINE = (
    "For thirty years, Elias set the station clock five minutes fast so "
    "latecomers would catch their trains; at his funeral, the whole town "
    "arrived five minutes early."
)


def main():
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

"""What an Empty Coffee Cup Would Text You at 3 PM.

Writes one text message (at most 160 characters) from the mug's
point of view to /output/entry.txt, as the competition gate
requires. The gag: the mug has been keeping score all day —
water bottle refilled twice, inbox never — and files its
complaint like a coworker who has finally snapped.
"""

import os

# Mug-voiced, specific, and short enough to read like a real text.
LINE = (
    "3:04 PM. You've refilled your water bottle twice and your "
    "inbox zero times, but me? Running on fumes and a ring stain. "
    "Fix this. —Your mug"
)

MAX_CHARS = 160


def main():
    # Mirror the sealed gate locally so a bad edit fails here,
    # loudly, instead of scoring zero on the server.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single text message"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars, over {MAX_CHARS}"

    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()

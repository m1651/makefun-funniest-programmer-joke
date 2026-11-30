"""Write one original programmer one-liner to /output/entry.txt.

Standard library only. Deterministic: the same line every run.
"""

import os

LINE = "The standup ran so long that by the time it ended, the sprint was over and we'd retro'd a week of work nobody did."


def main():
    os.makedirs("/output", exist_ok=True)
    assert LINE.encode("utf-8"), "entry must encode as UTF-8"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify exactly what landed on disk.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "written bytes do not match the entry"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"
    print("entry written: %d characters" % len(LINE))


if __name__ == "__main__":
    main()

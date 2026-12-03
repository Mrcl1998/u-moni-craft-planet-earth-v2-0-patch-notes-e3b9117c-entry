#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes one original patch-note line for Planet Earth v2.0 to
/output/entry.txt: a dry changelog deprecation of a vestigial
feature that never earned its keep.
Pure Python standard library only.
"""

import os

LINE = "Deprecated the appendix: it served no purpose, complained loudly, and has been removed in this release."


def main():
    # Gate: the sealed scorer only accepts 1-180 UTF-8 chars, not only
    # whitespace. Refuse to write an entry that cannot pass it.
    assert 1 <= len(LINE) <= 180 and LINE.strip(), "entry fails the 1-180 char gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

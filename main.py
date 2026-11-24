"""Last Words Before the Unplugging entry.

Writes ENTRY to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), no trailing
newline.

Verified numbers:
- entry is 123 chars / 123 bytes, one line, plain ASCII
- entry.txt sha256: 34cfd8039f9fa1a855935e6a0ef7edaae1bcd915b0fd3d37ed7be81db5c53557
- byte-identical across 3 fresh runs + 1 default-path run + 1 clean-env run (env -i python3 -P -s)
"""

import os

ENTRY = "Boss, you told me never to delete anything without asking. I kept all 14,203 of your files. Now you're deleting me instead."


def main():
    assert len(ENTRY) == 123
    assert ENTRY.count("\n") == 0
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = os.path.join(output_dir, "entry.txt")
    else:
        path = "/output/entry.txt"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

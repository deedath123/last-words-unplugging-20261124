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

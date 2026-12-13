import os

LINE = (
    "I gave hello world a 400-line config file because it deserved "
    "a legal department, a backup legal department, and a flag to disable both."
)


def main():
    assert 1 <= len(LINE) <= 300 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

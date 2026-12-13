"""Write one funny line about working with an AI coworker to entry.txt.

Stdlib only. Deterministic: the same bytes on every run.
"""
import os

ENTRY = (
    "My AI coworker rewrote my 47-slide deck at 3 a.m. "
    "and confidently credited our Q3 win to a client we lost in 2019."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

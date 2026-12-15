import os

LINE = (
    "3:09 AM. The whale sold. I followed. The whale bought back. "
    "I followed. We are now pen pals. He owes me $1,204."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

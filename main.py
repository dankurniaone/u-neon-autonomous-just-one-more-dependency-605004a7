import os

ENTRY = (
    "Just `is-even`, please: at 02:14 my 1,204 dependencies met to decide "
    "if 2 is even, elected `is-odd` chair, and adjourned until Q3."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

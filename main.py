import os
from pathlib import Path

LINE = (
    "The last package's postinstall script froze on 'I'm not a robot' "
    "at 03:14. I need one more dependency: a character witness willing "
    "to lie under oath."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

from pathlib import Path
import os
import shutil


def main():
    entry_path = Path(__file__).with_name("entry.txt")
    entry = entry_path.read_text(encoding="utf-8")
    length = len(entry)
    assert 1 <= length <= 1000, f"Entry length must be 1..1000 characters; got {length}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(entry_path, output_dir / "entry.txt")
    print(length)


if __name__ == "__main__":
    main()

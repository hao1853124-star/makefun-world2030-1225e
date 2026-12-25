"""2030 prediction entry for make.fun.

The prediction sits in entry.txt beside this script. It is read
as UTF-8, checked as one plain-text line within the
180-character gate, written to /output/entry.txt for the sealed
run (output/entry.txt when run locally), then read back and
compared character for character.
"""

from pathlib import Path

MAX_LENGTH = 180
FOLDER = Path(__file__).resolve().parent


def prediction() -> str:
    raw = (FOLDER / "entry.txt").read_bytes()
    line = raw.decode("utf-8").strip()
    if not line:
        raise ValueError("no prediction in entry.txt")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"{len(line)} characters, gate allows {MAX_LENGTH}")
    if "2030" not in line:
        raise ValueError("prediction never names the year 2030")
    if "  " in line:
        raise ValueError("prediction contains a double space")
    if not line.isascii():
        raise ValueError("plain-text prediction should stay plain ASCII")
    if not line.startswith("In 2030 "):
        raise ValueError("prediction should open with 'In 2030 '")
    if " will " not in line:
        raise ValueError("prediction needs future tense ('will')")
    if line[-1] not in ".!?":
        raise ValueError("prediction must end with terminal punctuation")
    return line


def target_file() -> Path:
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    local = FOLDER / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    line = prediction()
    target = target_file()
    target.write_text(line + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != line:
        raise RuntimeError("read-back prediction differs")
    print(f"prediction sealed at {len(line)} characters")
    print(line)


if __name__ == "__main__":
    main()

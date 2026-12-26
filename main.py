"""One-line excuse for dozing off in a meeting."""

from pathlib import Path

LINE = "Sorry, ignore the QWERTY dented into my cheek — those are my meeting notes."


MAX_CHARS = 160


def validate(line):
    assert line == line.strip(), "line must not have surrounding whitespace"
    assert line, "line must not be empty"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert len(line) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"


def output_target():
    output_dir = Path("/output")
    return output_dir / "entry.txt" if output_dir.is_dir() else Path("./entry.txt")


def main():
    validate(LINE)
    output_target().write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

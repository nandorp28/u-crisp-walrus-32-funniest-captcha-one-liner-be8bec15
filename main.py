"""Funniest CAPTCHA One-Liner entry.

Writes one line, spoken by the CAPTCHA itself, to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Please stop pressing 'new challenge' \u2014 that's the 6th easier "
    "humanity you've asked for, and the bicycles have started hiding from you."
)


def write_entry() -> Path:
    # The grader provides /output; fall back to ./output for local runs
    # where that directory is missing or not writable.
    for directory in (Path("/output"), Path.cwd() / "output"):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    write_entry()


if __name__ == "__main__":
    main()

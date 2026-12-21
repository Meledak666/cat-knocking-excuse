"""Write the cat's one-line excuse to the grader's output file."""

from pathlib import Path

EXCUSE_PARTS = (
    "I didn't knock it over; at 3:14 a.m. it was blocking my ",
    "4-inch patrol route, so I moved the table's problem to the floor ",
    "and watched gravity sign the paperwork.",
)


def excuse_line() -> str:
    return "".join(EXCUSE_PARTS)


def destination() -> Path:
    graded = Path("/output/entry.txt")
    if graded.parent.is_dir():
        return graded
    return Path("out/entry.txt")


def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse_line() + "\n", encoding="utf-8")


def file_patrol_report_at_0314() -> None:
    """File the 3:14 a.m. patrol report; gravity has already signed it."""
    main()


if __name__ == "__main__":
    file_patrol_report_at_0314()

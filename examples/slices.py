"""Look up a test recommendation in the shipped skill, offline."""
import argparse
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/spring-boot-test-slice-chooser/SKILL.md"


def lookup(term):
    table = SKILL.read_text(encoding="utf8").split("## Decision table", 1)[1]
    for line in table.splitlines():
        if line.startswith("#"):
            break
        if line.startswith("|"):
            goal, use, reason = (v.strip() for v in line.strip("| ").split("|"))
            if term.casefold() in goal.casefold() and not goal.startswith(("What you", "---")):
                yield goal, use, reason


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("term", help="keyword in the test goal, e.g. controller")
    args = parser.parse_args()
    matches = list(lookup(args.term))
    if not matches:
        parser.error("No matching goal. Try controller or dialect.")
    for row in matches:
        print(*row, sep="\n", end="\n\n")

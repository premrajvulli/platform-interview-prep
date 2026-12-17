"""Offline daily practice. Run python3 study.py --help for the commands."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DAYS = ROOT / "days"
MARKER = "<!-- session complete -->"
HEADINGS = ("My answer or diagram", "My decision and why", "One check or failure case")


def load_cards():
    blocks = (ROOT / "COURSE.md").read_text(encoding="utf-8").split("### Day ")[1:]
    result = {}
    for block in blocks:
        title, subject, concept, task, question, _, check, _ = block.strip().split("\n\n", 7)
        result[int(title)] = (
            subject.replace("**", ""), concept, task.removeprefix("**Try it** "),
            question.removeprefix("**Interview** "), check
        )
    return result


CARDS = load_cards()


def note(n):
    return DAYS / f"{n:02}" / "README.md"


def complete(n):
    return note(n).is_file() and note(n).read_text(encoding="utf-8").rstrip().endswith(MARKER)


def next_day():
    return next((n for n in CARDS if not complete(n)), None)


def update_index():
    lines = ["# Practice journal", "", "Completed sessions with my own answers", ""]
    for n, card in CARDS.items():
        if complete(n):
            lines.append(f"- [Day {n:02} · {card[0]}](days/{n:02}/README.md)")
    (ROOT / "JOURNAL.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def open_card(n):
    title, concept, task, question, _ = CARDS[n]
    if not note(n).exists():
        note(n).parent.mkdir(parents=True, exist_ok=True)
        with note(n).open("x", encoding="utf-8") as file:
            file.write(f"# Day {n:02} · {title}\n\n{task}\n\n")
            for heading in HEADINGS:
                file.write(f"## {heading}\n\n\n")
            file.write(f"## Interview follow-up\n\n{question}\n")
    print(f"Day {n:02}/{len(CARDS)}  ·  {title}\n")
    if n > 1:
        prev = n - 7 if n > 7 else n - 1
        print(f"Recall for 60 seconds · Day {prev:02}\n{CARDS[prev][3]}\n")
    print(f"{concept}\n\nTry it\n{task}\n\nSay your answer aloud\n{question}")
    print(f"\nEdit days/{n:02}/README.md. Fill the three blank sections.")
    print("If you have 5 minutes, write one line per section. Leave a TODO for deeper work.")
    print(f"\nAfter trying, run python3 study.py hint {n}")
    if not complete(n):
        print(f"To finish, run python3 study.py done {n}")


def finish(n):
    if not note(n).exists():
        raise SystemExit(f"First run python3 study.py open {n}")
    body = note(n).read_text(encoding="utf-8")
    for h in HEADINGS:
        part = body.partition("## " + h + "\n")[2].split("\n## ", 1)[0]
        if not re.sub(r"<!--.*?-->", "", part, flags=re.S).strip():
            raise SystemExit(f"Add your own words beneath “{h}” in days/{n:02}/README.md.")
    if not complete(n):
        with note(n).open("a", encoding="utf-8") as f:
            f.write(f"\n{MARKER}\n")
    update_index()
    print(f"Recorded day {n:02}. This checks for entries, not correctness. Compare your answer with the hint.")
    print("For the first push see guide/github.md. For later days, review and run these commands.")
    print(f"git add days/{n:02} JOURNAL.md\ngit diff --cached")
    print(f'git commit -m "Day {n:02} - {CARDS[n][0].split(" · ")[0]}"\ngit push origin main')
    print("All sessions recorded. Review the journal." if next_day() is None else "Stop here. Next session, run python3 study.py.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["open", "hint", "done", "status"], default="open", nargs="?")
    parser.add_argument("day", type=int, nargs="?", help="Optional day number, 1 to 84")
    args = parser.parse_args()
    n = args.day if args.day is not None else next_day()
    if args.action == "status" or n is None:
        print(f"{sum(map(complete, CARDS))} of {len(CARDS)} recorded.")
        print(f"Next session · {next_day()}" if next_day() else "Course complete. Review JOURNAL.md.")
    elif n not in CARDS:
        parser.error(f"Choose a day between 1 and {len(CARDS)}.")
    elif args.action == "hint":
        print(f"Day {n:02} · {CARDS[n][0]}\n\n{CARDS[n][4]}")
    elif args.action == "done":
        finish(n)
    else:
        open_card(n)


if __name__ == "__main__":
    main()

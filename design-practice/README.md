# System design daily

**One problem. One decision. One way to check it.**

A hands-on path from a single browser request to an architecture review. The examples use fictional systems and synthetic data. Each day is a study session, so a missed calendar day changes nothing.

## Start here

From this directory, run the following with Python 3.9 or newer. There are no package installs, cloud accounts or running services needed for practice.

```bash
python3 study.py
```

1. Read the card. Try drawing the answer on paper or writing a few lines of Python before looking anything up.
2. Open **days/01/README.md** in your editor. Fill the three blank sections. Save your own code or diagram in that same folder.
3. Run `python3 study.py hint`. Compare your work, fix one thing and answer the interview question aloud.
4. Run `python3 study.py done`. This adds your page to JOURNAL.md. [Set up GitHub once](guide/github.md) and review the change before pushing.

Tomorrow run `python3 study.py` again. It opens the earliest unfinished session without overwriting your notes. The helper never commits, pushes or contacts a server. For a no-terminal start, open [the Day 01 card](COURSE.md#day-01) and write the three answers in a notebook.

## What to practise

| Perspective | The question to answer | What to show |
| --- | --- | --- |
| High-level design (HLD) | Which parts cooperate, who stores the truth and what happens if one part fails? | A diagram with labelled arrows and a request walkthrough |
| Low-level design (LLD) | What must this function or object guarantee? | Inputs, outputs, rules and a small test |
| Architecture judgement | Which requirement led to this choice, and when would I change it? | A rejected alternative, cost, risk and a measurable trigger |

[Day 01 worked example](guide/first-request.md) · [12-week map](ROADMAP.md) · [Interview drills](guide/interviews.md) · [Decision template](guide/decision.md)

## Keep the session small

| Minutes | Action |
| --- | --- |
| 0–3 | From memory, answer the recall question if there is one. |
| 3–8 | Read one concept and predict a result. If blocked, use the hint or one relevant reference. |
| 8–23 | Draw the path or implement one rule. Break it with a counterexample. |
| 23–28 | Explain the decision out loud, then check and revise it. |
| 28–30 | Save your work, review the diff and commit. Stop. |

**When attention is low**, trace one input and write three lines. For example, “Look up abc. I use a dictionary because I only need an exact match. An absent key must return 404.” Leave a TODO for anything unfinished. A short session counts as practice. Revisit TODOs during weekly review. To pause mid-session, save the note and skip the done command. A difficult interview drill can be split across two sittings.

**When a new topic distracts you**, put a single question under a heading called “Later” at the bottom of the note. Return to the current problem. Avoid opening a course before writing a first attempt.

## Useful commands

| Command | Effect |
| --- | --- |
| `python3 study.py status` | Show progress |
| `python3 study.py open 5` | Open a specific card without erasing existing work |
| `python3 study.py hint 5` | Check a particular solution |
| `python3 study.py done 5` | Mark an explicitly selected session after writing your answers |
| `python3 -m unittest -v` | Run the bundled examples’ tests |

The helper checks for three filled sections. It cannot grade your reasoning. Keep the note headings and the formatting of COURSE.md intact because the helper reads them. The journal is generated. Put personal edits in your day folders.

## Small experiments

Try your own solution first. Run the matching example from the project root. Change one input, predict the outcome and add your own test in your day folder.

| Session | Command | Question |
| --- | --- | --- |
| 01 and 05 | `python3 labs/links.py` | What if the short code is unknown? |
| 06 | `python3 labs/expiry.py` | What happens at the exact expiry instant? |
| 25 | `python3 labs/seat.py` | Why does the second buyer lose? |
| 38 | `python3 labs/bucket.py` | What happens after a long idle period? |

These are small local demonstrations. The booking example simulates stale reads in sequence. The bucket assumes serialized calls. Neither is a distributed deployment.

## Build a portfolio

After sessions 21, 56 and 77, add your best work to the top of this page. Give each entry a one-line problem, a link to your diagram or runnable code, one failure you tested and one decision you changed. Keep prompts and supplied examples distinct from your own work. Remove unused starter text when preparing a showcase. Label synthetic workloads and distinguish estimates from measurements.

For a deeper build, turn one design into a tiny working service. Start with two endpoints, persistent storage and one failure test. Record a baseline, change one thing and repeat under identical conditions. Include the test command, workload, environment and result. Add infrastructure only when the experiment needs it.

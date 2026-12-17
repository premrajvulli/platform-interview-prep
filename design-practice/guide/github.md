# Saving a practice session

This folder belongs to the parent interview practice repository. Use the existing Git repository. Run the study tool from this directory to keep the generated paths relative to it.

```bash
python3 study.py
python3 study.py hint
```

Complete the three sections in the generated note, then run `python3 study.py done`. Review the note and journal before staging. For example, after your first session run the following.

```bash
git add days/01/README.md JOURNAL.md
git diff --cached
git commit -m "Trace redirect lookup and handle a missing key"
```

Keep personal interview feedback in the parent repository’s ignored private folder. Publish only exercises you have reviewed. [Return to practice](../README.md)

# Working guidelines

These guidelines apply to every stage. They exist so that any result produced in the group can be rerun,
checked and trusted by someone else.

## 1. Notebooks

- Every notebook runs from top to bottom on Kaggle without manual steps.
- The setup cell fixes random seeds, prints library versions, and has a `FAST_MODE` switch for long runs.
- Code cells carry numbered IDs (`# Code 1.1.4  Short title`), and each output is followed by a short note on
  what it shows.
- Outputs are kept when a notebook is committed, so the figures are visible on GitHub.
- A finished notebook has a saved Kaggle version. The saved version is the record that the results exist.

## 2. Reproducibility

- Data splits are fixed and saved (a list of file names per split), not regenerated each run.
- Results are reported as mean and standard deviation over at least three seeds, never a single run.
- Every comparison gives all methods the same data, preprocessing and tuning budget.
- Library versions and hardware are reported with the results.

## 3. Data

- Datasets are never committed to a repository. They are attached on Kaggle as datasets.
- Each dataset's licence and source are stated in the notebook that uses it.
- Images of people, patients or private places need consent and ethics approval before collection.
  Identifying information is removed before any sharing.
- Splits avoid leakage: images of the same person, patient, plant, video or scene stay in the same split.

## 4. Use of AI tools

- AI tools may be used to explain concepts, suggest reading or help debug.
- AI tools are not used for tasks, practicals or tests.
- Any code written with AI help must be understood line by line by its author, and every reported result must
  come from a saved Kaggle version (verifiable proof that the code ran).
- AI help used in a report or paper is disclosed.

## 5. Papers and references

- Papers are managed in Zotero, with one collection per unit or project, and exported to BibTeX.
- The original source is cited, not a blog post about it.
- Paper PDFs are not stored in repositories (copyright). Links and DOIs are.
- Numbers quoted from a paper are copied with their table or figure reference.

## 6. Git

- One commit per study or work session, with a message that names the unit or task
  (`m1-u1: JPEG section and tasks`).
- No large files (datasets, model weights, videos). `.gitignore` covers them.
- Solutions and test material stay out of any repository that learners can see.

## 7. Writing

- Plain English, short sentences, British spelling.
- Every figure has labelled axes with units, and a caption or note that says what to notice.
- Claims are supported by a number, a figure or a citation.

## 8. Moving from Stage 1 to Stage 2

A learner moves on after passing the internal test described in [README.md](README.md). Within Stage 2, each
module ends with a test run by a researcher, and the final level requires a defended replication of a
published Q1 result.

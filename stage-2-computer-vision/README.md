# Computer Vision: Beginners to Advanced (Stage 2)

A 100-day, notebook-first path from image basics to a defended, Q1-level replication study. It has 8 modules
and 53 units. Each unit is a self-contained Kaggle notebook with theory, code, tasks, self-checks, the way
published research uses the topic, and references. Stage 2 follows
[Stage 1: Prerequisites, resources and guidelines](../stage-1-prerequisites/).

The material is written by Md Sadman Hafiz (Department of CSE, International Islamic University Chittagong)
as a personal study path. It also serves as the second stage of training for a computer vision research group.
Study started on 13 December 2026, and progress is tracked day by day on the [tracker page](index.html).

## Goal

After Stage 2, a learner should be able to:

- explain and implement the core ideas of image processing, learning, CNNs, transformers, detection and
  segmentation from scratch;
- use and fairly compare current models (foundation models, real-time detectors, promptable segmenters);
- design experiments that answer a research question honestly (splits, statistics, shift tests, ablations);
- reproduce, extend and defend a published Q1 result.

Each of these is tested, not assumed: every unit has a self-check and a private unit test, and every module
ends with a test run by a researcher.

## Modules

| Module | Topic | Days | Units | Level reached |
|---|---|---|---|---|
| m1 | Images and image processing | 1 to 13 | 8 | Foundations |
| m2 | Learning foundations for vision | 14 to 25 | 6 | Foundations |
| m3 | CNNs and image classification | 26 to 40 | 8 | Builder |
| m4 | Transformers and foundation models | 41 to 51 | 6 | Practitioner |
| m5 | Object detection | 52 to 65 | 7 | Practitioner |
| m6 | Segmentation | 66 to 78 | 7 | Practitioner |
| m7 | Generative and multimodal vision | 79 to 85 | 4 | Researcher |
| m8 | Trustworthy evaluation and the Q1 capstone | 86 to 100 | 7 | Researcher to Q1-ready |

The full plan, with every unit's content, reading, papers and checks, is in
[curriculum/CV_Curriculum_Stage2_100_days.pdf](curriculum/CV_Curriculum_Stage2_100_days.pdf).

## Structure

```
stage-2-computer-vision/
├── README.md                  this file
├── index.html                 progress tracker (reads progress.json)
├── progress.json              progress data: statuses, study log, extra sources, test results
├── curriculum/
│   ├── curriculum.json        the fixed plan: modules, units, days, content, checks
│   └── CV_Curriculum_Stage2_100_days.pdf
├── templates/                 style guide, empty unit notebook, docs, notes and test templates
├── tools/
│   └── track.py               creates unit folders and updates progress.json
└── m1-u1-images-as-data/      one folder per unit, named m<module>-u<unit>-<title>
    ├── m1-u1-images-as-data.ipynb      the unit notebook
    ├── docs/
    │   ├── README.md                   overview, outcomes, study order
    │   ├── resources.md                books, lectures, tutorials, papers, datasets, tools
    │   ├── notes/                      notes from extra videos, papers and courses
    │   └── m1-u1-images-as-data.pdf    PDF export of the notebook
    └── private/
        ├── m1-u1-images-as-data-SOLUTIONS.ipynb
        ├── unit-test.md                quiz with answers, viva bank, paper card
        ├── practical_starter.py        the practical given to a candidate
        ├── reference_solution.py
        └── hidden_tests.py             scores a candidate's practical
```

## Inside a unit

The units are written to be easy to follow, in the spirit of the Head First books. The ideas are told through the
story of Rafi, who has just joined a small vision lab, and Nila, a senior researcher. Every idea comes with an
everyday picture, a small piece of code, a figure and short boxes (*Pause and think*, *Trap!*, *Common question*,
*In one line*). The core ideas, formulas and checks are kept exact; formal definitions and proofs are left to
the books and lectures in each unit's `resources.md`. The full style guide is
[templates/STYLE.md](templates/STYLE.md).

Every notebook follows the same order, so units can be compared and revised easily:

| Part | Contents |
|---|---|
| 0 Setup | Seeds, library versions, `FAST_MODE`, the `show()` and `check()` helpers, data licences |
| 1 Why this unit matters | A short story of a real failure the unit prevents |
| 2 to 6 Theory and code | Plain-English explanation, equations where needed, numbered code cells (`Code 1.1.4`), a "What to notice" note after each output |
| 7 Key ideas | One-line summary of each idea |
| 8 Tasks | Warm-up, practice and challenge tasks, done from scratch without AI tools |
| 9 Self-check | Tests that print PASS, TODO or FAIL and never stop the notebook |
| 10 Review questions | Viva-style questions (answers in `private/`) |
| 11 In research | How published papers use the topic, what reviewers check, what comes next |
| 12 to 13 | Read and watch; references |
| 14 Completion checklist | Including a saved Kaggle version as proof that the notebook ran |

## How to use

**Self-study.** Open a unit notebook on Kaggle (Create, Notebook, File, Import Notebook), keep the accelerator
the notebook asks for, and run it from the top. Read the matching chapter or lecture from `docs/resources.md`,
complete the tasks, run the self-check and answer the review questions without notes.

**Lab use.** After a learner completes a unit, an examiner runs the unit test in `private/`: a 15-minute quiz,
a 40-minute practical scored by `hidden_tests.py`, a 15-minute viva and a one-page paper card.

**Progress tracking on the site.** The tracker page has an **Update progress** panel with four tabs: log a
session, set a unit's status (with its Kaggle link), save a one-line unit note, and record a module test. It
saves `progress.json` to GitHub using the same one-time token as *Upload directly* in the library. Each save is
a commit, so any mistake can be undone from the repository history, or fixed with the "edit progress.json on
GitHub" link in the panel.

**Progress tracking from a computer.** The same changes can be made with `tools/track.py`. All commands run
from this folder:

| Task | Command |
|---|---|
| Start a unit (creates its folder from the templates) | `python tools/track.py new m1-u2` |
| Log a study session | `python tools/track.py log 2.5 m1-u1 "colour spaces, JPEG"` |
| Record an extra resource and create a note file for it | `python tools/track.py source m1-u1 "Image Sensing" --type video --by "S. Nayar" --url <link> --hours 0.5` |
| Mark a unit complete | `python tools/track.py status m1-u1 done --kaggle <link>` |
| Record a module test | `python tools/track.py test m1 --quiz 80 --practical pass --viva 3.7 --passed` |
| Show the current position | `python tools/track.py summary` |

Statuses are `not_started`, `learning`, `notebook_done` and `done` (checks passed and Kaggle version saved).

**Tracker page.** `index.html` reads `progress.json` and `curriculum/curriculum.json`. To view it locally,
run `python -m http.server 8000` in the repository root and open
`http://localhost:8000/stage-2-computer-vision/`. Browsers block the data files when the page is opened
directly from disk. On GitHub Pages (Settings, Pages, deploy from the `main` branch, root folder) the tracker
is available at `https://<user>.github.io/<repository>/stage-2-computer-vision/`. The home page at the
repository root links to the tracker and the library.

## Conventions

- **Notebooks** run on Kaggle without changes, keep their outputs so GitHub shows the figures, and are
  self-contained (helpers are copied into each setup cell).
- **AI tools** may be used to explain ideas, never to complete tasks or tests. Any reported result must come
  from a saved Kaggle version.
- **Data** is never committed. Datasets are attached on Kaggle, with their licence stated in the notebook.
- **Papers** are cited with authors, title, venue and year. Paper PDFs are not stored here (copyright); links
  and DOIs are.
- **Style**: story-led, plain English at about IELTS 7, British spelling, figures drawn by code wherever
  possible ([templates/STYLE.md](templates/STYLE.md)).

## Status

| Item | State |
|---|---|
| Curriculum and tracker | Complete |
| m1-u1 Images as data | Complete: notebook, docs, resources, private unit test |
| Remaining 52 units | Added one at a time, in order |

## Live site

The repository is public and served by GitHub Pages:

| Page | Address | Contents |
|---|---|---|
| Home | `https://<user>.github.io/<repository>/` | Links to everything, with the current day, units complete and hours |
| Tracker | `.../stage-2-computer-vision/` | Progress, schedule, study log, extra sources |
| Library | `.../library.html` | Every file in the repository, searchable, with View, Kaggle and Colab links |
| Add a resource | `.../library.html#add` | Upload a file, save a link or write a note into any folder |

**Adding resources from the site.** The form on the library page offers two ways to save:

- **Add through GitHub** (no setup): GitHub's own upload page or file editor opens at the chosen folder, already
  filled in. Anyone can use it; visitors without write access automatically send a pull request instead.
- **Upload directly** (repository owner): the file is committed straight from the page, and the resource can be
  recorded on the tracker at the same time. It needs a fine-grained personal access token with
  *Contents: Read and write* on this repository only. The token is kept in that browser's local storage and is
  never written to the repository.

The repository owner, name and branch are set once in `site.json` at the repository root; every page reads
them from there.

Files added from a browser are limited to 25 MB each. Larger files are added with git from a computer, and files
over 100 MB are not accepted by GitHub at all.

## Public repository notes

1. **Copyright.** Only own work and openly licensed files are uploaded. Books and publisher PDFs are added as
   links.
2. **`private/` folders are public too.** In a public repository, solutions and unit tests can be read by
   anyone. They stay here for self-learners; material used for real lab tests belongs in a separate private
   repository with the same folder names.
3. **Licence.** For example, CC BY 4.0 for text and figures and MIT for code.
4. **Data.** Every dataset used in a notebook must allow the stated use.

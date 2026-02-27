# MrBeast Million Dollar Puzzle Workspace

This repository is a working research notebook for the MrBeast + Salesforce million-dollar puzzle hunt.

It is not a clean “solver” project. It is a structured evidence bank:

- raw page captures
- PDF extractions
- image crops
- intermediate scripts
- ranked hypotheses
- HTML dashboards
- frontier notes for the current unsolved branches

## Current objective

The current frontier is not the earlier solved stages. The live focus is the final-assembly layer built from:

- `Trips by Boat`
- `Trips by Roamy`
- Stage 1 answer pairs
- Jimmy's vault / first part / last part instruction chain

The most important known instruction string at the frontier is:

```text
IN JIMMYS VAULT FIRST PART STICKS ROAMY RESULTS IN BETWEEN STAGE ONE ANSWER PAIRS LAST PART HE SHOWED AT START
```

That sentence is known. The unresolved part is the exact operation it describes.

## What is in this repo

### Top-level

- `memory-bank/`
  - main working archive
- `random_clues/`
  - ad hoc clue images dropped in during investigation
- `current tab_final.pdf`
  - smaller local PDF artifact kept in repo
- `The Mr. Beast Files (2).pdf`
  - intentionally excluded from git because it is over GitHub's 100 MB limit

### `memory-bank/raw`

Raw captures and exports:

- HTML captures from Beast Travel and Salesforce pages
- locally extracted PDF page text
- downloaded JSON / page source snapshots
- image assets and crops used during OCR / visual analysis

### `memory-bank/analysis`

This is the most important folder for getting up to speed.

Recommended starting points:

- `memory-bank/analysis/final-prize-status-dashboard.html`
- `memory-bank/analysis/stage-answers/index.html`
- `memory-bank/analysis/current-findings.md`
- `memory-bank/analysis/openclaw-monitor-context.md`
- `memory-bank/analysis/openclaw-findings-log.md`
- `memory-bank/analysis/roamy-frontier-pass-2026-02-26.md`
- `memory-bank/analysis/latest-pdf-roamy-review-2026-02-26.md`
- `memory-bank/analysis/trips-by-roamy-40-blank-playbook.md`

## Fast orientation

### Solved / mostly solved

- Earlier puzzle stages have been heavily crowd-sourced already.
- This workspace generally treats the community PDF as the source of already-solved material.
- We are not spending most effort re-solving early puzzles from scratch unless needed to unblock the frontier.

### Still unresolved

Two branches remain important:

1. The location-name / Beast Travel assembly branch
2. The million-Sudoku branch

The location branch is the main final-code frontier in this workspace.

## Current state of the frontier

### Trips by Boat

Trips by Boat has already yielded a key instruction string. The important outcome is not the page fill itself anymore; it is what that extracted instruction means operationally.

Working interpretation:

- Roamy results are inserted in some way
- the insertion happens between Stage 1 answer pairs
- there is also a “first part” from Jimmy's vault
- and a “last part” that “he showed at start”

Those parts likely combine into the final code path.

### Trips by Roamy

Roamy is currently treated as an organizer / assembler page, not a standalone content generator.

Key working assumptions from official hints and local evidence:

- It organizes already-known information
- It has 40 rows with 3 blanks per row
- the 40 rows must all be completed
- the same source item may be reused across multiple rows
- example rows and seeded rows are guidance, not necessarily the entire final rule by themselves

Relevant docs:

- `memory-bank/analysis/trips-by-roamy-40-blank-playbook.md`
- `memory-bank/analysis/roamy-seed-geometry-probe-2026-02-26.md`
- `memory-bank/analysis/roamy-40-geometry-candidates.tsv`
- `memory-bank/analysis/roamy-40-geometry-candidates-top1.md`

### Geometry model

One productive line of attack in this workspace is the great-circle / line-through-three-points interpretation:

- two known endpoint locations
- one in-between location
- line proximity used as a ranking signal

Important result:

- geometry works well as a ranking heuristic
- geometry alone does not fully determine every Roamy row

That means the search space is narrowed, but not closed.

## Most useful HTML views

### Stage answer hub

Open:

- `memory-bank/analysis/stage-answers/index.html`

This is the cleanest summary view for stages:

- Stage 0
- Stage 1
- Stage 2
- Stage 3 / Frontier

### Final prize status dashboard

Open:

- `memory-bank/analysis/final-prize-status-dashboard.html`

This summarizes:

- known progress
- current blockers
- whether the workspace is in submission-ready range

## Best files for an external bot

If a separate bot needs to get up to speed quickly, give it these in order:

1. `README.md`
2. `memory-bank/analysis/openclaw-monitor-context.md`
3. `memory-bank/analysis/final-prize-status-dashboard.html`
4. `memory-bank/analysis/stage-answers/index.html`
5. `memory-bank/analysis/current-findings.md`
6. `memory-bank/analysis/openclaw-findings-log.md`
7. `memory-bank/analysis/roamy-frontier-pass-2026-02-26.md`
8. `memory-bank/analysis/latest-pdf-roamy-review-2026-02-26.md`
9. `memory-bank/analysis/trips-by-roamy-40-blank-playbook.md`

## OpenClaw handoff summary

If you are another agent reading this repo, the mission is:

1. Do not waste cycles re-solving earlier stages unless that directly clears the current frontier.
2. Treat the community PDF as the baseline record of already-solved material.
3. Focus on the final assembly path:
   - Trips by Boat instruction
   - Trips by Roamy 40x3 organizer
   - Stage 1 answer pairs
   - Jimmy's vault / first part / last part clues
4. Record new outside intel in:
   - `memory-bank/analysis/openclaw-findings-log.md`
5. Prefer exact evidence over speculation:
   - direct quote
   - screenshot text
   - page capture
   - reproducible local artifact
6. Flag contradictions instead of merging them silently.

## Known blockers

At the time of writing, the main blockers are:

- the exact Stage 1 pair model to use globally
- the exact meaning of “Roamy results”
- the operator for inserting Roamy outputs between Stage 1 answer pairs
- unresolved million-Sudoku extraction details
- the “first part” from Jimmy's vault
- the “last part he showed at start”

## Repo conventions

- `memory-bank/raw/` holds captures and extracted source material
- `memory-bank/analysis/` holds conclusions, ranked hypotheses, trackers, and dashboards
- append-only external intel should go to:
  - `memory-bank/analysis/openclaw-findings-log.md`

## Git note

`The Mr. Beast Files (2).pdf` is not tracked in git because it is approximately 214 MB and would fail a normal GitHub push.

If that binary is needed later, keep it local and rely on the extracted text and notes already stored under `memory-bank/raw/` and `memory-bank/analysis/`.

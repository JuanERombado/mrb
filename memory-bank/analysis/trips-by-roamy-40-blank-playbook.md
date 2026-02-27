# Trips by Roamy: 40-Blank Solve Playbook

## What the 3-image example is teaching
Use three points:
1. A known Stage 1 location (example uses HaileyBaylee -> `DEKALB, ILLINOIS`).
2. A W3W-derived intermediate point from clue text (example: `crossword.inputs.cartoon` -> near `MANISTEE, MICHIGAN`).
3. Another known Stage 1 location (example: crossword result `EYJAFJALLAJOKULL`).

Interpretation: the middle point should sit near the great-circle path between the two endpoints.

## Input sets to freeze before solving rows
1. Stage 1 location table:
   - `memory-bank/parsed/stage1-delfinadap-51.tsv`
2. Stage 2 non-boat location table (40 rows):
   - `memory-bank/parsed/stage2-delfinadap-locations.tsv`
3. Roamy row structure (rows 1..40, row 29 icon anomaly):
   - `memory-bank/analysis/roamy-row-entries-extract.json`

## Row-solving method (systematic)
1. Normalize every location into coordinates (city, region, island names included).
2. Model each row as triplet `(A, B, C)` where:
   - `B` is the in-between point candidate (often Roamy output).
   - `A` and `C` are endpoint candidates (often Stage 1 answers).
3. For each candidate `B`, evaluate all endpoint pairs `(A, C)` using cross-track distance to great-circle(A,C).
4. Rank triplets by:
   - smallest cross-track distance,
   - consistency with known examples/patterns,
   - reusability constraints (avoid overusing same endpoints).
5. Keep top 2-3 candidates per row until forced.
6. Use row 29 (icon row) as a calibration anchor for ordering and mode behavior.

## Practical thresholds
- Start strict: `<= 20 km` cross-track.
- If needed, relax in controlled steps: `<= 50 km`, then `<= 100 km`.
- Do not jump straight to loose thresholds globally.

## 2026-02-26 retry baseline (after contradictory Slackbot outputs)
Treat this as the stable operating model until hard evidence disproves it:
1. Trust official hints over Slackbot phrasing.
2. Hint #17 says no new information is required.
3. Rows are a 40-row organizer; fill from previously gathered datasets only.
4. The three seeded icon rows (2/23/29) are examples/guidance, not final locked rows.
5. Reuse of source items across rows is allowed unless disproven by direct page evidence.
6. Keep row-order assumptions soft; prioritize set validity of 40 completed triples.

### Practical consequence
- Stop burning cycles on binary Slackbot "rule confirmation" loops.
- Spend cycles on deterministic offline model testing using:
  - Stage 1 pairs
  - Trips-by-Boat derived outputs
  - Roamy example "last part appears once more" anchor

## Suggested working sheet columns
`row | A | B | C | dist_km | source_A | source_B | source_C | confidence | notes`

## How this connects to the frontier instruction
After row triplets stabilize, test assembly against:

`IN JIMMYS VAULT FIRST PART STICKS ROAMY RESULTS IN BETWEEN STAGE ONE ANSWER PAIRS LAST PART HE SHOWED AT START`

Use a constrained operator family only:
- fixed Stage 1 pair model,
- fixed Roamy row ordering,
- limited insert operators.

Avoid brute-force over unconstrained permutations.

## Latest artifacts (2026-02-26)
- PDF delta review: `memory-bank/analysis/latest-pdf-roamy-review-2026-02-26.md`
- Seed calibration report: `memory-bank/analysis/roamy-seed-geometry-probe-2026-02-26.md`
- Full geometry candidate table: `memory-bank/analysis/roamy-40-geometry-candidates.tsv`
- Quick top-1 snapshot: `memory-bank/analysis/roamy-40-geometry-candidates-top1.md`

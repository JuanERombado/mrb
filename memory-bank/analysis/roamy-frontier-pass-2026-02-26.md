# Roamy Frontier Pass (2026-02-26)

## What was processed
- New screenshot clue (Beastbot in Puzzle Card `3`).
- New community PDF pull (`The Mr. Beast Files (1).pdf`, now 28 pages in local extraction).

## Key interpretation
1. **Screenshot clue** is most consistent with the Sudoku/Wordoku branch:
   - "wordoku", "zigzag", "two neighboring columns with no numbers".
   - Treat as Stage 1/Sudoku-side intel, not as direct Roamy row-filling mechanics.
2. **Roamy section in latest PDF** remains consistent with current model:
   - Reuses known data.
   - Uses triplets of locations.
   - Keeps the same seeded rows (2, 23, 29).

## Offline model run completed
Built geocoded geometry probes and candidate tables:
- Cache: `memory-bank/analysis/geocode_cache_nominatim.json`
- Seed calibration report: `memory-bank/analysis/roamy-seed-geometry-probe-2026-02-26.md`
- Full 40-center candidate table (top 12 endpoint pairs each):
  - `memory-bank/analysis/roamy-40-geometry-candidates.tsv`
- Compact top-1 view:
  - `memory-bank/analysis/roamy-40-geometry-candidates-top1.md`

## Calibration result (important)
- Row 2 seed (`Yellowknife | L'Ascension | Montreal`) is very tight geometrically (`~0.84 km`) and near-best.
- Row 23 seed (`Accra | Nova Russas | Lima`) is best (`~1.50 km`).
- Row 29 seed (`Cairo | Ambanja | Heard Island`) is plausible but weaker (`~48.07 km`, rank not top-1).

## What this means
- Geometry is useful as a **ranking signal**, not a full deterministic rule by itself.
- We can now score all non-boat centers against Stage 1 endpoint pairs in a reproducible way.
- Remaining blocker is not raw candidate generation; it is selecting the exact global 40-row set/rule that the final assembly expects.

# Latest PDF Review: Trips by Roamy (2026-02-25)

Source reviewed:
- `C:/Users/jromb/Downloads/The Mr. Beast Files.pdf`
- Local extraction set:
  - `memory-bank/raw/pdf_2026-02-25_latest/page-001.txt` ... `page-027.txt`
  - `memory-bank/raw/pdf_2026-02-25_latest/index.tsv`

## Scope check
- PDF size: ~17.9 MB
- Page count: `27`
- Roamy keyword hits in extracted text: pages `1`, `20`, `22`
- Roamy section content spans pages `22` to `27` in this pull.

## What is new/useful for Roamy in this pull
1. Roamy section is now explicitly present with the same poem:
   - "Each path along your new vacation..."
   - "Employs three points of embarkation..."
   - "Complete these trips on Beast dot Travel..."
2. The page includes a **Great Circle** interpretation example:
   - `crossword.inputs.cartoon = Manistee, Michigan`
   - line from `Eyjafjallajokull` to `DeKalb, Illinois` passes near Manistee (`~10 km` claim in community text).
3. The 40-row structure is present:
   - rows `1`..`40`
   - each row has 3 blanks
   - row `29` is non-blank icon substitution in live page HTML (tracked separately).
4. Community candidate triplets are included at the end of the section (not all confirmed), e.g.:
   - `KANDI, MUBI, DIMTU`
   - `MONTREAL, MARQUETTE, YELLOWSTONE`
   - `NAZARE, MARRAKESH, DIVO`
   - `ACCRA, CASTELO BRANCO, EJFKL`
   - `Male, Pune, Lahore`
   - `KUPANG, TACURONG, SEOUL`
   - `Quito, Manaus, Ascension Island`
   - `BUFFALO, CHARLOTTE, TAMPA`

## Live page cross-check (same day)
- Live fetch of `https://beast.travel/home/trips-by-roamy/` confirms:
  - row labels `1..40` are present,
  - row `29` is currently icon-substituted with 3 images:
    - `Purple-Boat-Small`,
    - `Lords-of-Vegas-Blue-Plane`,
    - `Silver-Boat-Small`.
- This matches local extraction in `memory-bank/analysis/roamy-row-entries-extract.json`.

## Reliability note
- This PDF is community-curated, so triplets and interpretations are useful as hypotheses, not proofs.
- High-confidence facts from this pull:
  - the Roamy 40x3 layout exists,
  - Great Circle logic is likely intentional,
  - the example ties W3W + known location endpoints.

## Practical impact on current solve
- This reinforces a geometry-first solve strategy:
  - treat each row as a 3-location path relation,
  - use strict geospatial constraints to rank candidates,
  - keep multiple candidates where ties remain.

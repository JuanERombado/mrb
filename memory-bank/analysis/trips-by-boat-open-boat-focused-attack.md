# Trips-by-Boat Open-Boat Focused Attack

Last updated: 2026-02-21 (late pass)
Scope: Boat rows only (`mode=boat`) with unresolved status (`open` or `multi`).

## What these passes did
- Used only hard constraints:
  - row geometry (`group_lengths`)
  - icon position (`icon_group`, `icon_pos_in_group`)
  - required extracted letter from icon type/color
- Cross-checked against your locally mirrored clue corpus (`memory-bank/raw/google-doc-main.txt`, then refreshed with `memory-bank/raw/google-doc-main-latest.txt`) and prior mapping files.
- Added an atlas-elimination probe using global city+country naming formats to surface low-confidence but geometry-valid candidates.

## Candidate promotions
- line 17 (`5-7`, `S` at word1 pos1) -> `SUCRE BOLIVIA`
- line 50 (`10-7`, `S` at word1 pos3) -> `CASABLANCA MOROCCO`
- line 74 (`10-9`, `A` at word1 pos8) -> `QUEENSLAND AUSTRALIA`
- line 76 (`4-5`, `T` at word2 pos3) -> `DOHA QATAR`
- line 54 (`5-4`, `E` at word2 pos4) -> `ALOFI NIUE` *(atlas hypothesis)*
- line 67 (`6-5-7`, `R` at word2 pos3) -> `MARINA GORKA BELARUS` *(atlas hypothesis)*
- line 72 (`6-5-8`, `T` at word2 pos5) -> `SUNGAI SIPUT MALAYSIA` *(atlas hypothesis)*
- line 75 (`5-4-7`, `R` at word2 pos3) -> `KUTNA HORA CZECHIA` *(atlas hypothesis)*
- line 86 (`12-10`, `T` at word1 pos3) -> `ANTANANARIVO MADAGASCAR` *(atlas hypothesis)*

## Screenshot-backed promotion from latest clue crop
- line 22 (`4-3-8`, purple boat) -> `DIVO COT EDIVOIRE`

## Screenshot-backed promotions
- line 13 (`5-4-3-7`, purple boat) -> `LOWER HUTT NEW ZEALAND`
- line 70 (`6-8`, brown boat) -> `DEKALB ILLINOIS`

## Remaining boat multi-candidate rows after these passes
- 8 (`8-8`, green boat)
- 16 (`7-7`, silver boat)
- 28 (`10-5`, green boat)
- 57 (`5-5`, gold boat)

## Latest ranking signal (no promotion yet)
- line 57: `SEOUL SEOUL` is currently the strongest candidate by clue-corpus support and Stage 1 overlap.
- lines 8, 16, 28: no candidate in current atlas pools has direct clue-corpus support; keep all as unresolved multi.

## Notable near-fit conflicts
- `BENIN CITY NIGERIA` matches row length for line 75 but fails required icon letter check at the icon position.

## Next attack targets
1. Attack remaining unresolved multi rows 8, 16, 28, and 57 with clue-origin constraints (not just atlas geometry).

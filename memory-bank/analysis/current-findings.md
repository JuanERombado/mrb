# Current Findings (2026-02-24)

## Live progress docs (new)
- Final solve dashboard (browser): `memory-bank/analysis/trips-by-boat-final-solve.html`
- Final solve source notes: `memory-bank/analysis/trips-by-boat-final-solve.md`
- Human clarification queue: `memory-bank/analysis/trips-by-boat-human-questions.md`
- Stage 1 pair input for assembly tests: `memory-bank/analysis/stage1-answer-pairs.tsv`

## Sources loaded
- Local PDF (latest): `The Mr. Beast Files (2).pdf` (311 pages)
- Prior parsed baseline PDF: `The Mr. Beast Files (1).pdf` (294 pages)
- User-provided local PDF snapshot: `C:/Users/jromb/Downloads/The Mr. Beast Files.pdf` (17 pages, Sudoku-focused)
- Local URL seed file: `key mr beast websites.txt`
- Live pages fetched:
  - `https://mrbeast.salesforce.com/`
  - `https://mrbeast.salesforce.com/faq/`
  - `https://beast.travel/home/trips-by-boat/`
  - `https://beast.travel/home/trips-by-car/`
  - `https://beast.travel/home/trips-by-horse/`
  - `https://beast.travel/home/trips-by-plane/`
  - refreshed home snapshot: `memory-bank/raw/mrbeast-salesforce-home-live-2026-02-24.html`
- Community tracker pages pulled from:
  - `https://delfinadap.github.io/mrbeast-51-locations/`
  - `https://delfinadap.github.io/mrbeast-51-locations/all.html`
  - `https://delfinadap.github.io/mrbeast-51-locations/beast-travel.html`
- Google Doc export fetched:
  - `https://docs.google.com/document/d/1Hmy5rLbL8IPi1iB2s4KMGafy9LQA7qfUUE6WnusqfjI/export?format=txt`
  - refreshed mirror: `memory-bank/raw/google-doc-main-latest.txt`

## Files generated
- `memory-bank/raw/mrbeast_files_fulltext.txt`
- `memory-bank/raw/mrbeast_files_fulltext_latest.txt`
- `memory-bank/indexes/pdf_page_index.tsv`
- `memory-bank/pdf_pages/page-001.txt` ... `page-294.txt`
- `memory-bank/pdf_pages_latest/page-001.txt` ... `page-311.txt`
- `memory-bank/raw/trips-by-boat.html`
- `memory-bank/raw/trips-by-car.html`
- `memory-bank/raw/trips-by-horse.html`
- `memory-bank/raw/trips-by-plane.html`
- `memory-bank/parsed/trips-by-boat-lines.tsv`
- `memory-bank/parsed/trips-by-boat-geometry.tsv`
- `memory-bank/parsed/salesforce-hints.md`
- `memory-bank/parsed/stage1-delfinadap-51.tsv`
- `memory-bank/parsed/stage2-delfinadap-locations.tsv`
- `memory-bank/raw/google-doc-main.txt`
- `memory-bank/raw/inspect-trips-by-boat-live.html`
- `memory-bank/raw/inspect-salesforce-home-live.html`
- `memory-bank/raw/mrbeast-salesforce-home-live-2026-02-24.html`
- `memory-bank/analysis/trips-by-boat-geometry.inline.json`
- `memory-bank/analysis/reconcile_trips_by_boat_candidates.py`
- `memory-bank/analysis/trips-by-boat-row-candidates-reconciled.json`
- `memory-bank/analysis/trips-by-boat-row-candidates-reconciled.tsv`
- `memory-bank/analysis/trips-by-boat-row-candidate-matrix.tsv`
- `memory-bank/analysis/trips-by-boat-row-candidates-summary.md`
- `memory-bank/analysis/trips-by-boat-open-boat-focused-attack.md`
- `memory-bank/analysis/rank_open_boat_candidates.py`
- `memory-bank/analysis/open-boat-candidate-ranking.tsv`
- `memory-bank/analysis/open-boat-candidate-ranking.md`
- `memory-bank/analysis/random-clues-assessment.md`
- `memory-bank/analysis/hint15-frontier-impact.md`
- `memory-bank/analysis/million-sudoku-tracker.tsv`

## High-confidence structural conclusions
- `trips-by-boat` has **91 lines**.
- Icon type counts are exact:
  - `BOAT`: 51
  - `CAR`: 15
  - `HORSE`: 9
  - `PLANE`: 16
- This aligns with Stage 1 + Beast Travel totals and strongly indicates a combined extraction system.

## High-confidence decode signal already present in local PDF
A 91-letter extracted message appears in the PDF (page 134 context), matching boat line count exactly:

`INJIMMYSVAULTFIRSTPARTSTICKSROAMYRESULTSINBETWEENSTAGEONEANSWERPAIRSLASTPARTHESHOWEDATSTART`

Spaced:
`IN JIMMYS VAULT FIRST PART STICKS ROAMY RESULTS IN BETWEEN STAGE ONE ANSWER PAIRS LAST PART HE SHOWED AT START`

## Latest PDF refresh check (2026-02-22)
- New pull size changed materially: `311` pages vs prior parsed `294`.
- The same 91-letter instruction still appears in the latest pull.
- In latest extraction, normalized matches appear on pages `130` and `147`.
- New tail pages (`295`-`311`) mostly add writeups for earlier solved puzzles (example: Puzzle 6-9 sections), not a new endgame replacement instruction.
- No deterministic replacement for the 91-letter instruction was found in this refresh pass.

## Deterministic mappings currently solved
- Horse-mode mappings are fully pattern-fit against boat geometry.
- Plane-mode mappings are also pattern-fit with high confidence (including long forms like `SAN MIGUEL DE TUCUMAN ARGENTINA`, `CHARLOTTE NORTH CAROLINA`, etc.).
- Boat color labels are now fully resolved from source assets:
  - `Brown = THE PIONEER`
  - `Silver = THE TIVOLI`
  - `Purple = THE ALBION`
  - `Green = THE VEGA`
  - `Gold = THE SPHINX`

## New source-verified boat mapping (2026-02-21)
- Verified from WordPress media API (`/wp-json/wp/v2/media`) and downloaded wheel assets.
- Supporting wheel files and taglines:
  - `Pioneer-Wheel-Small.png` -> `THE GREAT ROUNDUP`
  - `Tivoli-Wheel-Small.png` -> `THE SKY COLOSSUS`
  - `Albion-Wheel-Small.png` -> `THE MAGIC RING`
  - `Vega-Wheel-Small.png` -> `THE FLYING SAUCER`
  - `Sphinx-Wheel-Small.png` -> `THE EYE OF HORUS`
- Canonical table saved to: `memory-bank/analysis/boat-name-mapping.tsv`

## New inspection results (2026-02-21)
- `trips-by-boat` has only the known hidden widget text:
  - `THERE ARE NO PUZZLES HIDING IN THE CODE. -SHANE`
  - appears twice in hidden Elementor HTML blocks.
- `mrbeast.salesforce.com` home HTML did not surface a comparable hidden puzzle payload.
- Current read: no additional hidden-code clue was found on these two pages beyond already public hints/content.

## New official hint (2026-02-22)
- User-provided screenshot from `mrbeast.salesforce.com` shows `HINT #13` under `FEB 21`:
  - "We've seen quite a few solutions to every puzzle in the hunt. Except one."
  - "A computer screen gave you a lot of the same type of logic puzzle. Like, a whole bunch."
  - "Those of you solving alone have been limited in your ability to see more than one. No more."
  - "Check your Puzzle Card for this puzzle. It'll give you quite the assortment of options."
- Working implication:
  - This strongly supports a multi-option/candidate structure for one puzzle family and indicates the Puzzle Card now exposes many variants/options at once.
  - This aligns with our current `Trips by Boat` model where multiple rows remain multi-candidate and require selection from an option set rather than single-clue isolation.

## New official hint (2026-02-23)
- Source-verified from:
  - user screenshot (`FEB 23`, `TAKE YOUR BEST SHOT`)
  - live fetch: `memory-bank/raw/mrbeast-salesforce-home-live-2026-02-24.html`
- `HINT #15` text summary:
  - two major unsolved items remain,
  - one is the "big thing to do with all the location names,"
  - the other is the "million Sudoku" puzzle,
  - the million Sudoku branch "produces a stage one answer,"
  - there are 25 Sudoku (`000001` to `000025`), each with different encryption,
  - solve Sudoku in each sequence, then use what is isolated,
  - use the total of every isolated detail,
  - additional trusted Sudoku are at the place referenced by Puzzle Card.
- Working implication:
  - Confirms our current location-name assembly frontier is still valid and still unsolved.
  - Also confirms a second unresolved branch (Sudoku) that likely feeds Stage 1 data used in final assembly.
  - "We'll have more to say about that later" implies the location-name operation may still be intentionally under-specified today, so strict reproducible pipelines are safer than speculative brute force.
  - Strongest existing unresolved Stage 1 fit is index `11` (`Screen 10 + Bank`) in `memory-bank/parsed/stage1-delfinadap-51.tsv`, which is already labeled `10^5 + Sudoku` and "collaboration-gated."

## New local PDF snapshot check (2026-02-23)
- User-specified file exists: `C:/Users/jromb/Downloads/The Mr. Beast Files.pdf` (last write time: `2026-02-23 20:45:57` local).
- This file is a 17-page Sudoku-focused deck, not the prior 311-page full tracker dump.
- Extracted text does not contain `HINT #15` wording directly.
- Operational read: treat this PDF as Sudoku side-intel input, not as a replacement for core contest hint sources.

## Puzzle Card follow-up on Hint #13 (2026-02-22)
- User validated access to the contest-specific Slackbot + Puzzle Vault environment.
- Direct "list all variants/options" requests were refused by Slackbot (policy gate), but Puzzle Card chat yielded targeted clues via Beastbot:
  - "Play the game. After all, the Botez Sisters did."
  - "This is the longest game in WCC history, meaning it ended with very few pieces on the board."
  - "Only the pieces at the end of the game matter."
- Updated interpretation:
  - Hint #13 likely points to a chess-logic puzzle branch tied to the Botez Sisters pathway.
  - The actionable object appears to be an end-position piece set (and likely option matching), not a direct textual answer reveal.
- Interaction constraint confirmed from latest screenshot:
  - Slackbot will not confirm game identity/solution facts directly.
  - Slackbot explicitly asks for a Puzzle Card containing:
    - candidate WCC game (players + year),
    - whether tracking is piece-types only vs piece+color+square,
    - estimated piece count in final position,
    - whether final-board-only vs move-order-sensitive.
  - Then it will provide logic/process feedback without confirming correctness.
- New transcript detail (latest user screenshot):
  - Slackbot returned an explicit assumption-check framework:
    - verify whether Carlsen vs Nepomniachtchi (WCC 2021, Game 6) is the intended "longest" reference,
    - verify representation model (`piece+color` vs `piece+color+square`),
    - verify whether only final board state matters,
    - verify Botez linkage uniqueness.
  - This confirms our next loop should be structured A/B candidate-card comparisons instead of direct factual queries.
- Tracking artifact added:
  - `memory-bank/analysis/hint13-candidate-matrix.tsv`
- Operational constraints confirmed by user testing:
  - Puzzle Card chat has a practical message limit of about `500` characters.
  - Puzzle Cards are context-isolated; chat in one card cannot read other card threads.
- Strategy update:
  - Use in-card A/B comparisons with fully self-contained messages.
  - Keep every prompt sub-500 chars and repeat core context each turn.
  - Prompt pack saved to `memory-bank/analysis/hint13-500char-prompts.md`.
 - Latest A/B response quality:
   - Slackbot returned mostly generic chess-modeling analysis (not puzzle-specific elimination).
   - Action adjustment: use a single-discriminator follow-up prompt to force one decisive falsification test tied to Hint #13 wording.

## New clue-board additions (2026-02-21)
- From `random_clues/boats_ideas1.png`, `random_clues/boatsideas2.png`, `random_clues/boatsideas3.png`, plus the latest user screenshot:
  - car candidate: line 7 -> `GENOA ITALY`
  - late-line boat candidates: line 87 `TASHKENT UZBEKISTAN`, line 89 `TIJUANA MEXICO`, line 90 `MONTREAL CANADA`, line 91 `WICHITA KANSAS`
- These are tracked as candidates in:
  - `memory-bank/analysis/trips-by-boat-final-solve.md`
  - `memory-bank/analysis/trips-by-boat-final-solve.html`
- Reassessment notes are tracked in:
  - `memory-bank/analysis/random-clues-assessment.md`
- Outcome of reassessment:
  - no additional promotions from the latest random-clues pass
  - unresolved boat multi rows remain line `8`, line `16`, line `28`, line `57`

## Reconciliation pass results (2026-02-21)
- Applied strict consistency + uniqueness pass over per-line candidates.
- Reconciliation script now auto-syncs candidate JSON embed in `trips-by-boat-final-solve.html`.
- Current totals:
  - 84 single-candidate rows
  - 4 multi-candidate rows
  - 3 zero-candidate rows
  - by status: `confirmed=36`, `candidate=43`, `deduced=5`, `multi=4`, `open=3`
- Deterministic promotions from this pass:
  - line 13 -> `LOWER HUTT NEW ZEALAND` (screenshot-backed)
  - line 22 -> `DIVO COT EDIVOIRE` (screenshot-backed)
  - line 70 -> `DEKALB ILLINOIS` (screenshot-backed)
  - line 71 -> `TOADSUCK ARKANSAS`
  - line 79 -> `MOSCOW RUSSIA`
  - line 83 -> `YELLOWSTONE`
- Focused attack promotions:
  - line 17 -> `SUCRE BOLIVIA`
  - line 50 -> `CASABLANCA MOROCCO`
  - line 74 -> `QUEENSLAND AUSTRALIA`
  - line 76 -> `DOHA QATAR`
- Atlas-elimination hypotheses promoted (low confidence):
  - line 54 -> `ALOFI NIUE`
  - line 67 -> `MARINA GORKA BELARUS`
  - line 72 -> `SUNGAI SIPUT MALAYSIA`
  - line 75 -> `KUTNA HORA CZECHIA`
  - line 86 -> `ANTANANARIVO MADAGASCAR`
- Remaining unresolved boat lines:
  - multi-candidate: 8, 16, 28, 57
  - no boat line is currently zero-candidate.
- Latest clue-corpus ranking pass:
  - line 57 has strongest support for `SEOUL SEOUL` (still kept as multi pending direct board confirmation).
  - lines 8, 16, and 28 still have no source-backed winner among current atlas pools.

## Remaining blockers
- Car-mode location wording is not fully standardized across sources; 3 car lines remain unresolved (line 6, line 32, line 37) and line 7 is still candidate-level only.
- Stage 1 unresolved entries remain in community trackers, which limits full independent reconstruction from scratch.
- The location-name instruction is still operation-ambiguous (`FIRST PART`, `ROAMY RESULTS`, `IN BETWEEN STAGE ONE ANSWER PAIRS`, `LAST PART`) even though the 91-letter sentence itself is known.
- Hint #15 adds a second unresolved dependency: million-Sudoku extraction may produce a required Stage 1 answer component.

## Next best actions
1. Promote one of the four boat multi rows (8, 16, 28, 57) with direct screenshot evidence of non-icon letters in those rows.
2. Lock exact remaining car-mode rows (line 6, 32, 37) from stronger primary evidence.
3. Reconstruct the full 91-line extraction independently from geometry + canonical fills and freeze one canonical "location names" dataset for deterministic testing.
4. Run the location-name assembly track as a constrained pipeline only (no brute-force explosion), using fixed Stage 1 pair model + fixed Roamy set + small operator family.
5. In parallel, build a dedicated million-Sudoku artifact table (`000001`-`000025`, isolation rule, isolated detail, subtotal, total) so the Stage 1 output from that branch can be integrated into final assembly as soon as enough pieces are known.
6. Use Hint #15 to prioritize unresolved Stage 1 index `11` (`Screen 10 + Bank`, `10^5 + Sudoku`) and rerun pair-based assembly after each verified Sudoku update.

## New community intake (2026-02-24)
- Processed latest user-provided community PDF:
  - `C:/Users/jromb/Downloads/The Mr. Beast Files (1).pdf` (19 pages).
- Text extraction output:
  - `memory-bank/pdf_pages_clue_latest/page-001.txt` ... `page-019.txt`
  - `memory-bank/raw/mrbeast_files_fulltext_clue_latest.txt`
- High-value extracted artifact:
  - Dropbox `SomeSudoku.txt` successfully pulled to `memory-bank/raw/dropbox-some-sudoku.txt`.
  - Parsed as `3100` valid records in format `<id><tab><81-char Sudoku grid>`.
  - Contains a contiguous top run (`1000000`..`999901`) plus `3000` additional IDs.
- Impact:
  - strengthens the Hint #15 Sudoku branch as a real unresolved dependency,
  - does not yet provide the missing deterministic isolation/total rule,
  - final-answer readiness remains blocked by both location-operation and Sudoku-operation unknowns.

## New official hint (2026-02-24)
- Source:
  - user screenshots (`FEB 24`, `HINT #16`)
  - live page snapshot: `memory-bank/raw/trips-by-roamy-live-2026-02-24-160723.html`
- `HINT #16` text points directly to `Trips by Roamy`:
  - "Beast Travel is now offering excursions in our Trips by Roamy program."
  - "Book your itineraries today."
  - "You might become our most celebrated world traveler."
- Live-page validation:
  - fresh pull is byte-identical to prior pull (`sha256` prefix `64db8a1acc6d24fd`), so no silent content change between checks.
  - `Trips by Roamy` contains 40 numbered rows and an example block with assets `HB`, `FIRSTLETTERS`, `Grid`.
  - row `29` still contains a 3-icon anomaly (`Purple Boat`, `Blue Plane`, `Silver Boat`) where other rows are underscore placeholders.
- New user-provided grid image check:
  - the posted image matches the Roamy example `Grid` asset family (same 25x25 board style, numbered starts, 16 circled cells).
  - direct asset URL family on page includes:
    - `https://beast.travel/wp-content/uploads/2026/02/Grid.png`
    - `https://beast.travel/wp-content/uploads/2026/02/Grid-768x768.png`
  - working conclusion: this is a known example artifact, not a separate newly published board object.

## Crossword grid extraction snapshot (known object)
- From `memory-bank/raw/delfinadap-repo/crossword.html`:
  - grid size: `25x25`
  - circled cells: `16`
  - row-major circled-letter string: `JLAAFLAJJOLKULYE`
- Status:
  - this extraction remains unresolved as a deterministic downstream operator.
  - it is tracked as Roamy/crossword-side intel, not yet promoted to final-assembly input.


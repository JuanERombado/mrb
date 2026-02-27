# Trips by Boat Final Solve (Working Draft)

Last updated: 2026-02-24
Owner: Codex + user
Scope: Endgame-only workstream, using crowdsolved Stage 0/1/most Stage 2 as baseline.

## New hint ingestion (2026-02-24)
- Source: user-provided screenshot from `mrbeast.salesforce.com` (`FEB 23`, `HINT #15`) plus live fetch in `memory-bank/raw/mrbeast-salesforce-home-live-2026-02-24.html`.
- Hint #15 states two major unsolved tracks:
  - "the big thing to do with all the location names,"
  - "the puzzle with a million Sudoku" (which "produces a stage one answer").
- It also says:
  - there are 25 Sudoku (`000001` to `000025`),
  - each uses a different encryption based on number behavior,
  - each requires using isolated details and then taking totals.
- Endgame impact:
  - Confirms our current location-name frontier is still the right frontier.
  - Confirms location-name branch is probably not sufficient alone; a Sudoku-derived Stage 1 component likely has to be integrated.
  - "We'll have more to say about that later" means we should keep deterministic, reproducible location-assembly tests rather than force a one-shot guess.
  - Strongest current Stage 1 target for this branch is unresolved index `11` (`Screen 10 + Bank`), already tagged in our Stage 1 table as `10^5 + Sudoku`.

## New hint ingestion (2026-02-22)
- Source: user-provided screenshot from `mrbeast.salesforce.com` (`FEB 21`, `HINT #13`).
- Hint text indicates:
  - one puzzle in the hunt has many same-type logic variants,
  - solo solvers were previously limited to seeing only one,
  - Puzzle Card now gives an "assortment of options."
- Endgame impact:
  - increases confidence that final assembly depends on selecting from explicit option pools,
  - supports keeping unresolved rows as structured multi-candidate sets instead of forcing premature single picks.
- Puzzle Card follow-up (user screenshot evidence, 2026-02-22):
  - Slackbot refused direct variant listing requests, but Puzzle Card/Beastbot provided targeted clues:
    - "Play the game. After all, the Botez Sisters did."
    - "This is the longest game in WCC history, meaning it ended with very few pieces on the board."
    - "Only the pieces at the end of the game matter."
  - Working read: Hint #13 likely targets a chess end-position option-matching puzzle branch (Botez-linked), not a generic free-form clue request.
  - Operational constraint confirmed:
    - direct yes/no or "which game is it" prompts are refused,
    - Slackbot requests structured candidate-card entries first and then offers reasoning guidance.
  - Latest transcript adds explicit assumption checks from Slackbot:
    - intended "longest" definition,
    - representation model (`piece+color` vs `piece+color+square`),
    - final-board-only vs temporal/move-sequence requirements,
    - uniqueness of Botez linkage.
  - Candidate tracking matrix added:
    - `memory-bank/analysis/hint13-candidate-matrix.tsv`
  - New constraints from user testing:
    - Puzzle Card chat has a message limit of about `500` chars.
    - Puzzle Cards are isolated (no cross-card conversation visibility).
  - Required operating adjustment:
    - every prompt must be self-contained and sub-500 chars,
    - A/B model checks must run in the same card thread.
  - Prompt pack for this:
    - `memory-bank/analysis/hint13-500char-prompts.md`

## Mission
- Build a reproducible final-code construction path from the 91-line `Trips by Boat` puzzle.
- Avoid re-solving earlier solved puzzle groups unless needed to unblock endgame extraction.

## Current instruction (decoded from boat page)
- `IN JIMMYS VAULT FIRST PART STICKS ROAMY RESULTS IN BETWEEN STAGE ONE ANSWER PAIRS LAST PART HE SHOWED AT START`

Normalized:
- `IN JIMMY'S VAULT, FIRST PART STICKS ROAMY RESULTS IN BETWEEN STAGE ONE ANSWER PAIRS. LAST PART HE SHOWED AT START.`

## Latest PDF pull check (2026-02-22)
- User replaced local PDF with `The Mr. Beast Files (2).pdf`.
- Fresh extraction produced `311` pages (prior parsed baseline: `294`).
- The same 91-letter instruction remains present in the latest pull (normalized matches on pages `130` and `147`).
- Added tail pages (`295`-`311`) are mostly additional writeups for earlier solved puzzles, not a replacement endgame instruction.
- Current conclusion: frontier is still interpreting and operationalizing this same 91-letter instruction.

## Confirmed constants
- 91 total boat-page lines.
- Icon counts: 51 boat, 15 car, 9 horse, 16 plane.
- Boat color labels:
- Brown = THE PIONEER (THE GREAT ROUNDUP)
- Silver = THE TIVOLI (THE SKY COLOSSUS)
- Purple = THE ALBION (THE MAGIC RING)
- Green = THE VEGA (THE FLYING SAUCER)
- Gold = THE SPHINX (THE EYE OF HORUS)

## Endgame framing assumptions
- `ROAMY` means the Beast Travel globe mascot/entity (user clarification).
- "Roamy results" most likely means extracted results from beast.travel destinations.
- "Stage one answer pairs" likely means pairwise ordering/paired grouping of Stage 1 answers.
- "Last part he showed at start" likely points to a start-of-video/commercial artifact.

## Canonical pairing input (generated)
- File: `memory-bank/analysis/stage1-answer-pairs.tsv`
- Source: `memory-bank/parsed/stage1-delfinadap-51.tsv`
- Pairing method: index-order pairwise (1-2, 3-4, ... 49-50, with 51 as tail item)
- Pair count: 25 full pairs + 1 tail row

## Car-row status (blocker area)
Locked car line mappings (11/15):
- line 1 -> MOSUL IRAQ
- line 4 -> ARZAMAS RUSSIA
- line 5 -> CASPER WYOMING
- line 11 -> GIRESUN TURKEY
- line 15 -> BAKU AZERBAIJAN
- line 25 -> SURAT INDIA
- line 26 -> LASCENSION QUEBEC
- line 33 -> BEATTY NEVADA
- line 41 -> ISTANBUL TURKEY
- line 43 -> VISBY SWEDEN
- line 66 -> MARQUETTE MICHIGAN

Candidate car mapping (1/15):
- line 7 -> GENOA ITALY (from clue-board image; matches `5-5` and Y-position)

Remaining unresolved car rows (3/15):
- line 6 pattern `7`, icon letter = `M` at word1 pos1
- line 32 pattern `5-9`, icon letter = `M` at word1 pos1
- line 37 pattern `4-7`, icon letter = `U` at word1 pos2

Working clue labels behind unresolved cars:
- FURFURACEOUS -> Home of Peace
- HEKISTOTHERM -> Capital of the Plains
- SALAMANDROID -> Lady of the Sea
- SCAPULOMANCY -> Island of Death

## Clue-board candidate additions (new image pass)
- line 87 -> TASHKENT UZBEKISTAN (candidate)
- line 89 -> TIJUANA MEXICO (candidate)
- line 90 -> MONTREAL CANADA (candidate)
- line 91 -> WICHITA KANSAS (candidate)
- These came from the latest spreadsheet-style board images and are not yet promoted to confirmed.
- Latest reassessment file: `memory-bank/analysis/random-clues-assessment.md`
- Reassessment outcome: no additional row promotions from the latest `random_clues` crops; unresolved boat multis remain line `8/16/28/57`.

## Reconciliation pass (2026-02-21)
- Built a strict candidate reconciliation pipeline:
  - script: `memory-bank/analysis/reconcile_trips_by_boat_candidates.py`
  - script now auto-syncs the embedded candidate JSON in `trips-by-boat-final-solve.html`
  - output JSON: `memory-bank/analysis/trips-by-boat-row-candidates-reconciled.json`
  - output TSV (flat): `memory-bank/analysis/trips-by-boat-row-candidates-reconciled.tsv`
  - output TSV (1 row per line): `memory-bank/analysis/trips-by-boat-row-candidate-matrix.tsv`
  - summary: `memory-bank/analysis/trips-by-boat-row-candidates-summary.md`
  - open-boat ranking TSV: `memory-bank/analysis/open-boat-candidate-ranking.tsv`
  - open-boat ranking notes: `memory-bank/analysis/open-boat-candidate-ranking.md`
- Current counts from reconciled set:
  - 84 single-candidate rows
  - 4 multi-candidate rows
  - 3 zero-candidate rows
  - by status: `confirmed=36`, `candidate=43`, `deduced=5`, `multi=4`, `open=3`
  - open rows are currently car-only: line `6`, line `32`, line `37`
- New deterministic promotions:
  - line 13 -> `LOWER HUTT NEW ZEALAND` (screenshot-backed)
  - line 22 -> `DIVO COT EDIVOIRE` (screenshot-backed)
  - line 70 -> `DEKALB ILLINOIS` (screenshot-backed)
  - line 71 -> `TOADSUCK ARKANSAS` (concatenated city-token form)
  - line 79 -> `MOSCOW RUSSIA` (deduced via uniqueness pass)
  - line 83 -> `YELLOWSTONE` (deduced via uniqueness pass)
  - focused attack promotions: line 17 `SUCRE BOLIVIA`, line 50 `CASABLANCA MOROCCO`, line 74 `QUEENSLAND AUSTRALIA`, line 76 `DOHA QATAR`
  - atlas-elimination hypotheses promoted as low-confidence singles: line 54 `ALOFI NIUE`, line 67 `MARINA GORKA BELARUS`, line 72 `SUNGAI SIPUT MALAYSIA`, line 75 `KUTNA HORA CZECHIA`, line 86 `ANTANANARIVO MADAGASCAR`

## Focused open-boat attack (2026-02-21)
- Added a dedicated notes file: `memory-bank/analysis/trips-by-boat-open-boat-focused-attack.md`.
- Strategy: use clue-corpus mentions + strict geometry and icon-letter validation before promotion.
- Remaining unresolved boat rows are multi-candidate (not zero-candidate):
  - line 8 (`8-8`, green boat, `S` at word2 pos4): `BOBONONG BOTSWANA` | `COLUMBIA MISSOURI` | `GABORONE BOTSWANA` | `RAMOTSWA BOTSWANA` | `TLOKWENG BOTSWANA`
  - line 16 (`7-7`, silver boat, `R` at word1 pos7): `CALABAR NIGERIA` | `JUPITER FLORIDA` | `SHKODER ALBANIA` | `TANGIER MOROCCO` | `WETZLAR GERMANY` | `WINDSOR ONTARIO`
  - line 28 (`10-5`, green boat, `S` at word1 pos6): `ANKLESHWAR INDIA` | `CHALISGAON INDIA` | `FORBESGANJ INDIA` | `KATSUSHIKA JAPAN` | `NAWANSHAHR INDIA` | `SANKESHWAR INDIA`
  - line 57 (`5-5`, gold boat, `E` at word2 pos2): `SEOUL SEOUL` | `DELHI DELHI` | `PATAN NEPAL` | `PLANO TEXAS` | `RUIRU KENYA` | `SANAA YEMEN` | `THIKA KENYA`
- Latest corpus-weighted clue pass:
  - line 57 currently has strongest clue-corpus support for `SEOUL SEOUL` (still kept as multi until direct board evidence).
  - lines 8/16/28 still have no direct source-backed winner from local corpus mentions.
- Ranking artifacts generated:
  - `memory-bank/analysis/rank_open_boat_candidates.py`
  - `memory-bank/analysis/open-boat-candidate-ranking.tsv`
  - `memory-bank/analysis/open-boat-candidate-ranking.md`
- Note: lines `54/67/72/75/86` are atlas-derived singletons and remain provisional until source-backed.

## Hidden HTML inspection (2026-02-21)
- `https://beast.travel/home/trips-by-boat/`
- Found only the already-known hidden widget text: `THERE ARE NO PUZZLES HIDING IN THE CODE. -SHANE` (appears twice in hidden Elementor blocks).
- No additional hidden clue payload found in comments or script config.
- `https://mrbeast.salesforce.com/`
- No analogous hidden puzzle payload found in comments/hidden blocks.
- Markup is mostly standard navigation, analytics, and visible hint content.

## Current bottleneck
- Final code phrase is still not deterministic because the exact transformation implied by:
- "sticks roamy results in between stage one answer pairs"
- and "last part he showed at start"
- is not yet fully locked.

## Count sanity checks
- Stage 1 answers available: 51 (from `stage1-delfinadap-51.tsv`).
- Pairwise grouping gives 25 full pairs + 1 tail.
- Non-boat beast.travel rows ("Roamy results" candidate set): 40.
- This count mismatch suggests we still need the exact intended unit of insertion (words, letters, pairs, or filtered subset).

## Hypothesis tracker (active)
- H1 (in progress): Stage 1 "answer pairs" means pairwise by index order from `stage1-delfinadap-51.tsv`.
- H2 (in progress): "Roamy results" means beast.travel result strings inserted between those Stage 1 pairs.
- H3 (open): "Last part he showed at start" source target is one of:
- Super Bowl commercial start
- Bank video start
- Salesforce site opening scene/content
- H4 (open): Final submit format may require normalized uppercase no punctuation no diacritics.

## Next steps (active)
1. Complete the location-name hardening pass:
- promote one of the four boat multi rows (`8/16/28/57`) using fresh board evidence,
- lock remaining car rows (`6/32/37`),
- freeze one canonical 91-row dataset for deterministic assembly tests.
2. Keep the current frontier instruction pipeline as the primary route:
- `IN JIMMY'S VAULT ... ROAMY RESULTS ... STAGE ONE ANSWER PAIRS ...`
- test only constrained operator families with explicit reproducibility.
3. Start a parallel Hint #15 Sudoku workstream:
- populate `memory-bank/analysis/million-sudoku-tracker.tsv` (`000001` to `000025`),
- record per-Sudoku encryption pattern hypothesis,
- capture isolated detail and subtotal,
- compute running total of isolated details.
4. Integrate both branches once either yields deterministic outputs:
- location-name branch output(s),
- Sudoku branch Stage 1 answer output(s).
5. Rank candidate final code strings only after both branch inputs are represented in one reproducible assembly recipe.

## Work log
- 2026-02-21: Added reconciliation script and generated per-row candidate matrix files (JSON + TSV).
- 2026-02-21: Upgraded HTML dashboard to render reconciled statuses (`confirmed`, `candidate`, `deduced`, `multi`, `open`) and all candidates per line.
- 2026-02-21: Added deterministic line promotions for 13, 22, 70, 79, and 83 from strict consistency + screenshot evidence.
- 2026-02-21: Created dedicated endgame monitoring docs (HTML dashboard + solve notes + human clarification queue).
- 2026-02-21: Added hypothesis tracker H1-H4 for explicit test-driven progress.
- 2026-02-21: Generated canonical Stage 1 pair input file `stage1-answer-pairs.tsv`.
- 2026-02-21: Pulled Google Doc snapshot to `memory-bank/raw/google-doc-main.txt` for local reference.
- 2026-02-21: Added Trips-by-Boat mirror board section to `trips-by-boat-final-solve.html` (91 lines, slot geometry, icon positions, known/candidate fill status).
- 2026-02-21: Ingested new clue-board images and promoted line 7 to car candidate (`GENOA ITALY`).
- 2026-02-21: Completed hidden-HTML inspection pass for Trips-by-Boat and Salesforce home pages.
- 2026-02-21: Added atlas-elimination hypothesis pass for unresolved boat rows; promoted low-confidence singles, then resolved the prior line-22 multi via screenshot evidence.
- 2026-02-21: Updated reconciliation documentation to current live counts (`84` single, `4` multi, `3` zero) and explicit unresolved boat multi pools (`8/16/28/57`).
- 2026-02-21: Pulled latest Google Doc export to `memory-bank/raw/google-doc-main-latest.txt` and re-ran clue-corpus weighting for the four unresolved boat rows.
- 2026-02-21: Added reproducible open-boat candidate ranking script/output (`rank_open_boat_candidates.py`, TSV, and MD).
- 2026-02-21: Added `random-clues-assessment.md`; latest screenshot pass reconfirmed anchors but did not collapse any of the four unresolved boat multi rows.
- 2026-02-22: Ingested official `HINT #13` screenshot (`FEB 21`), indicating Puzzle Card now exposes many options for one logic-puzzle family; updated strategy toward explicit option-pool modeling.
- 2026-02-22: Ingested Puzzle Card chat evidence for Hint #13 (Botez/chess branch): "play the game", "longest WCC game", and "only end pieces matter."
- 2026-02-22: Captured Slackbot policy behavior: direct confirmations denied; structured candidate Puzzle Card entries are required for guided evaluation.
- 2026-02-22: Captured Slackbot's explicit assumption-check response and added `hint13-candidate-matrix.tsv` for A/B candidate-card runs.
- 2026-02-22: Added hard interaction constraints for Hint #13 workflow: `500`-char message limit and no cross-card memory.
- 2026-02-22: Added compact in-card prompt pack `hint13-500char-prompts.md` and updated playbook for self-contained A/B card messaging.
- 2026-02-24: Ingested official `HINT #15` (`FEB 23`) from live source and updated frontier plan to parallel tracks (location-name assembly + million-Sudoku extraction).
- 2026-02-24: Added `hint15-frontier-impact.md` and linked it from the HTML dashboard.
- 2026-02-24: Added `million-sudoku-tracker.tsv` with seed rows for Sudoku IDs `000001`..`000025`.

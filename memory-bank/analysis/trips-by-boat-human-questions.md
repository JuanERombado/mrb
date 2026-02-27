# Trips by Boat - Human Clarification Queue

Last updated: 2026-02-22
Purpose: Track questions where human context may unblock progress faster than brute-force search.

## Confirmed by user
- `ROAMY` refers to the Beast Travel mascot (personified globe character).
- Some puzzles intentionally hide signal via same-color cross-outs, making OCR/AI extraction unreliable.

## Open questions
1. What is the intended canonical source of truth for Stage 1 ordering and pairing?
- Why it matters: "Stage one answer pairs" can produce different outputs if ordering changes.
- Current default in use: `memory-bank/analysis/stage1-answer-pairs.tsv` built from `stage1-delfinadap-51.tsv` by index pairing.
- Needed from human: confirm this should remain canonical, or provide preferred replacement ordering.

2. Does "last part he showed at start" map to:
- the Super Bowl commercial opening shot,
- the bank video opening shot,
- or the Salesforce site opening element?
- Why it matters: this changes the final suffix/prefix candidate space substantially.
- Needed from human: whichever source your solving group currently treats as authoritative.

3. For unresolved car clues, do you have any community-verified exact nickname citations for:
- Home of Peace
- Capital of the Plains
- Lady of the Sea
- Island of Death
- Why it matters: exact nickname usage (Hint 11 literal rule) resolves remaining line-format ambiguity.
- Current candidate promoted from new clue-board image: line 7 -> `GENOA ITALY` (still needs community confirmation).

4. You mentioned a private Google Doc with Mr B subreddit intelligence.
- Current status: the provided Google Doc ID is directly accessible and now mirrored locally at `memory-bank/raw/google-doc-main.txt`.
- Needed from human: if there is a different private doc or tab not in that export, paste key excerpts locally.

5. Which exact set is intended by "Roamy results"?
- Why it matters: Stage 1 pair count (25 pairs + 1 tail) does not naturally align with 40 non-boat beast.travel rows.
- Needed from human: your team's current interpretation of whether "results" means full destination strings, extracted letters only, or a filtered subset.

6. Can your group confirm these new clue-board late-line candidates?
- line 71 -> TOADSUCK ARKANSAS
- line 74 -> QUEENSLAND AUSTRALIA
- line 76 -> DOHA QATAR
- line 50 -> CASABLANCA MOROCCO
- line 17 -> SUCRE BOLIVIA
- line 87 -> TASHKENT UZBEKISTAN
- line 89 -> TIJUANA MEXICO
- line 90 -> MONTREAL CANADA
- line 91 -> WICHITA KANSAS
- Why it matters: these candidates materially improve endgame assembly and reduce open slots in the mirror board.

7. Can your group confirm or reject these atlas-derived single-candidate rows?
- line 54 -> `ALOFI NIUE`
- line 67 -> `MARINA GORKA BELARUS`
- line 72 -> `SUNGAI SIPUT MALAYSIA`
- line 75 -> `KUTNA HORA CZECHIA`
- line 86 -> `ANTANANARIVO MADAGASCAR`
- Why it matters: these are mathematically valid fills from world-atlas elimination, but not yet traced to puzzle-source evidence.

8. For unresolved boat multi rows (8, 16, 28, 57), can you share crops that show at least one non-icon letter in each row?
- Why it matters: one fixed crossing letter usually collapses each row from 5-7 options to 1.
- Best evidence format:
  - include whole row with row number/nearby solved anchors, and
  - avoid heavy blur/compression around letter edges.

9. Can you share a full Puzzle Card capture for the puzzle referenced by Salesforce `HINT #13` (dated `FEB 21`), especially the part showing an "assortment of options"?
- Why it matters: this may be the authoritative option list needed to pick among remaining multi-candidate rows and finish endgame assembly.

10. From the Puzzle Card Hint #13 branch, can you capture the exact chess-specific prompts/results (game identifier, final-board features, and any option list shown)?
- Why it matters: Beastbot now points to "longest WCC game" and "only pieces at the end matter"; exact wording/options are needed to convert this into deterministic constraints.
- Status update (2026-02-22): partial evidence captured. Slackbot requires structured candidate entries and refuses direct confirmation.

## Resolved questions log
- 2026-02-21: Resolved that `ROAMY` means the mascot and not an external code word.
- 2026-02-21: Confirmed direct access to provided Google Doc export and ingested local snapshot.
- 2026-02-21: Screenshot evidence promoted line 13 to `LOWER HUTT NEW ZEALAND`.
- 2026-02-21: Screenshot evidence promoted line 70 to `DEKALB ILLINOIS`.
- 2026-02-21: Latest clue-board crop promoted line 22 to `DIVO COT EDIVOIRE`.

# Trips by Roamy Retry Constraints (2026-02-26)

## What to trust first (highest confidence)
1. Official Hint #17 text (not Slackbot): Roamy is an organizer tool, not a new puzzle.
2. "No new information required": inputs should come from already solved material.
3. The page structure: 40 rows, each row has 3 slots.
4. The seeded icon rows (2/23/29) are examples/guidance, not guaranteed fixed final rows.

## What to treat as soft-only (low confidence)
- Slackbot yes/no constraints about column behavior and row order.
- Slackbot gave contradictory answers across cards and sessions.
- Use Slackbot for hypothesis generation only.

## Stable working model for now
1. Fill all 40 rows with previously gathered tokens.
2. Assume reusable source items are allowed unless a hard clue forbids reuse.
3. Prioritize the pattern from Trips by Boat instruction:
   - "ROAMY RESULTS IN BETWEEN STAGE ONE ANSWER PAIRS"
4. Test candidates as sets first (not sequence-first), then apply ordering only if needed.

## Immediate next action
Build a 40-row candidate sheet with columns:
`row | col1_source | col2_source | col3_source | rationale | confidence`

Use source families:
- Stage 1 pair table
- Trips-by-Boat outputs (including icon-derived token layer)

## If you still want Slackbot follow-ups (strict and short)
Use one card only, one question per message, and ask for one-letter output.

1. `For Hint #17, choose one row model only: A) Stage1-left | Roamy-result | Stage1-right B) Roamy | Stage1 | Roamy C) Other. Reply A/B/C only.`
2. `Rows 2/23/29: choose one only: A) guidance examples B) fixed final rows C) mixed. Reply A/B/C only.`
3. `Must all 40 rows be populated with valid triples for final evaluation? Reply YES/NO only.`
4. `Can a single Stage1 pair be reused across multiple rows? Reply YES/NO only.`
5. `For Hint #17, minimal required input set: A) Stage1 pairs + Trips-by-Boat outputs B) A + trip captions C) A + Sudoku D) Other. Reply A/B/C/D only.`
6. `If your previous answer conflicts with this card history, reply CORRECTION:<new_letter_or_yes_no>. Otherwise reply CONFIRM.`

## Operational guardrail
If Slackbot output conflicts with official hint text, keep the official hint and mark Slackbot response as low-confidence.

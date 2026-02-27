# Hint #13 Prompt Pack (<=500 chars)

Last updated: 2026-02-22
Use these in Puzzle Card chat. Each prompt is designed to fit under the message limit.

## Rules
- Keep each message under `500` characters.
- Do not rely on other cards; each message must include core context.
- Ask for assumption critique, not direct answer confirmation.

## Prompt A (piece+color model)
```text
Candidate: WCC 2021 Carlsen vs Nepomniachtchi Game 6. Model: piece+color only. Final-state model: only the final board matters. Estimated final pieces: 7. Not asking for the solution. Based on Hint #13 + Botez clue, rank the weakest assumptions and list the top checks I should run first.
```

## Prompt B (piece+color+square model)
```text
Candidate: WCC 2021 Carlsen vs Nepomniachtchi Game 6. Model: piece+color+square. Final-state model: only the final board matters. Estimated final pieces: 7. Not asking for the solution. Based on Hint #13 + Botez clue, rank the weakest assumptions and list the top checks I should run first.
```

## Prompt C (A/B discriminator)
```text
Same game candidate (WCC 2021 G6). Compare model A (piece+color) vs model B (piece+color+square), both final-board-only. Without giving puzzle answers, what observation would falsify A and require B? Please answer with verification steps only.
```

## Prompt D (longest-definition check)
```text
For Hint #13, I am testing "longest WCC game" interpretations. Candidate is WCC 2021 G6 by move count. Without confirming solutions, what neutral checks should I run to validate that "longest" means move count (not duration or other metrics)?
```

## Prompt E (final-state-only check)
```text
For this Hint #13 candidate, I assume only terminal piece configuration matters and move order is irrelevant. Without confirming correctness, what evidence in clue wording would invalidate that and imply temporal/move-sequence data is required?
```

## Prompt F (force a single discriminator)
```text
Use only Hint #13 text + Beastbot lines ("longest WCC game", "only pieces at end matter"). For this puzzle, what single test would decisively reject model A (piece+color only) and require model B (piece+color+square)? Please give one concrete, puzzle-oriented verification step.
```

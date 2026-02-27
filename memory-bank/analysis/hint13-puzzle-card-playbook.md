# Hint #13 Puzzle Card Playbook (2026-02-22)

Purpose: Use the format Slackbot asked for so it can evaluate logic/process even when it refuses direct confirmations.

## Confirmed interaction rules
- Direct requests like "which game is it?" or "list all options" are refused.
- Slackbot asks for structured candidate entries with:
  - candidate WCC game (players + year),
  - representation model (`piece types` vs `piece+color+square`),
  - estimated final piece count,
  - whether only final board state matters vs move order.
- New hard constraints from user testing:
  - message limit is about `500` characters,
  - Puzzle Cards do not share memory (each card is isolated).

## Operating model (required because cards are isolated)
- Treat each card as self-contained.
- In every message, include enough context to stand alone:
  - candidate game,
  - model (`piece+color` vs `piece+color+square`),
  - final-piece estimate,
  - final-board-only assumption.
- Run A/B model comparisons in the same card thread whenever possible.
- Keep prompts short enough to fit within `500` chars.

## Candidate card template
Use one Puzzle Card per candidate. Paste this into Notes:

```text
Candidate game:
World Chess Championship [year], [players], [game number if known].

Why this candidate:
[short reason]

Representation model:
[piece types only] OR [piece+color only] OR [piece+color+square]

Final-position estimate:
[number of pieces remaining]

State model:
[final board state only] OR [final board + move order]

Question for evaluation:
Given Hint #13 wording, what parts of this model are weakest and what should I verify next?
```

## Compact message template (card-safe)
Use this for chat messages after creating/updating a card:

```text
Candidate: [WCC game + year + game no.]
Model: [piece+color only OR piece+color+square]
Final estimate: [count]
State: [final board only]
Not asking for solution. Please rank weakest assumptions and next verification checks.
```

## Suggested first candidates
1. `Carlsen vs Nepomniachtchi, 2021, Game 6`
- Reason: widely known as the longest WCC game by move count.
- Start with model A: `piece+color only`, `final board state only`, `7 pieces`.
- Then model B: `piece+color+square`, `final board state only`, `7 pieces`.

2. `Karpov vs Korchnoi, 1978, Game 5`
- Reason: former longest WCC game (historical fallback candidate).
- Start with model: `piece+color only`, `final board state only`.

## Practical prompt to send after creating the card
```text
I added this candidate using your requested format.
Please critique the logic and tell me which assumptions to test first:
- game identity,
- representation model,
- final piece count,
- final state vs move order.
```

## Output to capture for Codex
- Any response that mentions:
  - "focus on only final pieces",
  - "track color",
  - "track squares",
  - "piece count",
  - or comparison hints between candidates.

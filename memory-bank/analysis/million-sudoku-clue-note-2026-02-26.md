# Million Sudoku / Wordoku Note (2026-02-26)

Source: user screenshot of Beastbot responses in Puzzle Card (`Puzzle name: 3`).

## Reported clue text
- "This is likely a wordoku."
- "Not all lines are straight."
- "When you're done, look in the columns where we didn't give you any clues."
- "Your answer goes from top to bottom, but not straight down."
- "The answer is in a zigzag pattern in the two neighboring columns with no numbers."

## Working interpretation
- This appears to be a Stage 1 Sudoku-branch extraction rule.
- It likely describes how to read an answer after solving a board:
  - read from top to bottom,
  - in a zigzag across two adjacent unnumbered columns.

## Reliability
- Treat as medium confidence until reproduced on the underlying board.
- Use as a concrete test candidate in the Sudoku tracker pipeline.

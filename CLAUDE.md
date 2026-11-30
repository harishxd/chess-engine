# Chess Bot — Learning Project

This is a **learning project**, not a "build it for me" project. The goal is to build a chess bot in plain Python **from scratch, with no libraries**, and understand every line.

## How to teach me (important)
- **Do not write the project code for me.** Explain, give small examples, give exercises, review what I write.
- Keep each reply **short**: one small sub-topic at a time. Long lessons overwhelm me.
- Format notes as **Problem + Solution** pairs. I copy them into a physical notebook.
- Keep a running **Questions log** and **Bug log** (below). Add to them when I ask something or hit a bug.
- Correct misunderstandings gently, then give a tiny exercise and wait for me.
- I learn best by tracing code step by step (Python Tutor / pythontutor.com helped a lot).
- My chess level is about 300–400 Elo. I know Python basics; I don't know C/C++.

## Roadmap
- **Phase 0 — Basics** ← *current*
  - Part A: Python refresh (2D lists, tuples, copy trap) — done
  - Part B: Recursion (countdown, count_up, factorial, sum_list, branching `flips`) — done (~50–70% understood; revisit with paper tracing)
  - Part C: Tic-tac-toe → board ✅ → empty_squares ✅ → **winner check (in progress)** → human vs. human → minimax bot
- Phase 1 — Board representation (8×8 list, print, coordinates "e2" ↔ (6,4), turn)
- Phase 2 — Move generation per piece
- Phase 3 — Legal moves (check, checkmate, stalemate, castling, en passant, promotion, perft testing)
- Phase 4 — Playable human vs. human game in terminal
- Phase 5 — Bot: random → material evaluation → minimax (goal: ~300–600 Elo)
- Phase 6 — Stronger: alpha-beta, piece-square tables, move ordering, quiescence, iterative deepening, transposition table

## Where I stopped
File: `Phase_0/Part_C_tic-tak-toe.py`. Has `board` (flat list of 9), `print_board`, `empty_squares`.

Last lesson given — **winner check**:
```python
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]

def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None
```
My exercise: test it with (1) X on 0,1,2 → `X`, (2) O on 2,4,6 → `O`, (3) empty board → `None`.
Also pending small fix: remove `print(result)` from inside `empty_squares` (functions should return; print outside).

Next after that: human vs. human tic-tac-toe game loop, then minimax.

## Questions log
| # | Question | Answer |
|---|---|---|
| Q1 | List vs. tuple? | List `[]` can change; tuple `()` can't. Use a tuple for fixed things like squares. |
| Q2 | How does recursion "wait"? | A call pauses the current line; each copy keeps its own values and resumes later (stack of plates). |
| Q3 | How do 2 recursive calls work? | Finish call A completely (everything inside it), then call B. |
| Q4 | Why does code run after `return`? | `return` ends only the current copy; the caller wakes up and continues from its next line. |
| Q5 | Is recursion hard, or am I slow? | It's hard. Branching recursion is intermediate; 50% after one session is normal. Paper tracing + sleep help. |
| Q6 | `return` vs. `print`? | `print` shows on screen; `return` hands the value back to the caller. |

## Bug log
| # | Bug | Cause | Fix |
|---|---|---|---|
| 1 | `TypeError: str.join() takes exactly one argument (0 given)` | Called `" ".join()` with nothing inside | `" ".join(row)` |
| 2 | Called a function, nothing showed up | `return` gives a value back, it doesn't display it | `print(func())` or save it in a variable |

# CS 115 - Introduction to Computer Science (Python)

Homework, labs and in-class exercises from Stevens CS 115: recursion, map/reduce, memoization, binary arithmetic, run-length compression, the HMMM assembly simulator, classes, and small games.

## How to run

Python 3. Most files import the course helper `cs115.py` from this folder.

```bash
python3 -m pytest -q test_*.py     # run every test file
python3 hw13.py                    # e.g. play Connect Four
```

`hw5.py`, `csgrid.py`, `lifegraphics.py` use `turtle` (needs Tk). `lab5.py` needs the course word list `3esl.txt` next to it (not in this repo).

## Projects

| Project | Changes | Checked |
|---|---|---|
| hw1.py | 1 fix | Primes below 30 match the expected list. |
| hw3.py | 1 fix | Checked `wordScore`, `wordsWithScore`, `giveChange`, `take`, `drop` by hand-computed examples. |
| hw5.py | 1 fix | All printed values compared against an independent implementation. |
| hw7.py | 1 fix | 200 random additions and base round-trips checked. |
| hw8.py | 2 fixes | `python3 -m pytest hw8.py`: 2 passed. |
| hw10.py / musicrecplus.py | 8 fixes | Scripted a full session (new user, r/p/h/m/e/q) against a sample data file and checked every answer. |
| hw11.py | 2 fixes | Checked that `opt_play` always leaves a nim-sum of 0 when one is possible, for every 3-pile game up to 5 per pile, and played a game through. |
| hw12.py | 3 fixes | `test_date.py`: 10 passed (was 3 failing); `dow()` checked against Python's `datetime` for several dates. |
| hw13.py | 5 fixes | Horizontal, vertical, both diagonals, no wrap-around, full column and delete all tested. |
| lab1.py, lab2.py | 2 fixes | `test_lab1.py` and `test_lab2.py` now run: 12 and 6 passed (both failed to import before). |
| lab5.py | 1 fix | Edit distance and suggestions checked on a small word list. |
| lab8.py | 1 fix | Ran the Fibonacci program through the assembler and simulator: `0 1 1 2 3 5 8 13`. |
| lab9.py | 1 fix | - |
| life.py | 1 fix | A blinker on a 6x5 board oscillates correctly. |
| In-class exercises | 6 fixes | Every `.py` file now compiles. |
| Test files | 1 fix | All 11 test files pass: 93 tests. |

## Changes in detail

The original code and structure were kept; each item below says what was wrong and what was done.

### hw1.py - functions and map/reduce

Factorial, mean, divisibility helpers and a primality test.

- Wrote the missing `prime(n)` (the file said it was never done), built from the existing `divides(n)` helper with `map`/`reduce`.

*Checked:* Primes below 30 match the expected list.

### hw3.py - change making, Scrabble scores, take/drop

Recursive coin change, Scrabble word scores and list slicing helpers.

- `wordScore` named its parameter `scorelist` but used `scoreList` in the body, so calling it raised `NameError`. Renamed the parameter.

*Checked:* Checked `wordScore`, `wordsWithScore`, `giveChange`, `take`, `drop` by hand-computed examples.

### hw5.py - memoized Lucas numbers and coin change, turtle tree

Memoized recursion and a recursive turtle drawing.

- Moved the demo prints and the turtle drawing under `if __name__ == "__main__":` so importing the file no longer opens a window. Logic unchanged (results were already correct).

*Checked:* All printed values compared against an independent implementation.

### hw7.py - base conversion and binary addition

Number-to-base conversion and a ripple-carry binary adder built from a full-adder table.

- No changes needed.

*Checked:* 200 random additions and base round-trips checked.

### hw8.py - adaptive run-length encoding (RLE+)

Compresses binary strings, picking the run-length width from the average run length.

- `test_uncompressA` passed an *uncompressed* string to `uncompressA`; it now checks `uncompressA(compressA(s)) == s` for every sample string.
- Removed unreachable `return None # TO DO` left after the real return.

*Checked:* `python3 -m pytest hw8.py`: 2 passed.

### hw10.py / musicrecplus.py - music recommender

Stores users' favorite artists in `musicrecplus.txt` and recommends artists from the most similar user. `hw10.py` was an unfinished start; the real assignment is `musicrecplus.py`.

```bash
python3 musicrecplus.py
```

- `hw10.py` crashed on `Pref_file = something`; it now just runs `musicrecplus.main()`.
- `drop()` stopped as soon as one list ran out, losing the remaining recommendations; it now keeps them.
- Artist lists read from the file were never sorted (the matching functions require sorted lists) and the stripped names were computed and then thrown away. Both fixed.
- With several equally good users, recommendations are now combined into one sorted list without repeats.
- Menu option `e` cleared the saved list before reading it (it was the same list object); it now starts a fresh list.
- Option `m` reloaded the file and discarded the current user's unsaved preferences; removed the reload.
- The menu called itself after every choice (and so did the options), which eventually hits Python's recursion limit; it is now a loop.
- Blank or malformed lines in the data file are skipped instead of crashing.

*Checked:* Scripted a full session (new user, r/p/h/m/e/q) against a sample data file and checked every answer.

### hw11.py - Nim against an optimal computer player

Nim with the nim-sum strategy.

```bash
python3 hw11.py
```

- The user could never take a whole pile (`y >= piles[pnum]` rejected it) although the rules allow it. Changed to `>`.
- Typing anything other than a number crashed the game; added a `read_int` helper that asks again.

*Checked:* Checked that `opt_play` always leaves a nim-sum of 0 when one is possible, for every 3-pile game up to 5 per pile, and played a game through.

### hw12.py - Date class

Date arithmetic: tomorrow/yesterday, adding days, differences, day of week.

- `yesterday()` ignored leap years (March 1, 2016 went to February 28).
- `diff()` started counting at -1, so it was one day short whenever the first date was later.
- `test_date.py` imported a module named `date`; the class lives in `hw12.py`, so the test now imports `hw12 as date`.

*Checked:* `test_date.py`: 10 passed (was 3 failing); `dow()` checked against Python's `datetime` for several dates.

### hw13.py - Connect Four

A Connect Four board class with a two-player game loop.

```bash
python3 hw13.py
```

- `allowsMove` returned True if *any* cell on the board was empty, so full columns accepted moves (that were then silently dropped).
- `delMove` had its bounds check inverted and never removed anything.
- `winsFor` never reset its counter between rows/columns, so a 'four' could wrap from the end of one row to the start of the next, and the diagonal check could never return True. Rewritten to check all four directions from every cell.
- Added a tie (`isFull`) so a full board ends the game instead of looping forever; non-numeric input no longer crashes.
- The game started at import time with a 6-wide, 7-tall board; it now starts only when run directly, with the standard 7x6 board.

*Checked:* Horizontal, vertical, both diagonals, no wrap-around, full column and delete all tested.

### lab1.py, lab2.py - recursion basics

`e(n)` approximation; dot product, explode, index, remove, filter, deep reverse.

- `lab1.py`: the honor pledge was not a comment, so the file was a syntax error.
- `lab2.py`: `odd()` was left without a colon or body (syntax error); finished it.

*Checked:* `test_lab1.py` and `test_lab2.py` now run: 12 and 6 passed (both failed to import before).

### lab5.py - spell checker with memoized edit distance

Suggests the closest dictionary words by edit distance.

- Prints a clear message if the course word list `3esl.txt` is missing instead of a traceback.

*Checked:* Edit distance and suggestions checked on a small word list.

### lab8.py - HMMM assembly programs

Small HMMM programs (factorial, Fibonacci, ...) run with `hmmmAssembler.py`/`hmmmSimulator.py`.

- No changes needed.

*Checked:* Ran the Fibonacci program through the assembler and simulator: `0 1 1 2 3 5 8 13`.

### lab9.py - Mandelbrot set

Draws the Mandelbrot set to a PNG with `cs5png.py`.

- The drawing ran on import; moved it under `if __name__ == "__main__":`.

### life.py - Game of Life

Conway's Game of Life on a 2D list.

- `copy()` passed (rows, columns) to `createBoard(width, height)` the wrong way round, which broke every non-square board.

*Checked:* A blinker on a 6x5 board oscillates correctly.

### In-class exercises

`class_*.py`, `recursion.py`, `review functions.py`, `binsearchEx.py`, `member.py`, `sortEx.py` and others.

- `class_930.py`: missing colon (syntax error); the memoized LCS compared `S2` with itself, assigned `memo = [...] = answer`, and never called its helper (always returned None).
- `recursion.py`: `maxLen` was a syntax error; `mySum` returned None.
- `review functions.py`: unclosed bracket (syntax error); `col_rev` flattened sublists; a second `mystery` silently replaced the first and called an undefined `myst` (renamed to `mystery2`).
- `binsearchEx.py`: `binsearch` was an unfinished placeholder; implemented it so its own tests pass.
- `member.py`: `prime` misspelled a variable and took `len()` of a lazy `filter`; `map` applied `f` twice.
- `trial one.py` and `Hw reading examples.py` were saved Python shell transcripts, not programs; renamed to `.txt`.

*Checked:* Every `.py` file now compiles.

### Test files

Instructor-provided unit tests.

- `test_hw4.py` expected the first row of Pascal's triangle to be `1` instead of `[1]` (the code was right).

*Checked:* All 11 test files pass: 93 tests.

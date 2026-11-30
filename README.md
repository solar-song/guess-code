# Code Puzzle Toolkit

A small Python toolkit for a Mastermind-style number puzzle. The player guesses a secret 4-digit code and receives two numbers for each guess:

- **Digits correct:** how many digits in the guess appear somewhere in the code, counting duplicates.
- **Positions correct:** how many digits in the guess match the code exactly in the same position.

The toolkit has two scripts:

- **`puz3.py`** is the **solver**. It takes a set of clues and finds every code that satisfies all of them.
- **`puz_generator.py`** is the **generator**. It creates a random puzzle of 4 to 5 clues that has exactly one solution.

## Requirements

- Python 3.8 or newer
- No third-party packages. The scripts use only the standard library (`itertools`, `random`).

## Project Layout

```
your-folder/
├── puz3.py            # solver (also contains the example clue sets)
├── puz_generator.py   # generator (imports puz3.py)
└── README.md
```

Keep both `.py` files in the same folder. `puz_generator.py` imports `satisfies` and `count_matches` from `puz3.py`, so the two scripts always use the same rules for checking clues.

## Quick Start

Solve the example puzzle:

```bash
python puz3.py
```

Generate a new puzzle:

```bash
python puz_generator.py
```

## Clue Format

Each clue is a tuple of three values:

```python
(guess, digits_spec, positions_spec)
```

Both specs use the same syntax:

| Spec    | Meaning                    | Example                                              |
| ------- | -------------------------- | ---------------------------------------------------- |
| `"2"`   | exactly 2                  | `"2"` matches only 2                                 |
| `"2+"`  | at least 2                 | `"2+"` matches 2, 3, or 4                            |
| `"2-"`  | at most 2                  | `"2-"` matches 0, 1, or 2                            |
| `"0-2"` | between 0 and 2, inclusive | `"0-2"` matches 0, 1, or 2                           |
| `"?"`   | unknown, not checked       | matches anything (digits spec only in some examples) |

For example:

```python
("2071", "2+", "1-3")
```

This clue says the code shares at least 2 digits with `2071`, and exactly 1 to 3 of its digits are in the correct position.

## Using the Solver (`puz3.py`)

### Command line

Running `python puz3.py` prints the clues in the `clues` list and every distinct-digit code that satisfies them:

```
clues are:
('2439', '1', '1')
...
Distinct digits only: 1 ['2839']
```

### Solving your own puzzle

`solve()` reads the module-level `clues` list in `puz3.py`. To solve a different puzzle, either edit that list or call `find_solutions()` from the generator, which accepts any list of clues:

```python
from puz_generator import find_solutions

my_clues = [
    ("1234", "2", "0"),
    ("5678", "1+", "1-2"),
    ("9012", "?", "0"),
]

print(find_solutions(my_clues))                     # distinct digits only
print(find_solutions(my_clues, allow_repeats=True)) # repeats allowed
```

### Allowing repeated digits

By default, codes use four different digits. To allow repeats, call `solve(allow_repeats=True)` or pass `allow_repeats=True` to `find_solutions()`. The repeats line in `puz3.py` is commented out. Uncomment it to print those results when running the script.

## Using the Generator (`puz_generator.py`)

### Command line

```bash
python puz_generator.py
```

This prints a ready-to-paste `clues` list, the list of unique solutions (which should

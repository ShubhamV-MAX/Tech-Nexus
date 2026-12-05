# Complex Rearrangement

A small Python command-line program that rearranges the letters of a word, starting at the middle character and moving outward, alternating between left and right.

> **Known issue:** In the current code, the input check rejects every input, so the program always prints `Enter a Valid word.` See [Known Issue and Fix](#known-issue-and-fix).

## Features

- Rearranges a word using a "middle-outward" pattern
- Returns an empty string if `complex_Shift` receives an empty string
- Handles `Ctrl+C` and end-of-input (EOF) without a traceback
- Uses no external libraries

## Requirements

- Python 3.6 or later (the code uses f-strings)

## How to Run

```bash
python Complex_rearrangement.py
```

On some systems, use `python3` instead of `python`.

## How It Works

1. The word is converted into a list of characters.
2. The middle index is calculated as `len(word) // 2`.
3. The middle character is added to a new list first.
4. For each distance from the middle, the left character is added, then the right character, if that position exists.
5. The list is printed, joined into a string, and returned.

```text
Word:    H   E   L   L   O
Index:   0   1   2   3   4
Order:   4th 2nd 1st 3rd 5th

Result:  L E L H O
```

## Examples

These show the output of the rearrangement logic **after applying the fix below**.

| Input    | Middle character | Cipher word |
|----------|------------------|-------------|
| `HELLO`  | `L`              | `LELHO`     |
| `PYTHON` | `H`              | `HTOYNP`    |
| `A`      | `A`              | `A`         |

Sample session:

```text
Give me a word:HELLO
['L', 'E', 'L', 'H', 'O']
The Cipher word is: LELHO
```

## Functions

| Function              | Argument     | Returns | Description |
|-----------------------|--------------|---------|-------------|
| `complex_Shift(word)` | `word` (str) | str     | Rearranges the characters from the middle outward |
| `main()`              | None         | None    | Reads input, validates it, and prints the result |

## Known Issue and Fix

Current code:

```python
if word is not word.isalpha():
```

`word.isalpha()` returns `True` or `False`. The `is not` operator checks whether `word` (a string) is a different object from that Boolean. This is always the case, so the condition is always true.

Corrected code:

```python
if not word.isalpha():
```

With this change, words made only of letters are accepted. Empty input, digits, spaces and symbols are rejected.

## Limitations

- This is a learning exercise in character rearrangement. It is **not secure encryption** and should not be used to protect real passwords.
- No decryption function is included.
- `complex_Shift` prints the intermediate list, which is mainly useful for debugging.

## Possible Improvements

- Add a function that reverses the rearrangement
- Remove the debug `print(joint)`
- Add unit tests
- Rename `complex_Shift` to `complex_shift` to follow PEP 8
- Correct the spelling mistakes in the docstring

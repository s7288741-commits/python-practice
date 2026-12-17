# Day 4 Log — Week 1: `input()` and Type Conversion

**Date:** 2026-12-17 (Thursday)
**Goal:** Read user input, convert between `str`, `int`, `float`, and print neatly with f-strings
**Time:** 2 hrs

## Plan (2 hrs)
- [ ] 20 min — Review Day 3 (quotes, `len()`, indexing, slicing). Retype `05_initials.py` from memory.
- [ ] 60 min — Learn + code: `input()` always returns a string, `int()`, `float()`, `str()`, `type()`, f-strings `f"Hi {name}"`, `round()`, formatting `{x:.2f}`
- [ ] 30 min — Exercises (below)
- [ ] 10 min — Fill this log, then commit and push

## Key ideas
- `input()` always gives a `str`: `"5" + "3"` → `"53"`, but `int("5") + int("3")` → `8`
- Convert with `int("42")`, `float("3.14")`, `str(100)`. Check with `type(x)`.
- `int("abc")` raises `ValueError`. Bad text cannot be converted.
- f-string: `f"{name} is {age} years old"`
- Format decimals: `f"{3.14159:.2f}"` → `"3.14"`
- `int(3.9)` → `3` (cuts the decimal, does not round). Use `round(3.9)` → `4`.

## Exercises
- [ ] 1. `01_add_two.py` — ask for two numbers, print their sum (convert with `int()` first)
- [ ] 2. `02_age_next_year.py` — ask for age, print "Next year you will be N"
- [ ] 3. `03_circle_area.py` — ask for radius (float), print area with 2 decimals (`3.14159 * r ** 2`)
- [ ] 4. `04_bill_split.py` — ask for total bill and number of people, print each share with 2 decimals
- [ ] 5. `05_types.py` — print `type()` of `5`, `5.0`, `"5"`, and `int("5")`, with a one-line comment on each

## Today's notes 
## Day 4 – Python Learning Notes

**What I learned:**
- Taking user input using `input()`.
- Converting input into numeric values using `int()` and `float()`.
- Calculating the area of a circle using `3.14159 * radius ** 2`.
- Splitting a bill equally using division (`/`).
- Formatting decimal output to two places using `:.2f`.
- Checking data types using `type()`.
- Understanding type conversion using `int()`.

**What confused me:**
- Understanding the difference between `int`, `float`, and `str`.
- Understanding how `:.2f` formats decimal output.
- Understanding why `input()` needs type conversion before performing arithmetic.

**Errors I hit and how I fixed them:**
- Practised converting user input into the correct data type before calculations.
- Reviewed the syntax of f-strings and decimal formatting.
- Checked the calculations using different sample inputs.

**Exercises finished: 5 / 5**

**Tomorrow:** Day 5 — practice day: combine Days 1-4 in small programs

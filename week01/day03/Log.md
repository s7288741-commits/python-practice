Day 3 Log — Week 1: Strings Basics
Date: 2026-12-17 (Thursday) Goal: Work with text: quotes, joining, len(), indexing, slicing Time: 2 hrs

Plan (2 hrs)
20 min — Review Day 2 (int, float, / // % **). Retype one Day 2 script from memory.
60 min — Learn + code: single/double/triple quotes, + and * on strings, len(), indexing s[0], s[-1], slicing s[1:4], .upper(), .lower(), .strip(), .replace()
30 min — Exercises (below)
10 min — Fill this log, then commit
Key ideas
"Py" + "thon" → "Python", "ab" * 3 → "ababab"
Indexing starts at 0: "Python"[0] → "P", "Python"[-1] → "n"
Slicing: "Python"[1:4] → "yth" (start included, end excluded)
Strings cannot be changed in place. Methods return a new string.
Exercises
1. 01_name_info.py — ask for a name, print it in upper case, lower case, and its length
2. 02_first_last.py — print the first and last letter of a word
3. 03_reverse.py — reverse a word using slicing [::-1]
4. 04_clean.py — take text with extra spaces, print it stripped, with spaces replaced by -
5. 05_initials.py — ask for first and last name, print initials like S.M.

Today's notes 
## Python Learning – Strings (Day 3)

**What I learned:**
- How to accept string input using `input()`.
- How to convert strings into uppercase using `.upper()` and lowercase using `.lower()`.
- How to find the length of a string using `len()`.
- How to access individual characters using positive and negative indexing.
- How to reverse a string using slicing `[::-1]`.
- How to remove leading and trailing spaces using `.strip()`.
- How to replace spaces with hyphens using `.replace()`.
- How to extract initials from first and last names.
- How to join strings using the `+` operator (string concatenation).

**What confused me:**
- Understanding positive and negative string indexing.
- Understanding the slicing syntax `[::-1]`.
- Differentiating between string methods and built-in functions.

**Errors I hit and how I fixed them:**
- Initially found string indexing and slicing confusing.
- Practised with different words and examples to understand character positions.
- Understood how to use `.upper()`, `.lower()`, `.strip()` and `.replace()` correctly.

**Exercises finished:** 5 / 5

Tomorrow: Day 4 — input() and type conversion
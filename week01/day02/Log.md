Day 2 Log — Week 1: Numbers and Arithmetic
Date: 2026-12-16 (Wednesday) Goal: Numbers in depth: int, float, and the operators + - * / // % ** Time: 2 hrs

Plan (2 hrs)
20 min — Review Day 1 (print, variables, 4 data types, input(), f-strings). Retype one Day 1 script from memory.
60 min — Learn + code: int vs float, / (always float), // (floor), % (remainder), ** (power), operator order, round(), abs()
30 min — Exercises (below)
10 min — Fill this log, then commit
Key ideas
7 / 2 → 3.5, 7 // 2 → 3, 7 % 2 → 1, 2 ** 3 → 8
Order: ** first, then * / // %, then + -. Use brackets when unsure.
Floats are approximate: 0.1 + 0.2 is 0.30000000000000004. Use round(x, 2).
input() returns text. Wrap it in int() or float() before maths.
Exercises
1. 01_calculator.py — ask for two numbers, print sum, difference, product, /, //, %, **
2. 02_even_odd.py — print whether a number is even or odd using %
3. 03_circle.py — radius → area and circumference (pi = 3.14159), rounded to 2 decimals
4. 04_bill_split.py — bill, tip %, people → each person's share
5. 05_digits.py — for a 3-digit number, print its last digit (% 10) and the number without it (// 10)

Today's notes 
Python Learning Log – Day 1

What I learned:
- How to take user input using `input()`.
- How to convert input into integers and floating-point numbers using `int()` and `float()`.
- How to use arithmetic operators such as `+`, `-`, `*`, `/`, `//`, `%` and `**`.
- How to use `if-else` statements to check conditions.
- How to calculate the area of a circle and the average of numbers.
- How to extract individual digits and calculate their sum.
- How to use floor division and modulus to calculate currency denominations.

What confused me:
- Extracting individual digits from a three-digit number.
- Understanding how the remaining amount changes while calculating currency notes.

Errors I hit and how I fixed them:
- Practised using `int()` and `float()` appropriately.
- Worked through examples step by step to understand floor division and modulus.

**Exercises finished:** 5 / 5

Tomorrow: Day 3 — Strings basics: quotes, joining, len(), indexing
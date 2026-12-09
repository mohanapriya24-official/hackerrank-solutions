# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/sqrt-root-value-of-two-data/problem?isFullScreen=true
# Problem     Sqrt root value of two data
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 09:57 p.m.
# Technique   exponentiation-formatting
# Time        O(1)
# Space       O(1)
# Insight     The program calculates the square root of two integers using the exponentiation operator and formats the results to two decimal places.
# Interview   Before: "How would you compute and format square roots?" After: "I use the exponentiation operator for O(1) time complexity and f-string formatting to ensure the output matches the required two-decimal precision for both inputs."
# Pitfalls    (1) Failing to use the f-string format specifier .2f results in default float precision instead of the required two decimal places.  (2) Assuming the input integers are always non-negative, though the problem does not explicitly define behavior for negative inputs.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n1, n2 = map(int, input().split())
sq1 = n1 ** 0.5
sq2 = n2 ** 0.5
print(f"{sq1:.2f} {sq2:.2f}")

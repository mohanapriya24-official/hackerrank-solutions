# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/bookshop-bill-calculator/problem?isFullScreen=true
# Problem     Bookshop Bill Calculator
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:07 p.m.
# Technique   arithmetic-multiplication
# Time        O(1)
# Space       O(1)
# Insight     The program calculates the total bill by multiplying the input integer representing the number of books by the constant unit price of ten dollars.
# Interview   Before: "How would you calculate the total cost for a given number of books?" After: "I would multiply the input by ten, resulting in O(1) time and space complexity, ensuring the output matches the required string format exactly."
# Pitfalls    (1) Failure to match the exact output string format including the dollar sign and the specific text prefix.  (2) Assuming the input might be a float when the problem specifies an integer input.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
book=int(input())
print(f"The total cost is: ${book*10}")

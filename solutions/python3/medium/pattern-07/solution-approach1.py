# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-07/problem?isFullScreen=true
# Problem     Pattern-07
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:27 p.m.
# Technique   iterative-string-multiplication-pattern
# Time        O(n^2)
# Space       O(n)
# Insight     The program constructs a symmetric diamond-like pattern by iterating from one to n and then back down to one, printing strings of spaces followed by asterisks.
# Interview   Before: "How would you print a symmetric star pattern of size n?" After: "I would use two loops to print increasing and then decreasing rows of stars, resulting in O(n^2) time complexity and O(n) space complexity for string generation."
# Pitfalls    (1) Incorrect range bounds in the second loop causing an extra or missing middle row.  (2) Miscalculating the number of leading spaces, which must be n minus the current row index.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * i)

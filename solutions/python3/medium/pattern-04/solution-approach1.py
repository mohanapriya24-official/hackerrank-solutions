# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-04/problem?isFullScreen=true
# Problem     Pattern-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:13 p.m.
# Technique   absolute-difference-pattern-generation
# Time        O(n^2)
# Space       O(n)
# Insight     The algorithm calculates the distance from the middle row to determine the number of leading spaces and the spacing between two asterisks for each row in a diamond-like structure.
# Interview   Before: "How would you print a diamond pattern of size n?" After: "I would use the absolute difference between the current row index and the midpoint to derive the spacing, resulting in O(n^2) time complexity to print the n-by-n character grid."
# Pitfalls    (1) The range(1, 2 * n) loop excludes the final row if the upper bound is incorrectly calculated.  (2) The inner_spaces calculation fails if the logic for the middle row is not handled as a special case.  (3) Incorrectly assuming the pattern is a simple square instead of a diamond shape based on the absolute difference.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
for i in range(1, 2 * n):
    dist = abs(n - i)
    spaces = " " * dist
    if dist == n - 1:
        print(spaces + "*")
    else:
        inner_spaces = " " * (2 * (n - 1 - dist) - 1)
        print(spaces + "*" + inner_spaces + "*")

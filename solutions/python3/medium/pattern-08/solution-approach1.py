# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-08/problem?isFullScreen=true
# Problem     Pattern-08
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:25 p.m.
# Technique   conditional-row-printing
# Time        O(n^2)
# Space       O(n)
# Insight     The algorithm iterates through n rows, printing a row of plus signs and spaces for all indices except the middle row, which contains plus signs and dollar signs.
# Interview   Before: "How would you generate this specific pattern?" After: "I iterate from 0 to n-1, using a conditional check to print the middle row with dollar signs and all other rows with spaces. This approach runs in O(n^2) time and O(n) space, correctly handling the input integer n."
# Pitfalls    (1) The middle row calculation n // 2 assumes integer division, which may behave differently for even versus odd inputs.  (2) The string multiplication n - 2 will result in an empty string if n is less than 2, potentially causing unexpected output formatting.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
for i in range(n):
    if i == n // 2:
        print("+" + "$" * (n - 2) + "+")
    else:
        print("+" + " " * (n - 2) + "+")

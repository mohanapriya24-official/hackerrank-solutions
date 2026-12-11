# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-05/problem?isFullScreen=true
# Problem     Pattern-05
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:16 p.m.
# Technique   nested-loop-conditional-printing
# Time        O(n^2)
# Space       O(n)
# Insight     The algorithm iterates through an n-by-n grid, printing an asterisk only when the column index matches the row index or the anti-diagonal index.
# Interview   Before: "How would you print an X-shaped pattern of stars for a given size n?" After: "I iterate through each row and column, placing a star if the current position lies on either diagonal, resulting in O(n^2) time complexity."
# Pitfalls    (1) Failing to handle the trailing spaces correctly, which may cause issues if the output format requires strict adherence to the pattern.  (2) Miscalculating the anti-diagonal index as n-i instead of n-i+1, leading to an incorrect pattern alignment.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

for i in range(1, n + 1):
    row = ""
    for j in range(1, n + 1):
        if j == i or j == n - i + 1:
            row += "*"
        else:
            row += " "
    print(row.rstrip())
    

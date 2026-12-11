# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q33/problem?isFullScreen=true
# Problem     Pattern-11
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:21 p.m.
# Technique   nested-loop-character-increment
# Time        O(n^2)
# Space       O(n)
# Insight     The program maintains a running character counter that increments globally across all rows, printing an increasing number of characters per row starting from 'A'.
# Interview   Before: "How would you print a triangular pattern of characters?" After: "I used a nested loop to print i characters in row i, incrementing the ASCII value globally. This runs in O(n^2) time and O(n) space, where n is the input integer."
# Pitfalls    (1) Failing to reset the character counter correctly if the pattern required row-based resets instead of a global increment.  (2) Incorrectly handling the space separator by adding a trailing space at the end of each row.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
ch = 65
for i in range(1, n + 1):
    row = []
    for j in range(i):
        row.append(chr(ch))
        ch += 1
    print(" ".join(row))

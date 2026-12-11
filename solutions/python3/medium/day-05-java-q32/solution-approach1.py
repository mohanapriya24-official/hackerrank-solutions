# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q32/problem?isFullScreen=true
# Problem     Pattern-10
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:22 p.m.
# Technique   nested-loop-formatted-string-generation
# Time        O(n^2)
# Space       O(n)
# Insight     The program generates a triangular pattern where each row i contains i elements, incrementing a global counter and formatting each integer as a two-digit string.
# Interview   Before: "How would you print a triangular pattern of numbers?" After: "I would use nested loops to track the row index and a running counter, resulting in O(n^2) time complexity, where n is the input integer."
# Pitfalls    (1) Failing to use the :02d format specifier results in single-digit numbers instead of the required zero-padded format.  (2) Incorrectly setting the outer loop range to range(n) instead of range(1, n + 1) causes the pattern to miss the final row.  (3) Using a space separator incorrectly at the end of the line instead of joining the list elements.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
num = 1
for i in range(1, n + 1):
    row = []
    for j in range(i):
        row.append(f"{num:02d}")
        num += 1
    print(" ".join(row))

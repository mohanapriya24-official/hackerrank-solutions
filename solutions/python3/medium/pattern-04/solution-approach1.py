# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-04/problem?isFullScreen=true
# Problem     Pattern-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:13 p.m.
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

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-01-1-3/problem?isFullScreen=true
# Problem     Pattern-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:12 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

for i in range(1, n + 1):
    spaces = " " * (n - i)
    if i == 1:
        print(spaces + "1")
    else:
        letters = "".join(chr(65 + j) for j in range(2 * (i - 1) - 1))
        print(spaces + "1" + letters + "1")

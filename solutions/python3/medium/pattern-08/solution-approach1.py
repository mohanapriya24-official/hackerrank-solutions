# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-08/problem?isFullScreen=true
# Problem     Pattern-08
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:25 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
for i in range(n):
    if i == n // 2:
        print("+" + "$" * (n - 2) + "+")
    else:
        print("+" + " " * (n - 2) + "+")

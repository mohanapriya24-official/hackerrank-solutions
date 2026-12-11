# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q31/problem?isFullScreen=true
# Problem     Pattern-09
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:23 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
num = 1
for i in range(n):
    row = []
    for j in range(n):
        row.append(f"{num:02d}")
        num += 1
    print(" ".join(row))

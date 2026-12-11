# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q32/problem?isFullScreen=true
# Problem     Pattern-10
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:22 p.m.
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

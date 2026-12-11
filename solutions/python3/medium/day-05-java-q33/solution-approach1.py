# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q33/problem?isFullScreen=true
# Problem     Pattern-11
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:21 p.m.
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

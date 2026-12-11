# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-05/problem?isFullScreen=true
# Problem     Pattern-05
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:16 p.m.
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
    

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/sqrt-root-value-of-two-data/problem?isFullScreen=true
# Problem     Sqrt root value of two data
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 09:57 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n1, n2 = map(int, input().split())
sq1 = n1 ** 0.5
sq2 = n2 ** 0.5
print(f"{sq1:.2f} {sq2:.2f}")

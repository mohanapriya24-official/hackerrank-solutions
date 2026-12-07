# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/the-newspaper-agency-11-1/problem?isFullScreen=true
# Problem     The newspaper agency
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:05 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOU
w=int(input())
x=int(input())
y=int(input())
total_revenue=w*x
total_cost=(w*y)+100
profit=total_revenue-total_cost
print(profit)

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/eid-festival-gift-planner/problem?isFullScreen=true
# Problem     Eid Festival Gift Planner
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:08 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r,g,p=map(int,input().split())
total= g+r
print(f"Total gifts: {total}")
cost=total*p
print(f"Total cost: ${cost}")

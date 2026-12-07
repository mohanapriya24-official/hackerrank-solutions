# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/eid-festival-gift-planner/problem?isFullScreen=true
# Problem     Eid Festival Gift Planner
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:08 p.m.
# Technique   arithmetic-sum-multiplication
# Time        O(1)
# Space       O(1)
# Insight     The total number of gifts is calculated by summing the number of relatives and extra gifts, while the total cost is derived by multiplying this sum by the unit price.
# Interview   Before: "How would you calculate the total cost given three separate inputs?" After: "The solution performs O(1) arithmetic operations to compute the total gifts and cost, ensuring the output format matches the required string template exactly."
# Pitfalls    (1) Failure to include the dollar sign prefix in the total cost output as required by the sample output format.  (2) Incorrectly assuming the input values are provided on separate lines instead of space-separated on a single line.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r,g,p=map(int,input().split())
total= g+r
print(f"Total gifts: {total}")
cost=total*p
print(f"Total cost: ${cost}")

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/manufacturing-cost-calculation/problem?isFullScreen=true
# Problem     Manufacturing Cost Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 10:10 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n,raw_cost,labour_cost,pack_cost=map(int,input().split())
total=0
cost_per_product=raw_cost+labour_cost+pack_cost
total+=n*cost_per_product
print(f"Cost Per Product: {cost_per_product}")
print(f"Total Manufacturing Cost: {total}")

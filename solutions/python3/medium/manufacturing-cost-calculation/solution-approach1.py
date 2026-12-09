# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/manufacturing-cost-calculation/problem?isFullScreen=true
# Problem     Manufacturing Cost Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 10:10 p.m.
# Technique   arithmetic-sum-and-product
# Time        O(1)
# Space       O(1)
# Insight     The program calculates the unit cost by summing three components and derives the total batch cost by multiplying this unit cost by the quantity.
# Interview   Before: "How would you calculate the total cost for a batch of products?" After: "I sum the individual material, labor, and packaging costs, then multiply by the quantity. This approach runs in O(1) time and space, assuming constant-time arithmetic operations."
# Pitfalls    (1) The input format requires reading four values from a single line, but the code uses split() on a single input call, which may fail if inputs are provided on separate lines.  (2) The code assumes all four inputs are provided on one line, contradicting the problem statement which specifies four separate lines of input.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n,raw_cost,labour_cost,pack_cost=map(int,input().split())
total=0
cost_per_product=raw_cost+labour_cost+pack_cost
total+=n*cost_per_product
print(f"Cost Per Product: {cost_per_product}")
print(f"Total Manufacturing Cost: {total}")

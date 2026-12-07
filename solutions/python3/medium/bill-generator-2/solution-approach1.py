# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/bill-generator-2/problem?isFullScreen=true
# Problem     Bill Generator 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:04 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
pizza=int(input())
puffs=int(input())
cool=int(input())
print("Bill Details")
print(f"No of pizzas:{pizza}")
print(f"No of puffs:{puffs}")
print(f"No of cooldrinks:{cool}")
total=pizza*100+puffs*20+cool*10
print(f"Total price={total}")
print("ENJOY THE SHOW!!!")

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/bill-generator-2/problem?isFullScreen=true
# Problem     Bill Generator 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:04 p.m.
# Technique   linear-arithmetic-calculation
# Time        O(1)
# Space       O(1)
# Insight     The program calculates the total bill by applying fixed unit prices to the quantities provided via standard input.
# Interview   Before: "How would you calculate the total cost for multiple items?" After: "I would multiply each quantity by its respective unit price and sum them, resulting in O(1) time and space complexity, ensuring the output matches the required format exactly."
# Pitfalls    (1) Failing to include the mandatory 'ENJOY THE SHOW!!!' string in the final output.  (2) Incorrectly calculating the total price by using wrong unit prices for pizzas, puffs, or cool drinks.  (3) Misformatting the output strings by omitting the required labels or colons.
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

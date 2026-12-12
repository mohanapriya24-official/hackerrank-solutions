# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/best-time-to-buy-and-sell-2/problem?isFullScreen=true
# Problem     Best Time To Buy And Sell 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:33 a.m.
# Technique   single-pass-min-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm maintains the minimum price encountered so far and calculates the potential profit at each step, updating the maximum profit if the current price difference exceeds the previous maximum.
# Interview   Before: "I could use nested loops to check every possible buy-sell pair." After: "By tracking the minimum price in a single O(n) pass, we efficiently find the maximum profit, handling the case where no profit is possible by initializing max_profit to 0."
# Pitfalls    (1) Initializing min_price to 0 instead of the first element causes incorrect profit calculations when all prices are positive.  (2) Failing to handle the empty array case if n is 0, as accessing arr[0] will raise an IndexError.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
arr = list(map(int, input().split()))
min_price = arr[0]
max_profit = 0
for i in range(n):
    if arr[i] < min_price:
        min_price = arr[i]
    elif arr[i] - min_price > max_profit:
        max_profit = arr[i] - min_price
print(max_profit)

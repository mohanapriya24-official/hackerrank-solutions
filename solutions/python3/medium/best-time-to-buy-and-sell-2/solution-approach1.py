# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/best-time-to-buy-and-sell-2/problem?isFullScreen=true
# Problem     Best Time To Buy And Sell 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:33 a.m.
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

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/stock-span-12/problem?isFullScreen=true
# Problem     Stock span 12
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:40 p.m.
# Technique   nested-loop-linear-scan
# Time        O(n^2)
# Space       O(n)
# Insight     The algorithm calculates the span for each day by iterating backwards from the current index until it encounters a price strictly greater than the current day's price.
# Interview   Before: "I would use a nested loop to check every previous day for each price." After: "While the O(n^2) approach is intuitive for small inputs, the stock span problem can be optimized to O(n) time using a monotonic stack to track indices of previous greater elements."
# Pitfalls    (1) The O(n^2) time complexity will exceed time limits for large values of n.  (2) The nested loop structure incorrectly assumes that checking every previous element is necessary when a monotonic stack provides a more efficient alternative.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]

for i in range(n):
    l.append(int(input()))
for i in range(n):
    consec=0
    for j in range(i,-1,-1):
        if l[i]>=l[j]:
            consec+=1
        else:
            break
    print(consec)

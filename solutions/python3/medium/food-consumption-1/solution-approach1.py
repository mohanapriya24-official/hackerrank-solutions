# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/food-consumption-1/problem?isFullScreen=true
# Problem     Food Consumption 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 04:34 p.m.
# Technique   linear-scan-accumulation
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the array, accumulating food values until the sum meets or exceeds the required threshold, at which point it returns the current house index.
# Interview   Before: "I would use a prefix sum array to query ranges." After: "Since we only need the first index where the sum is sufficient, a linear scan with O(n) time and O(n) space is optimal, while correctly handling the -1 null array case and 0 insufficient food case."
# Pitfalls    (1) Failing to return -1 when the input array is empty as specified in the problem requirements.  (2) Returning the index instead of the count (i+1) when the food threshold is met.  (3) Printing the wrong output format when the total food is insufficient for the rats.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
unit=int(input())
n=int(input())
arr=list(map(int,input().split()))
food=r*unit
total=0
count=0
if len(arr)==0:
    print("-1")
else:
    for i in range(n):
        total+=arr[i]
        if total>=food:
            count=i+1
            break
    if count > 0:
        print(f"Amount of food in 1st {count} houses is sufficient for all the rats")
    else:
        print("0")

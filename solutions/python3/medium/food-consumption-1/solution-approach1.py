# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/food-consumption-1/problem?isFullScreen=true
# Problem     Food Consumption 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 04:34 p.m.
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

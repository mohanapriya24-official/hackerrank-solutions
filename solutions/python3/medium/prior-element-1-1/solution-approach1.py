# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/prior-element-1-1/problem?isFullScreen=true
# Problem     Prior Element 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 01:43 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
max1=0
c=0
for i in range(n):
    if arr[i]>max1:
        max1=arr[i]
        c+=1
if c>0:
    print(c)
else:
    print("Invalid")

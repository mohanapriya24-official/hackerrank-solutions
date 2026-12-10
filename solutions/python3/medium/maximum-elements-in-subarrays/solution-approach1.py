# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/maximum-elements-in-subarrays/problem?isFullScreen=true
# Problem     Maximum elements in Subarrays
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:47 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
k=int(input())
for i in range(n-k+1):
    max1=0
    for j in range(i,i+k):
        if arr[j]>max1:
            max1=arr[j]
    print(max1,end=' ')
    

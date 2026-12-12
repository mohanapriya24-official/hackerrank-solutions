# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-16/problem?isFullScreen=true
# Problem     Subarray 16
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 10:42 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
arr=list(map(int,input().split()))
k=int(input())
n=len(arr)
for i in range(n-k+1):
    max1=arr[i]
    for j in range(i,i+k):
        if arr[j]>max1:
            max1=arr[j]
    print(max1,end=' ')

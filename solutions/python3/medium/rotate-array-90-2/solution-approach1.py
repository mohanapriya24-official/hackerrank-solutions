# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-array-90-2/problem?isFullScreen=true
# Problem     Rotate Array 90
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:25 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
k=int(input())
for i in range(k):
    temp=arr[n-1]
    for j in range(n-1,0,-1):
        arr[j]=arr[j-1]
    arr[0]=temp
print(*arr)

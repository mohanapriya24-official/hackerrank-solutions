# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/next-smallest/problem?isFullScreen=true
# Problem     Next Smallest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:04 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
for i in range(n):
    found=False
    for j in range(i+1,n):
        if arr[j]<arr[i]:
            print(arr[j],end=' ')
            found=True
            break
    if not found:
        print("-1",end=' ')

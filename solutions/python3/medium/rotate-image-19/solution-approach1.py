# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-image-19/problem?isFullScreen=true
# Problem     Rotate Image 19
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:43 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    row=list(map(int,input().split()))
    arr.append(row)
print("After Rotation")
for j in range(n):
    for i in range(n-1,-1,-1):
        print(arr[i][j],end=' ')
    print(' ')

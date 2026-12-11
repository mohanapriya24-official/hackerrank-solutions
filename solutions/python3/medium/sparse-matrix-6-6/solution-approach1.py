# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sparse-matrix-6-6/problem?isFullScreen=true
# Problem     Sparse Matrix 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:34 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    row=list(map(int,input().split()))
    arr.append(row)
for i in range(n):
    c=0
    for j in range(n):
        if arr[i][j]==0:
            c+=1
if c>1:
    print("Matrix is a Sparse Matrix")
else:
    print("Matrix is not a Sparse Matrix")

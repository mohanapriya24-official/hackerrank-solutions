# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sum-of-boundaries-1/problem?isFullScreen=true
# Problem     Sum of Boundaries 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:02 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
m=int(input())
arr=[]
sum1=0
for i in range(n):
    num=list(map(int,input().split()))
    arr.append(num)
    sum1=0

for i in range(n):
    for j in range(m):
        if i==0 or i==n-1 or j==0 or j==m-1:
            sum1=sum1+arr[i][j]
print(f"Sum of boundary is {sum1}")

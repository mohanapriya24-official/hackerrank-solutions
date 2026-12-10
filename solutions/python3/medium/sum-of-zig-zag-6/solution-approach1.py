# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sum-of-zig-zag-6/problem?isFullScreen=true
# Problem     Sum of Zig-Zag 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 04:47 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
arr=[]
if r!=c:
    print("Invalid Input")
else:
    for i in range(r):
        row=list(map(int,input().split()))
        arr.append(row)
    sum1=0
    for i in range(r):
        for j in range(c):
            if i==0 or i==r-1 or j==r-i-1:
                sum1+=arr[i][j]
    print(f"Sum of Zig-Zag pattern is {sum1}")
            

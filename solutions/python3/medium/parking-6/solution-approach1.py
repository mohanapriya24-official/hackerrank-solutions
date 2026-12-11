# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/parking-6/problem?isFullScreen=true
# Problem     Parking 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 04:06 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
arr=[]
d=[]
for i in range(r):
    row=list(map(int,input().split()))
    arr.append(row)
for i in range(r):
    count=0
    for j in range(c):
        if arr[i][j]==1:
            count+=1
    d.append(count)
max=-1
row=0
for i in range(len(d)):
    if d[i]>max:
        max=d[i]
        row=i
print(f"Row {row+1} has maximum number of 1's")

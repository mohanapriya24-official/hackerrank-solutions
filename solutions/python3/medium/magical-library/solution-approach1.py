# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/magical-library/problem?isFullScreen=true
# Problem     Magical Library
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:16 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
arr=[]
magic=[]
for i in range(r):
    row=list(map(int,input().split()))
    arr.append(row)
for i in range(r):
    sum1=0
    for j in range(c):
        if arr[i][j]%2!=0:
            sum1+=arr[i][j]
    if sum1>0 and sum1%2==0:
        magic.append(sum1)
print(len(magic))

    
               
        

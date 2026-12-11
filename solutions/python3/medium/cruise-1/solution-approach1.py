# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/cruise-1/problem?isFullScreen=true
# Problem     Cruise 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 04:25 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
entry=list(map(int,input().split()))
exit=list(map(int,input().split()))
val=[]
sum1=0
for i in range(n):
    sum1=sum1+entry[i]-exit[i]
    val.append(sum1)
max1=0
for i in range(len(val)):
    if val[i]>max1:
        max1=val[i]
print(f"Maximum number of guests within {n} hours is {max1}")

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/stock-span-12/problem?isFullScreen=true
# Problem     Stock span 12
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:40 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]

for i in range(n):
    l.append(int(input()))
for i in range(n):
    consec=0
    for j in range(i,-1,-1):
        if l[i]>=l[j]:
            consec+=1
        else:
            break
    print(consec)

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/find-factor-2/problem?isFullScreen=true
# Problem     Find Factor 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:13 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
if n==0:
    print("No Factors")
elif n<0 or n>0:
    n=abs(n)
    for i in range(1,n+1):
        if n%i==0:
            print(i,end=' ')
        

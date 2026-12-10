# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/airport-security-2/problem?isFullScreen=true
# Problem     Airport Security 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 01:50 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
s=list(map(int,input().split()))
for i in range(n):
    for j in range(i+1,n):
        if s[i]>s[j]:
            temp=s[i]
            s[i]=s[j]
            s[j]=temp
print(*s)
        

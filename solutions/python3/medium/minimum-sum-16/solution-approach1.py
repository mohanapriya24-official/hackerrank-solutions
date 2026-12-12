# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/minimum-sum-16/problem?isFullScreen=true
# Problem      Minimum Sum
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:53 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
a=sorted(list(map(int,input().split())))
b=sorted(list(map(int,input().split())),reverse=True)
s=0
for i in range(n):
    s+=a[i]*b[i]
print(s)

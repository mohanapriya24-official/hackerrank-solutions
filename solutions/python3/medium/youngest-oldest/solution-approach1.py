# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/youngest-oldest/problem?isFullScreen=true
# Problem     Youngest-oldest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:58 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
age=list(map(int,input().split()))
for i in range(n):
    for j in range(i+1,n):
        if age[i]>age[j]:
            temp=age[i]
            age[i]=age[j]
            age[j]=temp
print(f"Youngest={age[0]}")
print(f"Oldest={age[-1]}")

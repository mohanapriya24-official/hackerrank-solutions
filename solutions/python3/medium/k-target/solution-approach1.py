# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/k-target/problem?isFullScreen=true
# Problem     K Target
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:11 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n,m=map(int,input().split())
arr=list(map(int,input().split()))
count=0
for i in range(n):
    if arr[i]==m:
        count+=1
if count==0:
    print("-1")
else:
    print(count-1)

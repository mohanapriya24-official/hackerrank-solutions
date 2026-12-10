# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-sum-equals-k-7-1/problem?isFullScreen=true
# Problem     SUBARRAY SUM EQUALS K 7
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 03:50 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
k=int(input())
count=0
for i in range(n):
    s=l[i]
    for j in range(i+1,n):
        if s<k:
            s+=l[j]
    if s==k:
        count+=1
print(f"The count of the subarray whereas equals to the target is : {count}")

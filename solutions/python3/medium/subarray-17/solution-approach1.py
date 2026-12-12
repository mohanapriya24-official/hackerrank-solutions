# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-17/problem?isFullScreen=true
# Problem     Subarray 17
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:09 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
nums=list(map(int,input().split()))
target=int(input())
c=0
for i in range(n):
    sum1=0
    for j in range(i,n):
        sum1+=nums[j]
        if sum1==target:
            c+=1
print(c)

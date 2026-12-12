# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/reorder-list-7-1/problem?isFullScreen=true
# Problem     Reorder List 7
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:47 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int, input().split()))
res=[]
left=0
right=n - 1
while left <= right:
    res.append(arr[left])
    if left != right:
        res.append(arr[right])
    left += 1
    right -= 1
print("Reorder List is:")
print(res)

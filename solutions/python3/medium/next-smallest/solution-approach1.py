# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/next-smallest/problem?isFullScreen=true
# Problem     Next Smallest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:04 p.m.
# Technique   nested-loop-linear-scan
# Time        O(n^2)
# Space       O(n)
# Insight     The algorithm iterates through each element and performs a linear scan of the remaining suffix to identify the first value strictly smaller than the current element.
# Interview   Before: "I would use a nested loop to check every subsequent element for each index." After: "While this O(n^2) approach works for small inputs, a monotonic stack could optimize the search for the next smaller element to O(n) time complexity."
# Pitfalls    (1) The nested loop approach results in O(n^2) time complexity, which may exceed time limits for large input arrays.  (2) Failing to handle the case where no smaller element exists by printing -1 as required by the problem statement.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
for i in range(n):
    found=False
    for j in range(i+1,n):
        if arr[j]<arr[i]:
            print(arr[j],end=' ')
            found=True
            break
    if not found:
        print("-1",end=' ')

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-16/problem?isFullScreen=true
# Problem     Subarray 16
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 10:42 a.m.
# Technique   nested-loop-sliding-window
# Time        O(n*k)
# Space       O(1)
# Insight     The algorithm iterates through every possible contiguous subarray of length k and computes the maximum element by performing a linear scan within each window.
# Interview   Before: "I would use a deque to find the maximum in O(n) time." After: "Given the constraints and simplicity, a nested loop approach with O(n*k) time complexity is sufficient to identify the maximum in each window of size k."
# Pitfalls    (1) The nested loop range(i, i+k) assumes the array length n is at least k, which may cause an index out of bounds error if n < k.  (2) The time complexity O(n*k) may exceed execution limits for large inputs compared to an O(n) monotonic queue approach.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
arr=list(map(int,input().split()))
k=int(input())
n=len(arr)
for i in range(n-k+1):
    max1=arr[i]
    for j in range(i,i+k):
        if arr[j]>max1:
            max1=arr[j]
    print(max1,end=' ')

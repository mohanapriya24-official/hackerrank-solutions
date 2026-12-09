# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:25 p.m.
# Technique   reverse-linear-scan-max-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm identifies leaders by traversing the array in reverse and maintaining a running maximum, where each element greater than the current maximum is recorded as a new leader.
# Interview   Before: "How would you find elements that are greater than all elements to their right?" After: "I would traverse the array from right to left, keeping track of the maximum value seen so far. This O(n) approach ensures we only store elements that exceed the current maximum, effectively identifying all leaders in a single pass."
# Pitfalls    (1) The code assumes the input array is non-empty, which may cause an IndexError if n is 0.  (2) The output format requires a specific prefix string that must match the problem statement exactly.  (3) The logic relies on the last element being the initial maximum, which fails if the input list is empty.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
max=arr[n-1]
res=[max]
for i in range(n-2,-1,-1):
    if arr[i]>max:
        max=arr[i]
        res.append(max)
print("The Best Leaders are",*res)
    

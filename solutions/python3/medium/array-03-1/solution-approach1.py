# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-03-1/problem?isFullScreen=true
# Problem     Array-03
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:41 p.m.
# Technique   linear-scan-max-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm maintains a running maximum by iterating through the array once, updating the current maximum whenever a larger element is encountered.
# Interview   Before: "I would sort the array and pick the last element." After: "Sorting takes O(n log n), but a linear scan is O(n) and handles the input size efficiently by tracking the maximum in a single pass."
# Pitfalls    (1) The code assumes the input array contains at least one element, which may cause an IndexError if n is zero.  (2) The input reading logic expects each array element on a new line, which may fail if the input format provides elements on a single line.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
max=arr[0]
for i in range(1,n):
    if arr[i]>max:
        max=arr[i]
print(f"Max={max}")

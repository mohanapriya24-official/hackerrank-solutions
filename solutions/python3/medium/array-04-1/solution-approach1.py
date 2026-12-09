# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04-1/problem?isFullScreen=true
# Problem     Array-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:06 p.m.
# Technique   two-pass-max-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm identifies the largest element in a first pass and then finds the largest element strictly less than the first maximum in a second pass.
# Interview   Before: "I would sort the array and pick the second to last element." After: "Sorting takes O(n log n), but we can achieve O(n) by tracking the first and second maximums in two linear passes, ensuring we handle the constraint of finding the second-largest value correctly."
# Pitfalls    (1) The code assumes all input integers are positive, which fails if the array contains negative numbers.  (2) The logic fails if the array contains fewer than two distinct elements, as second_max will remain zero.  (3) The implementation uses O(n) space to store the input array instead of processing elements in a single stream.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
first_max=0
second_max=0
for i in range(n):
    if arr[i]>first_max:
        first_max=arr[i]
for i in range(n):
    if arr[i]>=second_max and arr[i]!=first_max:
        second_max=arr[i]
print(f"The Second Largest Number is {second_max}")

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/second-largest-element-80/problem?isFullScreen=true
# Problem     Second Largest Element 80
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:34 p.m.
# Technique   single-pass-tracking-two-maxima
# Time        O(N)
# Space       O(1)
# Insight     The algorithm maintains two variables to track the largest and second-largest distinct values encountered during a single linear scan of the input array.
# Interview   Before: "I would sort the array and pick the second to last element." After: "Sorting takes O(N log N), but we can achieve O(N) time and O(1) space by tracking the two largest distinct values in one pass, handling the case where fewer than two distinct elements exist by returning -1."
# Pitfalls    (1) Failing to handle the case where all elements are identical, which results in sec_max remaining None.  (2) Incorrectly updating sec_max when a new value is smaller than the current first_max but larger than the current sec_max.  (3) Neglecting to skip duplicate values using the equality check, which would incorrectly treat the same value as both first and second largest.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
arr = list(map(int, input().split()))
first_max = None
sec_max = None
for x in arr:
    if x == first_max or x == sec_max:
        continue
    if first_max is None or x > first_max:
        sec_max=first_max
        first_max=x
    elif sec_max is None or x > sec_max:
        sec_max = x
if sec_max is None:
    print("-1")
else:
    print(sec_max)

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/third-largest-element-4-3/problem?isFullScreen=true
# Problem     Third Largest Element 4
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:29 p.m.
# Technique   single-pass-three-variable-tracking
# Time        O(N)
# Space       O(1)
# Insight     The algorithm maintains three distinct variables to track the top three unique values encountered during a single linear scan of the input array.
# Interview   Before: "I could sort the array and pick the third element." After: "Sorting takes O(N log N), but a single-pass approach using three variables achieves O(N) time and O(1) space, correctly handling duplicates by skipping them and returning -1 if fewer than three distinct scores exist."
# Pitfalls    (1) Failing to handle the case where fewer than three distinct elements exist, which requires returning -1 as specified.  (2) Incorrectly updating the three variables when a new value is larger than the current first, second, or third maximums.  (3) Including duplicate values in the ranking, which violates the requirement to identify only the third-highest distinct scorer.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
arr = list(map(int, input().split()))
first_max = None
sec_max = None
thrd_max = None
for x in arr:
    if x == first_max or x == sec_max or x == thrd_max:
        continue
    if first_max is None or x > first_max:
        thrd_max = sec_max
        sec_max = first_max
        first_max = x
    elif sec_max is None or x > sec_max:
        thrd_max = sec_max
        sec_max = x
    elif thrd_max is None or x > thrd_max:
        thrd_max = x

if thrd_max is None:
    print("-1")
else:
    print(thrd_max)

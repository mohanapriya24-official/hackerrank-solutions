# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/second-largest-element-80/problem?isFullScreen=true
# Problem     Second Largest Element 80
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:34 p.m.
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

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-06/problem?isFullScreen=true
# Problem     Array-05
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:20 p.m.
# Technique   linear-scan-index-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm performs a linear scan to identify the index of the first occurrence of the target address, updating the index variable whenever a match is found.
# Interview   Before: "How would you locate the index of a target value in an unsorted list?" After: "I would iterate through the list once, tracking the index of the target. This O(n) approach ensures we find the last occurrence in this specific implementation, returning -1 if the target is absent."
# Pitfalls    (1) The code returns the index of the last occurrence of the target address rather than the first, which may conflict with standard search expectations.  (2) The output format requires a specific string template with zero-padding, which is easily missed if using standard print statements.  (3) The logic assumes the input list size matches the provided integer n, which could cause an index error if the input stream is malformed.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
door=list(map(int,input().split()))
add=int(input())
found=0
for i in range(n):
    if add==door[i]:
        door_no=i
        found+=1
if found>0:
    print(f"Door Number is {door_no:03d}-DN")
else:
    print("-1")

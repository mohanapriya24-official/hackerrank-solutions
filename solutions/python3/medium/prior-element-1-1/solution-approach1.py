# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/prior-element-1-1/problem?isFullScreen=true
# Problem     Prior Element 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 01:43 p.m.
# Technique   running-maximum-counter
# Time        O(N)
# Space       O(N)
# Insight     The algorithm maintains a running maximum and increments the counter whenever the current element strictly exceeds the previous maximum encountered.
# Interview   Before: "How do you count elements greater than all predecessors?" After: "I track the running maximum in O(N) time and O(N) space. Since the first element is always greater than the initial zero, it is correctly included in the count."
# Pitfalls    (1) The code initializes max1 to 0, which fails if all array elements are negative.  (2) The problem statement does not define an Invalid output, but the code prints it if the count remains zero.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
max1=0
c=0
for i in range(n):
    if arr[i]>max1:
        max1=arr[i]
        c+=1
if c>0:
    print(c)
else:
    print("Invalid")

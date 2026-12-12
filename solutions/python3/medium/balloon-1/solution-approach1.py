# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/balloon-1/problem?isFullScreen=true
# Problem     Balloon 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:40 p.m.
# Technique   nested-loop-frequency-counting
# Time        O(N^2)
# Space       O(N)
# Insight     The algorithm iterates through the input list and counts occurrences of each element using a nested loop, returning the first element encountered that has an odd frequency.
# Interview   Before: "How would you find the first element with an odd frequency?" After: "I used a nested loop to count occurrences for each element in O(N^2) time, ensuring we return the first one that satisfies the odd-count condition as required by the problem constraints."
# Pitfalls    (1) Failing to handle the case where all elements have even frequencies by omitting the for-else construct.  (2) Incorrectly assuming the input list is sorted or unique, which would invalidate the O(N^2) frequency check.  (3) Misinterpreting the requirement to return the first element in the array order rather than the first element found in the frequency map.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=input().split()
for i in range(n):
    c=0
    for j in range(n):
        if l[i]==l[j]:
            c+=1
    if c%2==1:
        print(l[i])
        break
else:
    print('All are even')

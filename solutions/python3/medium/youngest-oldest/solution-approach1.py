# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/youngest-oldest/problem?isFullScreen=true
# Problem     Youngest-oldest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:58 p.m.
# Technique   bubble-sort-pass
# Time        O(n^2)
# Space       O(n)
# Insight     The implementation sorts the entire list of passenger ages in ascending order using a nested loop structure, allowing the youngest and oldest to be identified at the first and last indices respectively.
# Interview   Before: "I could use a linear scan to find the min and max in O(n)." After: "The current O(n^2) bubble sort approach is inefficient for large inputs, though it correctly identifies the youngest and oldest passengers after sorting the array."
# Pitfalls    (1) The code fails to handle the requirement to print 'Invalid Input' when n or any age is negative.  (2) The O(n^2) time complexity will cause a timeout on large datasets compared to an O(n) linear scan.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
age=list(map(int,input().split()))
for i in range(n):
    for j in range(i+1,n):
        if age[i]>age[j]:
            temp=age[i]
            age[i]=age[j]
            age[j]=temp
print(f"Youngest={age[0]}")
print(f"Oldest={age[-1]}")

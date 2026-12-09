# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-05/problem?isFullScreen=true
# Problem     Array-05
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:09 p.m.
# Technique   sum-and-division
# Time        O(N)
# Space       O(N)
# Insight     The program calculates the arithmetic mean by accumulating the sum of all N elements in the array and dividing by the count.
# Interview   Before: "How would you calculate the average of an array?" After: "I would sum the elements and divide by the count, resulting in O(N) time complexity. I must ensure the output is formatted to two decimal places as required by the problem statement."
# Pitfalls    (1) Failure to format the output to exactly two decimal places using the f-string specifier :.2f.  (2) Potential division by zero error if the input size N is zero, though not explicitly constrained.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
total=0
for i in range(n):
    total+=arr[i]
mean=total/n
print(f"Mean:{mean:.2f}")

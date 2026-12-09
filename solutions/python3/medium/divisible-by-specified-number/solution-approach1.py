# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/divisible-by-specified-number/problem?isFullScreen=true
# Problem     Divisible-by-specified-number
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:29 p.m.
# Technique   linear-scan-filter-aggregation
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the input array once, identifying elements divisible by the divisor to compute the filtered list, count, and sum simultaneously.
# Interview   Before: "How would you extract, count, and sum elements divisible by k in one pass?" After: "I iterate through the array once, maintaining a running sum and count while appending matches to a new list, achieving O(n) time and O(n) space complexity."
# Pitfalls    (1) The code assumes the divisor is non-zero, as division by zero will raise a ZeroDivisionError.  (2) The output format requires specific string literals that must match the problem statement exactly to pass automated tests.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr1=list(map(int,input().split()))
num=int(input())
arr2=[]
count=0
total=0
for i in range(n):
    if arr1[i]%num==0:
        arr2.append(arr1[i])
        count+=1
        total+=arr1[i]
print("The elements that are divisible by",num,"is",*arr2)
print(f"The Count of the value that is divisible by {num} is {count}")
print(f"The Sum of value that is divisible by {num} is {total}")

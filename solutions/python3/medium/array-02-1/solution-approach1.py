# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:45 p.m.
# Technique   perfect-square-check-iteration
# Time        O(n)
# Space       O(n)
# Insight     The algorithm identifies perfect squares by verifying if the square of the integer part of the square root of each element equals the original element.
# Interview   Before: "How do you identify perfect squares in an array?" After: "I iterate through the array and check if the square of the integer square root matches the original value, resulting in O(n) time complexity and O(n) space complexity to store the results."
# Pitfalls    (1) The code assumes all input elements are non-negative, as the square root of a negative number is undefined in real number arithmetic.  (2) The implementation does not handle potential floating-point precision issues for extremely large integers when using the exponentiation operator.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
count=0
total=0
p=[]
for i in range(n):
    num=l[i]
    if int(num**0.5)**2==num:
        p.append(num)
        count+=1
        total+=num
print("The Perfect Square Values are",*p)
print(f"The Number of Perfect Squares are {count}")
print(f"The Sum of Perfect Square is {total}")

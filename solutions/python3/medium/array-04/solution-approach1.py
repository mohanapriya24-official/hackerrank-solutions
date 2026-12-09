# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04/problem?isFullScreen=true
# Problem     Array-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:59 p.m.
# Technique   linear-scan-max-filter
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the input array once, tracking the maximum value among elements that satisfy the double-digit constraint.
# Interview   Before: "How would you find the largest two-digit number in an array?" After: "I iterate through the array in O(n) time, checking if each element is between 10 and 99 inclusive, and update the maximum if a larger valid number is found."
# Pitfalls    (1) Failing to handle the case where no double-digit integers exist, which requires printing the specific string Roses are not Found.  (2) Incorrectly identifying double-digit integers by using an improper range, such as excluding 10 or 99.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
sec=list(map(int,input().split()))
double_digit=[]
max=0
count=0
for i in range(n):
    if sec[i]>=10 and sec[i]<=99:
        if sec[i]>max:
            max=sec[i]
            count+=1
if count>=1:
    print(f"The rose he chose from the box is {max}")
else:
    print("Roses are not Found")

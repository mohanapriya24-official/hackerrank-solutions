# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/find-factor-2/problem?isFullScreen=true
# Problem     Find Factor 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:13 p.m.
# Technique   linear-scan-factorization
# Time        O(n)
# Space       O(1)
# Insight     The algorithm iterates through all integers from one to the absolute value of the input, printing each integer that divides the input without a remainder.
# Interview   Before: "How would you find all factors of an integer?" After: "I iterate from 1 to n, checking divisibility with the modulo operator. This runs in O(n) time, handling negative inputs by taking their absolute value and returning 'No Factors' for zero as required."
# Pitfalls    (1) Failing to handle the zero case explicitly, which results in an empty output instead of the required 'No Factors' string.  (2) Neglecting to use the absolute value of the input, which causes the loop range to be invalid for negative integers.  (3) Printing factors with trailing spaces or incorrect formatting, as the problem requires a single line output.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
if n==0:
    print("No Factors")
elif n<0 or n>0:
    n=abs(n)
    for i in range(1,n+1):
        if n%i==0:
            print(i,end=' ')
        

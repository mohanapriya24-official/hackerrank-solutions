# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/perfect-square-palindrome-1/problem?isFullScreen=true
# Problem     Perfect Square Palindrome 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 10:28 p.m.
# Technique   linear-search-square-palindrome-check
# Time        O(M * sqrt(M))
# Space       O(log M)
# Insight     The algorithm iterates through integers starting from N+1, verifying if each number is a perfect square and a palindrome until the first match is found.
# Interview   Before: "I would use a mathematical approach to generate palindromes and check for squares." After: "Given the constraints, a linear search up to 10,000 is efficient, running in O(M * sqrt(M)) time where M is the upper bound, ensuring we find the smallest perfect square palindrome greater than N."
# Pitfalls    (1) The search range is hardcoded to 10,000, which may fail if the smallest perfect square palindrome exceeds this limit.  (2) The code assumes the input N is small enough that the result is within the 10,000 range.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
for i in range(n + 1, 10000):
    s = str(i)
    r = int(i ** 0.5)
    if s == s[::-1] and r * r == i:
        print(i)
        break

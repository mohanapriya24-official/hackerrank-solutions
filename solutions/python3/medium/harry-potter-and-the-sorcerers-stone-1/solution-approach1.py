# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/harry-potter-and-the-sorcerers-stone-1/problem?isFullScreen=true
# Problem     Harry potter and the sorcerer's stone
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:05 p.m.
# Technique   string-indexing-summation
# Time        O(1)
# Space       O(1)
# Insight     The solution extracts the first and last characters of the input string, converts them to integers, and computes their sum.
# Interview   Before: "How would you extract the first and last digits of a four-digit number?" After: "I convert the input to a string and access indices 0 and -1, resulting in O(1) time and space complexity, which is optimal for this fixed-length input."
# Pitfalls    (1) Failing to handle non-numeric input if the input format deviates from the four-digit constraint.  (2) Assuming the input is always a four-digit integer without verifying the string length.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = input().strip()
total = int(n[0]) + int(n[-1])
print(total)

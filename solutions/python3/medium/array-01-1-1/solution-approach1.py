# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 11:52 a.m.
# Technique   single-pass-parity-counting
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the input stream once, maintaining running counters for even and odd integers while storing elements in a list.
# Interview   Before: "How would you count parity in a stream?" After: "I would use a single-pass approach with O(n) time and O(n) space to track counts, ensuring the logic handles the input size n correctly as specified in the problem constraints."
# Pitfalls    (1) The code assumes each element is provided on a new line, which may fail if the input format provides the array elements on a single line.  (2) The memory usage is O(n) due to list storage, which could be optimized to O(1) since the list is not required for the final output.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
even=0
odd=0
for i in range(n):
    num=int(input())
    l.append(num)
    if num%2==0:
        even+=1
    else:
        odd+=1
print(f"Odd: {odd}")
print(f"Even: {even}")

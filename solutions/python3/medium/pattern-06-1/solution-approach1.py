# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-06-1/problem?isFullScreen=true
# Problem     Pattern-06
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:28 p.m.
# Technique   iterative-pattern-generation
# Time        O(n^2)
# Space       O(n)
# Insight     The pattern prints a top row of stars followed by rows containing decreasing counts of characters flanked by stars, with leading spaces increasing by one per iteration.
# Interview   Before: "How would you print this inverted triangle pattern?" After: "I used a loop to decrement the character count by two and increment the leading spaces by one each iteration, resulting in O(n^2) time complexity to print the n-dependent structure."
# Pitfalls    (1) The character count logic count = 2 * n - 5 assumes n is large enough to produce the pattern correctly.  (2) The loop condition count >= 1 fails to account for potential negative inputs if n is small.  (3) The character increment logic chr(ch) assumes the pattern depth does not exceed the alphabet size.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
print("*" * (2 * n - 1))
ch = 65
count = 2 * n - 5
spaces = 1
while count >= 1:
    print(" " * spaces + "*" + chr(ch) * count + "*")
    ch += 1
    count -= 2
    spaces += 1
print(" " * spaces + "*")

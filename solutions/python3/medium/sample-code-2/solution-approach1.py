# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/sample-code-2/problem?isFullScreen=true
# Problem     Execute the statement
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:00 p.m.
# Technique   standard-input-output
# Time        O(N)
# Space       O(N)
# Insight     The program reads a single line of input from standard input and prints the exact same string to standard output.
# Interview   Before: "How would you echo a string provided by the user?" After: "I would use the input() function to capture the string and print() to display it, resulting in O(N) time and space complexity where N is the length of the input string."
# Pitfalls    (1) Using input() in Python 3 reads the entire line, which may include trailing whitespace that could cause issues if exact matching is required.  (2) The program assumes the input is a single line; it will fail to process multi-line inputs if the problem constraints were to change.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
str = input()
print(str)

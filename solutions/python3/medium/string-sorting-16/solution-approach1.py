# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/string-sorting-16/problem?isFullScreen=true
# Problem     String-sorting
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 10:40 p.m.
# Technique   bubble-sort
# Time        O(n^2)
# Space       O(n)
# Insight     The implementation uses a nested loop structure to perform a bubble sort, repeatedly swapping adjacent characters if they are in the wrong order until the entire string is sorted.
# Interview   Before: "I would use a built-in sort function for efficiency." After: "I implemented a bubble sort with O(n^2) time complexity to sort the string characters in place, ensuring the output matches the required format exactly."
# Pitfalls    (1) The bubble sort algorithm has an O(n^2) time complexity, which may be inefficient for very long input strings.  (2) The implementation relies on the ord() function to compare characters, which correctly handles standard ASCII sorting but may behave differently with non-standard Unicode characters.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s = input().strip()
chars = list(s)
n = len(chars)

for i in range(n):
    for j in range(0, n - i - 1):
        if ord(chars[j]) > ord(chars[j + 1]):
            chars[j], chars[j + 1] = chars[j + 1], chars[j]

result = ""
for c in chars:
    result += c

print(f"The sorted string is {result}")

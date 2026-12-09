# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/string-sorting-16/problem?isFullScreen=true
# Problem     String-sorting
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 10:40 p.m.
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

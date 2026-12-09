# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/perfect-square-palindrome-1/problem?isFullScreen=true
# Problem     Perfect Square Palindrome 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 10:28 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
for i in range(n + 1, 10000):
    s = str(i)
    r = int(i ** 0.5)
    if s == s[::-1] and r * r == i:
        print(i)
        break

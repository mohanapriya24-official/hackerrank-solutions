# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-06-1/problem?isFullScreen=true
# Problem     Pattern-06
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:28 p.m.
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

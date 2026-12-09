# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-string-9/problem?isFullScreen=true
# Problem     Rotate String 9
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 03:25 p.m.
# Technique   string-concatenation-check
# Time        O(N)
# Space       O(N)
# Insight     The algorithm determines if a string is a rotation of another by checking if the target string exists as a substring within the concatenation of the original string with itself.
# Interview   Before: "I would simulate every possible shift by slicing and comparing strings." After: "I can optimize this to O(N) time and space by checking if the goal is a substring of s + s, which covers all possible rotations efficiently."
# Pitfalls    (1) Failing to verify that the lengths of s and goal are equal before checking for the substring.  (2) Assuming that the substring check alone is sufficient without validating the length constraint, which could lead to false positives.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input().strip()
goal =input().strip()
new =s+s
if len(s) != len(goal):
    print("false")
elif goal in new:
    print("true")
else:
    print("false")

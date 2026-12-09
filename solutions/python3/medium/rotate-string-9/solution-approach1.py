# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-string-9/problem?isFullScreen=true
# Problem     Rotate String 9
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 03:25 p.m.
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

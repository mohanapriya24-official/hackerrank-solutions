# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/seasons-1-1/problem?isFullScreen=true
# Problem     Seasons 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:37 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT   
m = int(input().split(":")[-1])
if m >= 3 and m <= 5:
    print("Season:Spring")
elif m >= 6 and m <= 8:
    print("Season:Summer")
elif m >= 9 and m <= 11:
    print("Season:Autumn")
elif m == 12 or m == 1 or m == 2:
    print("Season:Winter")
else:
    print("Invalid month")

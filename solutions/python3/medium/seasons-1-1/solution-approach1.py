# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/seasons-1-1/problem?isFullScreen=true
# Problem     Seasons 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:37 p.m.
# Technique   conditional-range-mapping
# Time        O(1)
# Space       O(1)
# Insight     The program maps integer month inputs to seasonal strings using inclusive range checks and explicit logical disjunctions for the winter wrap-around case.
# Interview   Before: "I should use a dictionary to map every month to a season." After: "A simple conditional structure is more efficient here, achieving O(1) time and space complexity while correctly handling the invalid month range outside 1-12."
# Pitfalls    (1) Failing to handle the winter season correctly by missing the wrap-around logic for months 12, 1, and 2.  (2) Incorrectly parsing the input string 'Enter the month:X' by not splitting on the colon delimiter.  (3) Neglecting the 'Invalid month' requirement for inputs outside the 1-12 range.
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

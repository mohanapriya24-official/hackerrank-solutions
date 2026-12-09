# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/atm-cash-distribution/problem?isFullScreen=true
# Problem     ATM Cash Distribution
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 09:58 p.m.
# Technique   greedy-denomination-division
# Time        O(1)
# Space       O(1)
# Insight     The algorithm greedily subtracts the largest possible denomination using integer division and modulo operations to minimize the total count of currency notes.
# Interview   Before: "How would you calculate the minimum number of notes for a given amount?" After: "I use a greedy approach with integer division and modulo to extract counts for each denomination in O(1) time, ensuring the largest notes are prioritized as required by the problem constraints."
# Pitfalls    (1) Failing to handle the remainder correctly when the withdrawal amount is not a multiple of 50.  (2) Incorrectly ordering the denominations, which violates the requirement to use the largest available denomination first.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
amount = int(input().strip())
notes_500=amount // 500
amount %= 500
notes_200 = amount // 200
amount %= 200
notes_50 = amount // 50
print(f"500 Notes: {notes_500}")
print(f"200 Notes: {notes_200}")
print(f"50 Notes: {notes_50}")

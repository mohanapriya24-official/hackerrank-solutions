# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/atm-cash-distribution/problem?isFullScreen=true
# Problem     ATM Cash Distribution
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 09:58 p.m.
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

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/queue-38/problem?isFullScreen=true
# Problem     Queue 38
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 01:37 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
m=int(input())
s = list(map(int, input().split()))
buses = 1
seats_left = m
for group in s:
    remaining = group
    while remaining > 0:
        if seats_left == 0:
            buses += 1
            seats_left = m
        boarded = min(remaining, seats_left)
        remaining -= boarded
        seats_left -= boarded
print(buses)

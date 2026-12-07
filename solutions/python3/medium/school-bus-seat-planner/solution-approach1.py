# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/school-bus-seat-planner/problem?isFullScreen=true
# Problem     School Bus Seat Planner
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:09 p.m.
# ──────────────────────────────────────────────────

import math
people, capacity = map(int, input().split())
buses = math.ceil(people/capacity)
seats_left = (buses*capacity) - people
print(f"Total buses needed: {buses}")
print(f"Seats left in last bus: {seats_left}")

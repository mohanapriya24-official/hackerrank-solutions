# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/school-bus-seat-planner/problem?isFullScreen=true
# Problem     School Bus Seat Planner
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:09 p.m.
# Technique   ceiling-division-arithmetic
# Time        O(1)
# Space       O(1)
# Insight     The total number of buses is calculated using the ceiling of the division of students by capacity, while the remaining seats are derived from the difference between total capacity provided and the student count.
# Interview   Before: "How would you calculate the number of buses and remaining seats?" After: "I use math.ceil for the bus count to ensure all students are covered, then subtract the total students from the total capacity of those buses. This approach runs in O(1) time and space, handling any positive integer input efficiently."
# Pitfalls    (1) Using integer division instead of ceiling division fails to account for the final partially filled bus.  (2) Failing to handle the case where students are perfectly divisible by capacity results in an incorrect calculation of zero seats left.
# ──────────────────────────────────────────────────

import math
people, capacity = map(int, input().split())
buses = math.ceil(people/capacity)
seats_left = (buses*capacity) - people
print(f"Total buses needed: {buses}")
print(f"Seats left in last bus: {seats_left}")

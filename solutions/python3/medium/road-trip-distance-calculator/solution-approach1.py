# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/road-trip-distance-calculator/problem?isFullScreen=true
# Problem     Road Trip Distance Calculator
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:09 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
time,stop_time=map(float,input().split())
distance=60*(time-stop_time)
print(f"The total distance traveled is: {distance:.2f} km")

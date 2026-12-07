# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/road-trip-distance-calculator/problem?isFullScreen=true
# Problem     Road Trip Distance Calculator
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:09 p.m.
# Technique   arithmetic-calculation
# Time        O(1)
# Space       O(1)
# Insight     The total distance is calculated by multiplying the constant speed of 60 km/h by the net driving time, which is the difference between total time and stop time.
# Interview   Before: "How would you calculate the distance given total time and stop time?" After: "I subtract the stop time from the total time and multiply by the constant speed of 60 km/h, resulting in an O(1) time and space complexity solution."
# Pitfalls    (1) Failing to format the output string exactly as required, including the 'The total distance traveled is: ' prefix and the '.2f' decimal precision.  (2) Incorrectly assuming the input values are integers when the problem requires floating-point arithmetic for time calculations.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
time,stop_time=map(float,input().split())
distance=60*(time-stop_time)
print(f"The total distance traveled is: {distance:.2f} km")

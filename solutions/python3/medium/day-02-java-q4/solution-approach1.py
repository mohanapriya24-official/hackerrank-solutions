# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/day-02-java-q4/problem?isFullScreen=true
# Problem     Decimal Formatting-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 09:53 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
from decimal import Decimal, ROUND_HALF_UP

val = Decimal(input().strip())

print(val.quantize(Decimal("0.00001"), rounding=ROUND_HALF_UP))
print(val.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP))
print(val.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP))
print(val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
print(val.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
print(int(val))

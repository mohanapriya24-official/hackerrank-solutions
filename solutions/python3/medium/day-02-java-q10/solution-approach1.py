# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/day-02-java-q10/problem?isFullScreen=true
# Problem     Shape Calculation-Perimeter
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:03 p.m.
# Technique   sequential-input-arithmetic-formatting
# Time        O(1)
# Space       O(1)
# Insight     The program calculates perimeters for four distinct geometric shapes by reading seven sequential inputs and applying specific formulas, with the circle perimeter truncated to two decimal places.
# Interview   Before: "How would you calculate these perimeters?" After: "I read seven inputs sequentially and apply the respective formulas. The circle calculation uses math.pi and truncation to match the sample output, resulting in O(1) time and space complexity."
# Pitfalls    (1) The circle perimeter calculation uses int(circle*100)/100, which truncates rather than rounds the value.  (2) The input order is strictly positional, requiring exactly seven inputs in the specified sequence of side, length, width, radius, side1, base, and side2.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOU
import math
a=int(input())
l=int(input())
b=int(input())
r=int(input())
s1=int(input())
base=int(input())
s2=int(input())
print(f"Perimeter of Square:{4*a}")
rect=2*(l+b)
print(f"Perimeter of Rectangle:{rect}")
circle=2*math.pi*r
res=int(circle*100)/100
print(f"Perimeter of Circle:{res}")
tri=s1+base+s2
print(f"Perimeter of Triangle:{tri}")

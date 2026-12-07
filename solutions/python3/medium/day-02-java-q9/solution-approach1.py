# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/day-02-java-q9/problem?isFullScreen=true
# Problem     Shape Calculation-Area
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:03 p.m.
# Technique   sequential-input-arithmetic-formatting
# Time        O(1)
# Space       O(1)
# Insight     The program calculates areas for four distinct geometric shapes by reading six sequential inputs and applying specific formulas, truncating the circle area to two decimal places and the triangle area to an integer.
# Interview   Before: "How do you handle multiple shape calculations?" After: "I read six inputs sequentially and apply the respective geometric formulas. The time and space complexity are both O(1) as the number of operations is fixed regardless of input values."
# Pitfalls    (1) The circle area calculation uses int(cir*100)/100, which truncates rather than rounds the value to two decimal places.  (2) The triangle area is cast to an integer, which may lose precision if the base or height results in a non-integer product.  (3) The input reading assumes exactly six lines of input, which will fail if the input format deviates from the expected structure.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
a=int(input())
l=int(input())
w=int(input())
r=int(input())
b=int(input())
h=int(input())
sqr=a*a
rect=l*w
cir=math.pi*r*r
res=int(cir*100)/100
tri=0.5*b*h
print(f"Area of Square={sqr}")
print(f"Area of Rectangle={rect}")
print(f"Area of Circle={res}")
print(f"Area of Triangle={int(tri)}")

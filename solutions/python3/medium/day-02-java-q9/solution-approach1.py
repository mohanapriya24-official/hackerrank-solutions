# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/day-02-java-q9/problem?isFullScreen=true
# Problem     Shape Calculation-Area
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:03 p.m.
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

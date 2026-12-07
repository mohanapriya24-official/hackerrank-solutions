# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/day-02-java-q10/problem?isFullScreen=true
# Problem     Shape Calculation-Perimeter
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:03 p.m.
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

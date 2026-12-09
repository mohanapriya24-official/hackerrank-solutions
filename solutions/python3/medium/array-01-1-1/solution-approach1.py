# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 11:52 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
even=0
odd=0
for i in range(n):
    num=int(input())
    l.append(num)
    if num%2==0:
        even+=1
    else:
        odd+=1
print(f"Odd: {odd}")
print(f"Even: {even}")

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:35 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
print("Reversed array is:")
for i in range(n-1,-1,-1):
    num=int(input())
    l.append(num)
for i in range(n-1,-1,-1):
    print(l[i])

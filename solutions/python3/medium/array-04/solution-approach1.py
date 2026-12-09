# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04/problem?isFullScreen=true
# Problem     Array-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:59 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
sec=list(map(int,input().split()))
double_digit=[]
max=0
count=0
for i in range(n):
    if sec[i]>=10 and sec[i]<=99:
        if sec[i]>max:
            max=sec[i]
            count+=1
if count>=1:
    print(f"The rose he chose from the box is {max}")
else:
    print("Roses are not Found")

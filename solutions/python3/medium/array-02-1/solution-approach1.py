# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:45 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
count=0
total=0
p=[]
for i in range(n):
    num=l[i]
    if int(num**0.5)**2==num:
        p.append(num)
        count+=1
        total+=num
print("The Perfect Square Values are",*p)
print(f"The Number of Perfect Squares are {count}")
print(f"The Sum of Perfect Square is {total}")

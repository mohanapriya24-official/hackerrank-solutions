# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/array-03/problem?isFullScreen=true
# Problem     Common Data
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:11 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
s1=input().split()
s2=input().split()
l=[]
count=0
for i in s1:
    if i in s2:
        l.append(i)
        count+=1
if count==0:
    print("Data Not Found")
else:
    print("The Common data are",*l)

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/same-or-not-4-1/problem?isFullScreen=true
# Problem     Same or Not 4
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 03:57 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
e=[]
o=[]
for i in range(n):
    arr.append(int(input()))
for i in range(n):
    if arr[i]%2==0:
        e.append(arr[i])
    else:
        o.append(arr[i])
if(len(o)==0):
    print("Even")
elif(len(e)==0):
    print("Odd")
else:
    print("Mixed")

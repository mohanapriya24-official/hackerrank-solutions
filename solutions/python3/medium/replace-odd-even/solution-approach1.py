# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/replace-odd-even/problem?isFullScreen=true
# Problem     Replace-odd-even
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:39 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
new_arr=[]
for i in range(n):
    if arr[i]%2==0:
        new_arr.append("0")
    else:
        new_arr.append("1")
print("Before Replacement of value 0 and 1:"," ".join(map(str, arr)),sep="")
print("After Replacement of value 0 and 1:", " ".join(new_arr), sep="")

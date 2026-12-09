# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-06/problem?isFullScreen=true
# Problem     Array-05
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:20 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
door=list(map(int,input().split()))
add=int(input())
found=0
for i in range(n):
    if add==door[i]:
        door_no=i
        found+=1
if found>0:
    print(f"Door Number is {door_no:03d}-DN")
else:
    print("-1")

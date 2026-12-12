# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/reverse-array-in-groups-8-1/problem?isFullScreen=true
# Problem     Reverse Array in Groups 8
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:45 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int, input().split()))
k=int(input())
for i in range(0, n, k):
    for j in range(k - 1, -1, -1):
        if i + j < n:
            print(arr[i + j], end=" ")

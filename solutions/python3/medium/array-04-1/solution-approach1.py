# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04-1/problem?isFullScreen=true
# Problem     Array-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:06 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
first_max=0
second_max=0
for i in range(n):
    if arr[i]>first_max:
        first_max=arr[i]
for i in range(n):
    if arr[i]>=second_max and arr[i]!=first_max:
        second_max=arr[i]
print(f"The Second Largest Number is {second_max}")

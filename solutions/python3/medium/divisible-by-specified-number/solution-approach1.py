# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/divisible-by-specified-number/problem?isFullScreen=true
# Problem     Divisible-by-specified-number
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:29 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr1=list(map(int,input().split()))
num=int(input())
arr2=[]
count=0
total=0
for i in range(n):
    if arr1[i]%num==0:
        arr2.append(arr1[i])
        count+=1
        total+=arr1[i]
print("The elements that are divisible by",num,"is",*arr2)
print(f"The Count of the value that is divisible by {num} is {count}")
print(f"The Sum of value that is divisible by {num} is {total}")

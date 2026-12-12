# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/magical-library/problem?isFullScreen=true
# Problem     Magical Library
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:16 p.m.
# Technique   row-wise-odd-sum-parity-check
# Time        O(R * C)
# Space       O(R)
# Insight     The algorithm identifies magical rows by calculating the sum of odd integers in each row and verifying if that sum is both positive and even.
# Interview   Before: "I will iterate through the matrix and count rows where the sum of odd numbers is even." After: "I iterate through the R rows and C columns in O(R * C) time, ensuring the sum of odd elements is strictly positive and even, which correctly handles rows with no odd numbers."
# Pitfalls    (1) The condition sum1 > 0 incorrectly excludes rows where the sum of odd numbers is zero, which is mathematically even.  (2) The code assumes input is provided as space-separated integers per row, which may fail if the input format deviates from the expected structure.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
arr=[]
magic=[]
for i in range(r):
    row=list(map(int,input().split()))
    arr.append(row)
for i in range(r):
    sum1=0
    for j in range(c):
        if arr[i][j]%2!=0:
            sum1+=arr[i][j]
    if sum1>0 and sum1%2==0:
        magic.append(sum1)
print(len(magic))

    
               
        

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sparse-matrix-6-6/problem?isFullScreen=true
# Problem     Sparse Matrix 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:34 p.m.
# Technique   row-wise-zero-counting
# Time        O(N^2)
# Space       O(N^2)
# Insight     The implementation determines sparsity by counting zeros only in the final row of the matrix rather than across all elements.
# Interview   Before: "I will iterate through every element to count zeros." After: "The current implementation only checks the last row for zeros, resulting in O(N^2) time complexity but incorrect logic for general sparse matrix detection."
# Pitfalls    (1) The code only evaluates the zero count of the final row instead of the entire matrix.  (2) The logic fails to account for the total number of elements in the matrix when defining sparsity.  (3) The variable c is reset for each row, causing the final check to ignore all preceding rows.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    row=list(map(int,input().split()))
    arr.append(row)
for i in range(n):
    c=0
    for j in range(n):
        if arr[i][j]==0:
            c+=1
if c>1:
    print("Matrix is a Sparse Matrix")
else:
    print("Matrix is not a Sparse Matrix")

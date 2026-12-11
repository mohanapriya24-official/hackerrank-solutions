# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sum-of-boundaries-1/problem?isFullScreen=true
# Problem     Sum of Boundaries 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:02 p.m.
# Technique   matrix-boundary-summation
# Time        O(N*M)
# Space       O(N*M)
# Insight     The algorithm iterates through every cell in the matrix and adds the value to the total sum if the cell index corresponds to the first row, last row, first column, or last column.
# Interview   Before: "I would iterate through the matrix and check if each element is on the boundary." After: "I implemented a nested loop that checks the boundary condition for each cell in O(N*M) time, ensuring that corner elements are correctly included exactly once."
# Pitfalls    (1) The variable sum1 is incorrectly reset to zero inside the input loop, which would cause incorrect results if the logic were placed there.  (2) The code assumes the input format provides rows and columns on separate lines, which may fail if the input format changes to space-separated values.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
m=int(input())
arr=[]
sum1=0
for i in range(n):
    num=list(map(int,input().split()))
    arr.append(num)
    sum1=0

for i in range(n):
    for j in range(m):
        if i==0 or i==n-1 or j==0 or j==m-1:
            sum1=sum1+arr[i][j]
print(f"Sum of boundary is {sum1}")

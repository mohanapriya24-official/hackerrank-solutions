# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-image-19/problem?isFullScreen=true
# Problem     Rotate Image 19
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:43 a.m.
# Technique   column-major-reverse-row-traversal
# Time        O(n^2)
# Space       O(n^2)
# Insight     The clockwise rotation of an n x n matrix is achieved by iterating through columns from left to right and printing rows in reverse order from bottom to top.
# Interview   Before: "How would you rotate this matrix in-place?" After: "While the problem asks for in-place modification, this implementation prints the rotated result in O(n^2) time and O(n^2) space by traversing columns first, effectively mapping (i, j) to (n-1-i, j) for output."
# Pitfalls    (1) The implementation prints the result rather than modifying the input matrix in-place as required by the problem statement.  (2) The nested loop structure prints an extra space character at the end of each row, which may violate strict output formatting requirements.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    row=list(map(int,input().split()))
    arr.append(row)
print("After Rotation")
for j in range(n):
    for i in range(n-1,-1,-1):
        print(arr[i][j],end=' ')
    print(' ')

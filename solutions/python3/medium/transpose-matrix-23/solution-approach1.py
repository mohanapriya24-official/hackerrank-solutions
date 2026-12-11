# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/transpose-matrix-23/problem?isFullScreen=true
# Problem     Transpose Matrix 23
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:30 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=r
arr=[]
for i in range(c*r):
    arr.append(int(input()))
print("Array elements are:")
for i in range(r):
    for j in range(c):
        print(arr[i*c+j],end=' ')
    print(' ')
print("Transpose matrix is:")
for i in range(r):
    for j in range(c):
        print(arr[j*c+i],end=' ')
    print(' ')

        
    

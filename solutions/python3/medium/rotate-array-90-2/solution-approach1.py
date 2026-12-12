# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-array-90-2/problem?isFullScreen=true
# Problem     Rotate Array 90
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:25 p.m.
# Technique   nested-loop-right-shift
# Time        O(N * K)
# Space       O(1)
# Insight     The algorithm performs K successive right-shifts by moving the last element to the front and shifting all other elements one position to the right in each iteration.
# Interview   Before: "I would use slicing to rotate the array in O(N) time." After: "The current implementation uses nested loops, resulting in O(N * K) time complexity, which may exceed time limits for large N and K given the constraints of 10^5 and 10^9 respectively."
# Pitfalls    (1) The O(N * K) time complexity will cause a Time Limit Exceeded error when K is large, as the constraints allow K up to 10^9.  (2) The code fails to apply the modulo operator K = K % N, which is explicitly required by the problem statement to handle cases where K exceeds the array size.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
k=int(input())
for i in range(k):
    temp=arr[n-1]
    for j in range(n-1,0,-1):
        arr[j]=arr[j-1]
    arr[0]=temp
print(*arr)

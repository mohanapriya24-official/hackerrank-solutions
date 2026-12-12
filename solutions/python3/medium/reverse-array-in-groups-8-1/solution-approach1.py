# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/reverse-array-in-groups-8-1/problem?isFullScreen=true
# Problem     Reverse Array in Groups 8
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:45 p.m.
# Technique   strided-loop-reverse-printing
# Time        O(N)
# Space       O(1)
# Insight     The algorithm iterates through the array in chunks of size K and prints each chunk in reverse order by calculating the index offset from the start of the current group.
# Interview   Before: "I would use a temporary buffer to reverse each segment." After: "I can achieve O(N) time and O(1) space by printing indices in reverse order directly, ensuring the final partial group is handled correctly by the index check i + j < n."
# Pitfalls    (1) The index check i + j < n is essential to prevent index out of bounds errors when the last group contains fewer than K elements.  (2) Printing elements directly instead of modifying the array in-place avoids extra space but requires careful handling of the trailing space character.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int, input().split()))
k=int(input())
for i in range(0, n, k):
    for j in range(k - 1, -1, -1):
        if i + j < n:
            print(arr[i + j], end=" ")

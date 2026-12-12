# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-17/problem?isFullScreen=true
# Problem     Subarray 17
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:09 a.m.
# Technique   nested-loop-brute-force
# Time        O(n^2)
# Space       O(1)
# Insight     The algorithm iterates through all possible contiguous subarrays by maintaining a running sum for each starting index and incrementing the counter whenever the sum matches the target.
# Interview   Before: "I will use a hash map to store prefix sums for O(n) time." After: "Given the constraints and simplicity, a nested loop approach with O(n^2) time complexity is sufficient to check every subarray sum for the given input size."
# Pitfalls    (1) The O(n^2) time complexity may exceed the time limit for the maximum input size of 2 * 10^4.  (2) The nested loop structure fails to account for potential integer overflow if the sum exceeds standard integer limits, though Python handles large integers automatically.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
nums=list(map(int,input().split()))
target=int(input())
c=0
for i in range(n):
    sum1=0
    for j in range(i,n):
        sum1+=nums[j]
        if sum1==target:
            c+=1
print(c)

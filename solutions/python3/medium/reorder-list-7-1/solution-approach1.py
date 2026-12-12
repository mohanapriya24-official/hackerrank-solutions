# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/reorder-list-7-1/problem?isFullScreen=true
# Problem     Reorder List 7
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:47 p.m.
# Technique   two-pointers-array-reordering
# Time        O(n)
# Space       O(n)
# Insight     The algorithm uses two pointers starting at the ends of the array to alternately append elements to a new list until the pointers meet or cross.
# Interview   Before: "How would you reorder the list to interleave elements from the front and back?" After: "I used two pointers to traverse the array from both ends, achieving O(n) time and O(n) space complexity while correctly handling the middle element in odd-length lists."
# Pitfalls    (1) Failing to check if left equals right before appending the right pointer, which causes duplicate elements in odd-length lists.  (2) Incorrectly initializing the right pointer to n instead of n-1, leading to an index out of bounds error.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int, input().split()))
res=[]
left=0
right=n - 1
while left <= right:
    res.append(arr[left])
    if left != right:
        res.append(arr[right])
    left += 1
    right -= 1
print("Reorder List is:")
print(res)

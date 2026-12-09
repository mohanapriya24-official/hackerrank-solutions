# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/replace-odd-even/problem?isFullScreen=true
# Problem     Replace-odd-even
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:39 p.m.
# Technique   linear-scan-transformation
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the input array once, mapping each element to zero if even or one if odd, and stores the results in a new list.
# Interview   Before: "How would you transform an array based on parity?" After: "I iterate through the array in O(n) time and O(n) space, checking each element's parity with the modulo operator to replace it with 0 or 1 as required by the problem constraints."
# Pitfalls    (1) Failing to handle the specific output format strings required by the problem statement.  (2) Assuming the input array size n matches the number of elements provided in the second line of input.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
new_arr=[]
for i in range(n):
    if arr[i]%2==0:
        new_arr.append("0")
    else:
        new_arr.append("1")
print("Before Replacement of value 0 and 1:"," ".join(map(str, arr)),sep="")
print("After Replacement of value 0 and 1:", " ".join(new_arr), sep="")

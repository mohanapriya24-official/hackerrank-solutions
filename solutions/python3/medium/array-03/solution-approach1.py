# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/array-03/problem?isFullScreen=true
# Problem     Common Data
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:11 p.m.
# Technique   linear-scan-membership-check
# Time        O(N*M)
# Space       O(N)
# Insight     The algorithm identifies common elements by iterating through the first list and checking for membership in the second list, collecting matches in a result list.
# Interview   Before: "How would you find common elements between two lists?" After: "I would iterate through the first list and check each element's existence in the second list, resulting in O(N*M) time complexity, while handling the 'Data Not Found' case when no matches exist."
# Pitfalls    (1) The O(N*M) time complexity may exceed limits for large inputs compared to a hash-set approach.  (2) The code assumes the input lists are provided as space-separated strings, which may fail if input formatting deviates from the sample.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
s1=input().split()
s2=input().split()
l=[]
count=0
for i in s1:
    if i in s2:
        l.append(i)
        count+=1
if count==0:
    print("Data Not Found")
else:
    print("The Common data are",*l)

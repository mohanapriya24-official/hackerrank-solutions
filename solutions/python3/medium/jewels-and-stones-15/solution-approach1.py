# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/jewels-and-stones-15/problem?isFullScreen=true
# Problem     Jewels and stones 15
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:01 p.m.
# Technique   hash-set-membership-simulation
# Time        O(J*U + S)
# Space       O(U)
# Insight     The algorithm identifies unique jewel types by building a string of distinct characters and then iterates through the stones to count occurrences matching those types.
# Interview   Before: "I will iterate through stones and check if each exists in the jewels string." After: "Since the jewels string might contain duplicates, I first extract unique types to ensure O(1) average lookup time, resulting in O(J*U + S) time complexity where U is the number of unique jewels."
# Pitfalls    (1) The implementation uses string concatenation for the unique set, which increases time complexity to O(J*U) instead of O(J) with a hash set.  (2) The code assumes input is provided via two separate lines from STDIN as per the problem structure.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
jewel=input()
stone=input()
count=0
new=''
for i in jewel:
    if i not in new:
        new+=i
for i in stone:
    if i in new:
        count+=1
print(count)

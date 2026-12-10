# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/string-anagram-1-4/problem?isFullScreen=true
# Problem     String-anagram
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:19 p.m.
# Technique   list-removal-frequency-check
# Time        O(N^2)
# Space       O(N)
# Insight     The algorithm verifies anagram status by iteratively removing each character of the first string from a mutable list representation of the second string.
# Interview   Before: "I would sort both strings and compare them for O(N log N) time." After: "This implementation uses list removal, resulting in O(N^2) time complexity because remove() scans the list, which is inefficient for large strings compared to a frequency map."
# Pitfalls    (1) The use of list.remove() inside a loop creates an O(N^2) time complexity, which may cause performance issues for very long input strings.  (2) The logic relies on the initial length check n1 != n2 to handle cases where strings have different character counts, which is necessary for the subsequent removal process.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s1 = input()
s2 = input()
n1 = len(s1)
n2 = len(s2)
count = 0
if n1 != n2:
    print("Strings aren't anagrams")
else:
    s2_list = list(s2)
    for i in s1:
        if i in s2_list:
            count += 1
            s2_list.remove(i)
    if count == n1:
        print("Strings are anagrams")
    else:
        print("Strings aren't anagrams")

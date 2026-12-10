# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/string-anagram-1-4/problem?isFullScreen=true
# Problem     String-anagram
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:19 p.m.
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

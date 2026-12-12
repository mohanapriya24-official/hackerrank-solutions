# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/jewels-and-stones-15/problem?isFullScreen=true
# Problem     Jewels and stones 15
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:01 p.m.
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

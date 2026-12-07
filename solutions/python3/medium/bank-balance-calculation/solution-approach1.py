# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/bank-balance-calculation/problem?isFullScreen=true
# Problem     Bank Balance Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:10 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
i,d,w=map(int,input().split())
if(d>0 and w>=0):
    bal=i+d
    amt=bal-w
    print(f"Your final balance is: ${amt}")
elif(d>=0 and w<=0):
    amt=i+d
    print(f"Your final balance is: ${amt}")
elif(d<=0 and w>0):
    amt=i-w
    print(f"Your final balance is: ${amt}")
else:
    print("No balance")

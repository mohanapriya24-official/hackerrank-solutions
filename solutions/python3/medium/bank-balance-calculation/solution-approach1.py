# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/bank-balance-calculation/problem?isFullScreen=true
# Problem     Bank Balance Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:10 p.m.
# Technique   conditional-arithmetic-logic
# Time        O(1)
# Space       O(1)
# Insight     The program calculates the final bank balance by applying conditional logic to handle various combinations of deposit and withdrawal amounts.
# Pitfalls    (1) The output format requires an exact string match including the dollar sign, which is sensitive to spacing and punctuation.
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

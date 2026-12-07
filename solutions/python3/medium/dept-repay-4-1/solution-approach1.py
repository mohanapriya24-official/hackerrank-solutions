# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/dept-repay-4-1/problem?isFullScreen=true
# Problem     Dept repay
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 04:04 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
P,I,T=int(input()),int(input()),int(input())
SI=P*I*T/100
final_cost=P+SI
final_dis=SI*2/100
repay=final_cost-final_dis
print(f"{SI:.2f}")
print(f"{final_cost:.2f}")
print(f"{final_dis:.2f}")
print(f"{repay:.2f}")

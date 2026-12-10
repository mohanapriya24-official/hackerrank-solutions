# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/learning-digital-lock/problem?isFullScreen=true
# Problem     Learning Digital Lock
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:30 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
sum1=0
m=1
while(n!=0):
    rem=n%2
    n=n//2
    sum1=sum1+rem*m
    m=m*10
actual=str(sum1)
toggle=''
for i in actual:
    if i=='0':
        toggle+='1'
    else:
        toggle+='0'
res=int(toggle,2)
print(res)

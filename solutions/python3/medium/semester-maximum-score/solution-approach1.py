# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/semester-maximum-score/problem?isFullScreen=true
# Problem     Semester Maximum Score
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:39 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
sem = int(input())
no_of_sub = []
for i in range(sem):
    no_of_sub.append(int(input()))
sem_mark = []
invalid = False
for i in range(sem):
    mark = []
    for j in range(no_of_sub[i]):
        m = int(input())
        if m < 0 or m > 100:
            invalid = True
        mark.append(m)
    sem_mark.append(mark)

print("Enter no of semester:")
print(sem)
for i in range(sem):
    print(f"Enter no of subjects in {i+1} semester:")
    print(no_of_sub[i])

for i in range(sem):
    print(f"Marks obtained in semester {i+1}:")
    for m in sem_mark[i]:
        print(m)

if invalid:
    print("You have entered invalid mark.")
else:
    for i in range(sem):
        max_mark = 0
        for j in range(len(sem_mark[i])):
            if sem_mark[i][j] > max_mark:
                max_mark = sem_mark[i][j]
        print(f"Maximum mark in {i+1} semester:{max_mark}")

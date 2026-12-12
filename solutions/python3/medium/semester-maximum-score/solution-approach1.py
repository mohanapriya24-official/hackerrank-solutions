# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/semester-maximum-score/problem?isFullScreen=true
# Problem     Semester Maximum Score
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:39 p.m.
# Technique   nested-list-validation-and-max
# Time        O(N * M)
# Space       O(N * M)
# Insight     The implementation collects all semester marks into a nested list structure before validating the range and calculating the maximum for each semester.
# Interview   Before: "How would you handle invalid input ranges while processing multiple semesters?" After: "I store all inputs first to validate the entire dataset in O(N * M) time, ensuring that if any mark falls outside the 0-100 range, the program correctly flags it instead of outputting partial results."
# Pitfalls    (1) The code prints the error message only after reading all inputs, which may be unexpected if the user expects immediate termination upon entering an invalid mark.  (2) The logic assumes all inputs are provided sequentially as integers, which will raise a ValueError if non-numeric input is provided.  (3) The maximum mark calculation initializes at 0, which is correct for the 0-100 range but would fail if all marks were negative.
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

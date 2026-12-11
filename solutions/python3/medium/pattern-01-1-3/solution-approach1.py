# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-01-1-3/problem?isFullScreen=true
# Problem     Pattern-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 10:12 p.m.
# Technique   iterative-string-pattern-generation
# Time        O(n^2)
# Space       O(n)
# Insight     The program constructs each row by concatenating a leading space buffer, a fixed '1' prefix, a sequence of uppercase letters determined by the current row index, and a trailing '1' suffix.
# Interview   Before: "How would you generate this symmetric character pattern?" After: "I iterate from 1 to n, calculating the required spaces and character sequence for each row. The time complexity is O(n^2) because the inner character generation grows linearly with the row index, resulting in a quadratic total output size."
# Pitfalls    (1) The character sequence logic uses 2*(i-1)-1, which incorrectly handles the first row if not guarded by the i == 1 condition.  (2) The character generation relies on chr(65 + j), which will produce non-alphabetic characters if the input n exceeds 14.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

for i in range(1, n + 1):
    spaces = " " * (n - i)
    if i == 1:
        print(spaces + "1")
    else:
        letters = "".join(chr(65 + j) for j in range(2 * (i - 1) - 1))
        print(spaces + "1" + letters + "1")

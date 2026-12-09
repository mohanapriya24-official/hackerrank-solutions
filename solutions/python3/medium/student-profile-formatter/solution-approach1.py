# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/student-profile-formatter/problem?isFullScreen=true
# Problem     Student Profile Formatter
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 09:54 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDO
roll, cgpa, sec, name, course = input().split(maxsplit=4)

cgpa = cgpa[:cgpa.find('.') + 2]

print(f"[TAG-{roll}-{sec}] {name}: {course} (${cgpa})")

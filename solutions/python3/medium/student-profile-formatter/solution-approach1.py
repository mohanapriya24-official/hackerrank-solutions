# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/student-profile-formatter/problem?isFullScreen=true
# Problem     Student Profile Formatter
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 09:54 p.m.
# Technique   string-split-maxsplit-formatting
# Time        O(N)
# Space       O(N)
# Insight     The implementation uses a single split operation with a maxsplit constraint to isolate the first four tokens while preserving the remaining multi-word string as the final attribute.
# Interview   Before: "How do you handle mixed-type input with spaces?" After: "I use split with maxsplit=4 to separate the fixed tokens from the trailing multi-word string, ensuring O(N) time complexity while correctly parsing the address field."
# Pitfalls    (1) Using standard split without maxsplit would incorrectly fragment the multi-word address string into separate tokens.  (2) The manual slicing of the CGPA string assumes a decimal point exists, which may cause an index error if the input format is violated.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDO
roll, cgpa, sec, name, course = input().split(maxsplit=4)

cgpa = cgpa[:cgpa.find('.') + 2]

print(f"[TAG-{roll}-{sec}] {name}: {course} (${cgpa})")

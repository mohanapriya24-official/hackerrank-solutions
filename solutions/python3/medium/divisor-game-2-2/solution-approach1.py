# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/divisor-game-2-2/problem?isFullScreen=true
# Problem     Divisor Game 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:17 a.m.
# Technique   parity-check-game-theory
# Time        O(1)
# Space       O(1)
# Insight     The game is equivalent to a parity check because an even number allows a player to always move to an odd number, while an odd number forces a player to move to an even number.
# Interview   Before: "I would simulate the game using recursion with memoization to track winning states." After: "Since the game state depends only on parity, I can determine the winner in O(1) time by checking if n is even, which is the winning condition for Alice."
# Pitfalls    (1) Assuming the game requires complex state tracking when the parity rule is sufficient.  (2) Misinterpreting the winning condition for odd numbers, which always force a transition to an even state.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
if n % 2 == 0:
    print("true")
else:
    print("false")

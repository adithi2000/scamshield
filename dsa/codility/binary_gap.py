

# ---------------------------------------------------------------------------
# Codility Lesson 1 — BinaryGap  ✅ Dec 19 (solved myself; all edge cases pass)
# https://app.codility.com/programmers/lessons/1-iterations/binary_gap/
#
# Approach 1 (mine): read bits right → left with x % 2 and x // 2.
#   count zeros; at a 1: best = max(best, zeros), zeros = 0.
#   Trailing zeros (before the first 1, reading from the right) are NOT a gap:
#   handled by resetting best while only one 1 has been seen.
#   Cleaner: only count zeros once count_1 > 0.
# Approach 2: remember the index of the previous 1; at each 1: gap = i - prev - 1
#   (-1 not +1: zeros BETWEEN the two 1s, both ends excluded). Trailing zeros never count.
# Time O(log N) (~31 steps max), space O(1).
#
# Process that worked: solve by hand → write the steps in English → code them.

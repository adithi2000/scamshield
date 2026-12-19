# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")

def solution(A):
    # Implement your solution here
    if len(A) == 1:
        return A[0]
    seen = set()
    for n in A:
        if n in seen:
            seen.remove(n)
            continue
        seen.add(n)
    return seen.pop()

        


# ---------------------------------------------------------------------------
# Codility Lesson 2 — OddOccurrencesInArray  ✅ Dec 19 (solved myself; 7/7 + 1M-element test in 0.07 s)
# https://app.codility.com/programmers/lessons/2-arrays/odd_occurrences_in_array/
#
# "Light switch" set: 1st time → add, 2nd time → remove, 3rd → add… Pairs switch off;
# only the unpaired value is left → return seen.pop() (pop RETURNS the item; remove returns None).
# Don't rely on positions (i vs i+2): pairs can be anywhere, e.g. [2, 2, 3].
# Edge cases: 1 element; the same value 4+ times ([9,9,9,9,7]); the answer first or last.
# Time O(n), space O(n). (Bonus trick for later: XOR of all values, O(1) space.)

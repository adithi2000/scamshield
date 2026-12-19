# Codility Lesson 7 — Fish (stack, collision type)
# https://app.codility.com/programmers/lessons/7-stacks_and_queues/fish/
#
# B[i] = 0 → upstream (←)   B[i] = 1 → downstream (→)
# Two questions, kept SEPARATE:
#   1. Do they meet?   only top-of-stack → (1) with newcomer ← (0)
#   2. Who survives?   only size
#
# ✅ Dec 19: 6/6 tests, 2000 random tests, 100k fish in 0.016 s. O(n) time, O(n) space.
# The stack holds every survivor so far; the answer = len(stack).
# My bugs on the way (all fixed):
#   1. pair order: the TOP must be → (1) and the NEWCOMER ← (0): (B[stack[-1]], B[i]) == (1, 0)
#   2. `continue` in the fight loop → infinite loop (TLE). `break` leaves the loop.
#   3. alive = True must be reset at the START of each fish (inside the for loop)
#   4. `if not stack: stack.append(i)` pushed the first fish twice → deleted
#   5. `while stack and ...` so stack[-1] never runs on an empty stack
# Lesson: the example passing ≠ correct. Only 1 of 6 tests passed before the fixes.


def solution(A, B):
    # Implement your solution here
    stack = []
    for i in range(len(A)):
        alive = True
        while stack and (B[stack[-1]],B[i]) == (1, 0):
            if A[i] > A[stack[-1]]:
                stack.pop()
            else:
                alive = False
                break
        if alive:
            stack.append(i)

    return len(stack)


if __name__ == "__main__":
    tests = [
        ([4, 3, 2, 1, 5], [0, 1, 0, 0, 0], 2),   # the Codility example
        ([1, 2], [1, 0], 1),                     # → meets ←, the right one is bigger
        ([2, 1], [1, 0], 1),                     # → meets ←, the left one is bigger
        ([1, 2], [0, 1], 2),                     # ← then → : moving apart
        ([5], [1], 1),                           # a single fish
        ([1, 2, 3], [0, 0, 0], 3),               # all the same direction
    ]
    for A, B, expected in tests:
        try:
            got = solution(A, B)
        except Exception as e:
            got = repr(e)
        print(A, B, "got", got, "expected", expected, "OK" if got == expected else "FAIL")

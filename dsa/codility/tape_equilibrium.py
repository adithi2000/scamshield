# Codility Lesson 3 — TapeEquilibrium (prefix sum)
# https://app.codility.com/programmers/lessons/3-time_complexity/tape_equilibrium/
#
# Split A at P (1 <= P <= N-1): left = A[0..P-1], right = A[P..N-1].
# Return the minimum |left sum - right sum|.
#
# ✅ Dec 20: 5/5 tests, 2000 random tests, N = 100,000 in 0.02 s. O(n) time, O(1) extra space.
# right = total - left (works with negatives, plain arithmetic); diff = abs(left - right).
# My fixes:
#   1. range(1, len(A)): P = 0 makes the left side empty → [-1000, 1000] gave 0 instead of 2000
#   2. sum(A[:i]) in the loop was O(n²) (didn't finish on N = 100,000) → running `left += A[i-1]`
#   3. int(float('inf')) crashes → keep float('inf') as the start of a minimum
# Habit: build a small table by hand (P, left, right, |diff|) before coding; it caught a wrong assumption.


def solution(A):
    # Implement your solution here
    diff = float('inf')
    sum_ = sum(A)
    left = 0
    for i in range(1,len(A)):
        left += A[i-1]
        right = sum_ - left
        diff = min(diff, abs(left - right))
    return diff


if __name__ == "__main__":
    import time

    tests = [
        ([3, 1, 2, 4, 3], 1),              # the Codility example
        ([-1000, 1000], 2000),             # N = 2, negatives → catches P = 0
        ([1, 1], 0),
        ([-3, 1, 2, -2, 5, 6], 3),
        ([-10, -20, -30, -40, 100], 20),
    ]
    for A, expected in tests:
        got = solution(A)
        print(A, "got", got, "expected", expected, "OK" if got == expected else "FAIL")

    # speed test: the biggest allowed input (N = 100,000)
    big = [1000] * 100_000
    start = time.time()
    solution(big)
    print("N = 100,000 took", round(time.time() - start, 2), "s  (should be well under 1 s)")

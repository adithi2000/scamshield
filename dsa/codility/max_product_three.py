# Codility Lesson 6 — MaxProductOfThree (sorting + negative numbers)
# https://app.codility.com/programmers/lessons/6-sorting/max_product_of_three/
#
# Sort ascending once. Only 2 candidates can be the best triplet:
#   1. last 3          → the 3 biggest
#   2. first 2 + last 1 → the 2 most negative (neg × neg = big positive) × the biggest
# Answer = the larger of the two. (First 3 never helps: 3 negatives → negative.)
# Time O(n log n) (sort), space O(n) (sorted copy).


def solution(A):
    # Implement your solution here
    sort_A = sorted(A)
    prod_back = sort_A[-1] * sort_A[-2] * sort_A[-3]
    prod_front = sort_A[0] * sort_A[1] * sort_A[-1]

    if prod_back > prod_front:
        return prod_back
    return prod_front


if __name__ == "__main__":
    tests = [
        ([-3, 1, 2, -2, 5, 6], 60),      # the Codility example
        ([-10, -10, 1, 2, 3], 300),      # two big negatives win
        ([-5, -4, -3, -2, -1], -6),      # all negative → last 3 (closest to zero)
        ([0, 0, 0], 0),                  # zeros
        ([-1, 0, 2], 0),                 # exactly 3 elements
        ([1000, 1000, 1000], 10**9),     # biggest values
        ([-1000, -1000, 1000], 10**9),   # two biggest negatives × biggest positive
    ]
    for A, expected in tests:
        got = solution(A)
        print(A, "got", got, "expected", expected, "OK" if got == expected else "FAIL")

# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")

def solution(A, K):
    # Implement your solution here
    if len(A) <= 1:
        return A
    n = len(A)

    if n == K:
        return A
    
    result = [0] * n

    for i in range(n):
        result[(i+K)%n] = A[i]
    return result

# ---------------------------------------------------------------------------
# Codility Lesson 2 — CyclicRotation  ✅ Dec 19 (solved myself; 9/9 edge cases)
# https://app.codility.com/programmers/lessons/2-arrays/cyclic_rotation/
#
# Each element at index i moves to (i + K) % n: shift first, then wrap (brackets!).
# Indices of a circle = remainders (see dsa_patterns.md §7 Modulo).
# Edge cases: empty array (n = 0 → % 0 would crash: return early), K > n, K = 0, one element.
# `if n == K` isn't needed: % already handles any number of full laps.
# Time O(n), space O(n) (new list, so nothing is overwritten while reading A).

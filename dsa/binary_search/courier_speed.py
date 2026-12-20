# The Night-Shift Courier (OA story)  =  LeetCode #875 Koko Eating Bananas
# https://leetcode.com/problems/koko-eating-bananas/
#
# A courier must deliver n piles of parcels; pile i has piles[i] parcels.
# Each HOUR the courier picks ONE pile and delivers up to k parcels from it.
# If the pile has fewer than k left, they finish it and the rest of that hour is wasted
# (they can't switch piles mid-hour). The shift is h hours long.
# Return the SMALLEST whole number k that delivers everything within h hours.
#
# Constraints: 1 <= n <= 10^4,  n <= h <= 10^9,  1 <= piles[i] <= 10^9
#
# Pattern: binary search on the ANSWER (notes/binary_search.md §3, Template 2)
#   1. smallest possible k = ?      largest possible k = ?
#   2. works(k) = ?                 (hours for one pile of size p at speed k = ?)
#   3. does works() flip only once (no no YES YES)? why?
#
# ✅ Dec 20: 6/6 tests, 1000 random tests, n = 10^4 piles up to 10^9 in 0.02 s.
#   lo = 1 (slowest possible), hi = max(piles) (every pile takes 1 hour; faster can't help)
#   works(k) = hours_needed(piles, k) <= h → flips once: ❌ ❌ ❌ ✅ ✅ (faster never needs more hours)
# Time: O(n · log(max pile)) ≈ 10^4 × 30 · Space: O(1)
# My bugs on the way:
#   1. piles[i] = PARCELS, not hours; h is FIXED; k is what we search (not the list, no sorting)
#   2. round(i // k) / round(i / k) → must round UP: math.ceil(i / k) or (i + k - 1) // k
#      (any leftover parcel needs a whole extra hour: 7 at 3/hour = 3 + 3 + 1 = 3 hours)
#   3. `while lo <= high` with `high = mid` → infinite loop when lo == high → use `while lo < high`
#   4. looking for hours == h exactly → wrong; ask only "does mid work?" (hours <= h)
#   5. return 0 → return lo

import math

def hours_needed(piles: list[int], k: int) -> int:
    """Total hours to deliver every pile at speed k."""
    # your code here
    total = 0
    for i in piles:
        hours = math.ceil(i/k)
        total += hours
    return total


def min_speed(piles: list[int], h: int) -> int:
    """Smallest k such that hours_needed(piles, k) <= h."""
    # Number of parcels in the pile -> and you choose a K , and that K
    # K is the speed of delivering the parcel , ( speed is assume k parcels per hour)
    # k parcels per hour -> if i//k < 1 -> round off to 1 ( round off )
    # if == h -> then stop , if less , on K values (lo = 1 , high = max(parcels) why max because maximum number of parcels)
    # maximum number of parcels i can deliver in an hour 

    lo = 1
    high = max(piles)

    while lo < high :
        mid = (lo + high) // 2
        hours = hours_needed(piles,mid)
        if hours > h:
            lo = mid + 1
        elif hours <= h:
            high = mid
    return lo


if __name__ == "__main__":
    # check the helper first
    print("hours [3,6,7,11] at k=4:", hours_needed([3, 6, 7, 11], 4), "(expected 8)")
    print("hours [3,6,7,11] at k=3:", hours_needed([3, 6, 7, 11], 3), "(expected 10)")

    tests = [
        ([3, 6, 7, 11], 8, 4),
        ([30, 11, 23, 4, 20], 5, 30),          # h = n → one hour per pile → k = max pile
        ([30, 11, 23, 4, 20], 6, 23),
        ([1], 1, 1),                            # smallest input
        ([1000000000], 2, 500000000),           # huge pile → brute force would be far too slow
        ([5, 5, 5], 1000000000, 1),             # lots of time → slowest speed works
    ]
    for piles, h, expected in tests:
        got = min_speed(piles, h)
        print(piles, h, "got", got, "expected", expected, "OK" if got == expected else "FAIL")

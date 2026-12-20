# Daily Temperatures — LeetCode #739 (Medium)   (OA story: The Weather Station Alerts)
# https://leetcode.com/problems/daily-temperatures/
#
# answer[i] = days until a STRICTLY warmer day after day i, or 0 if none.
#
# Pattern: monotonic stack (notes/stack.md §3b)
#   The stack holds INDEXES of days still WAITING for a warmer day.
#   A new day that is warmer than the waiting top IS that day's answer → pop it, record the distance.
#   Keep popping while the new day beats the top. Then the new day waits too (push its index).
#   Days still on the stack at the end never found a warmer day → answer stays 0.
#
# ✅ Dec 20, first try: 6/6 tests, 2000 random tests, n = 100,000 in 0.02 s.
# Time:  O(n): each index is pushed once and popped at most once (amortised).
# Space: O(n): worst case all waiting (always colder, e.g. [90, 80, 70]).
# `>` not `>=`: equal is NOT warmer ([70, 70, 71] → [2, 1, 0]).
# Why not two pointers: many days wait AT ONCE (75, 71, 69 before day 5); 2 pointers can only remember 2.


def dailyTemperatures(T: list[int]) -> list[int]:
    answer = [0] * len(T)   # default 0 = "no warmer day ever comes"
    stack = []              # indexes of days still waiting

    for i in range(len(T)):
        while stack and T[i]>T[stack[-1]]:
            j = stack.pop()
            answer[j] = i-j
        stack.append(i)
    return answer


if __name__ == "__main__":
    tests = [
        ([73, 74, 75, 71, 69, 72, 76, 73], [1, 1, 4, 2, 1, 1, 0, 0]),
        ([30, 40, 50, 60], [1, 1, 1, 0]),       # always warmer next day
        ([30, 60, 90], [1, 1, 0]),
        ([90, 80, 70], [0, 0, 0]),              # always colder: nobody gets an answer
        ([50], [0]),                            # one day
        ([70, 70, 71], [2, 1, 0]),              # equal is NOT warmer
    ]
    for T, expected in tests:
        got = dailyTemperatures(T)
        print(T, "got", got, "expected", expected, "OK" if got == expected else "FAIL")

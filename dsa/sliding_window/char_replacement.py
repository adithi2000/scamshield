# Longest Repeating Character Replacement — LeetCode #424 (Medium)
# https://leetcode.com/problems/longest-repeating-character-replacement/
#
# s has uppercase letters only. You may change at most k characters.
# Return the length of the longest substring that can be made of one repeated letter.
#
# Pattern: sliding window (variable size) + dict of counts
#   changes needed = window length - count of the most frequent letter
#   window is valid  ⇔  changes needed <= k
#   (keep the most frequent letter → fewest changes)
#
# Time:  O(26 · n) = O(n) — max() over at most 26 keys per step
# Space: O(1) — at most 26 keys
#
# Bug I hit: forgot `left += 1` inside the while → the window never shrank → infinite loop (TLE).
# Habit: in every while loop, point to the line that makes the condition False.


def characterReplacement(s: str, k: int) -> int:
    left = 0
    count_dict = {}
    best = 0
    for right in range(len(s)):
        count_dict[s[right]] = count_dict.get(s[right], 0) + 1
        while (right - left + 1) - max(count_dict.values()) > k:
            count_dict[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    print(characterReplacement("ABAB", 2))      # 4
    print(characterReplacement("AABABBA", 1))   # 4
    print(characterReplacement("A", 0))         # 1
    print(characterReplacement("AAAA", 0))      # 4
    print(characterReplacement("ABCDE", 1))     # 2
    print(characterReplacement("ABAB", 0))      # 1

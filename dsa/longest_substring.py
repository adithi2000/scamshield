# Longest Substring Without Repeating Characters — LeetCode #3 (Medium)
# https://leetcode.com/problems/longest-substring-without-repeating-characters/
#
# Given a string s, return the length of the longest substring (contiguous!) that has
# no repeating characters.
#
# Pattern: sliding window (variable size) + set of characters in the window
def lengthOfLongestSubstring(s: str) -> int:
        left = 0
        best = 0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            best = max(best, right - left + 1)
        return best
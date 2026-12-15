# Valid Anagram — LeetCode #242 (Easy)
# https://leetcode.com/problems/valid-anagram/
#
# Given two strings s and t, return True if t is an anagram of s, otherwise False.
# An anagram uses exactly the same letters, the same number of times, in any order.
#
# Pattern: hashing — count frequencies and compare

def isAnagram(self, s: str, t: str) -> bool:
    s_count = {}
    t_count = {}
    if len(s) != len(t):
            return False
    for char in s:
        s_count[char] = s_count.get(char,0)+1
    for char in t:
        t_count[char] = t_count.get(char,0)+1
    return s_count == t_count

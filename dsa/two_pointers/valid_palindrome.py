# Valid Palindrome — LeetCode #125 (Easy)
# https://leetcode.com/problems/valid-palindrome/
#
# A phrase is a palindrome if, after converting all uppercase letters to lowercase and
# removing all non-alphanumeric characters, it reads the same forward and backward.
# Given a string s, return True if it is a palindrome, otherwise False.
#
# Pattern: two pointers (opposite ends)

def isPalindrome(s: str) -> bool:
    cleaned = s.strip().casefold()
    print(cleaned)
    if len(cleaned) == 0:
        return True
    left = 0
    right = len(cleaned)-1
    while left < right:
        if  not cleaned[left].isalnum():
            left += 1
            continue
        if not cleaned[right].isalnum():
            right -= 1
            continue
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True

if __name__ == "__main__":
    s = ".,"
    print(isPalindrome(s))
        


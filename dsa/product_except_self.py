# Product of Array Except Self — LeetCode #238 (Medium)
# https://leetcode.com/problems/product-of-array-except-self/
#
# Given nums, return answer where answer[i] = product of every number except nums[i].
# No division allowed, must be O(n).
#
# Pattern: prefix + suffix (prefix product)
#   prefix[i] = product of everything LEFT of i  (excludes i)
#   suffix[i] = product of everything RIGHT of i (excludes i)
#   answer[i] = prefix[i] * suffix[i]
#
# Time:  O(n) — 3 separate passes, O(3n) = O(n)
# Space: O(n) extra — the prefix and suffix lists
# Follow-up (TODO): O(1) extra space — build prefix inside the answer list,
#                   keep the suffix as one running variable.


def productExceptSelf(nums: list[int]) -> list[int]:
    prefix = [0] * (len(nums))
    prefix[0] = 1                      # nothing on the left
    suffix = [0] * (len(nums))
    suffix[-1] = 1                     # nothing on the right
    for i in range(1, len(nums)):      # left → right: read i-1, write i
        prefix[i] = prefix[i-1] * nums[i-1]
    for i in range(len(nums)-2, -1, -1):   # right → left: read i+1, write i
        suffix[i] = suffix[i+1] * nums[i+1]
    return [prefix[i] * suffix[i] for i in range(len(nums))]


if __name__ == "__main__":
    print(productExceptSelf([1, 2, 3, 4]))        # [24, 12, 8, 6]
    print(productExceptSelf([-1, 1, 0, -3, 3]))   # [0, 0, 9, 0, 0]
    print(productExceptSelf([0, 0, 2]))           # [0, 0, 0]

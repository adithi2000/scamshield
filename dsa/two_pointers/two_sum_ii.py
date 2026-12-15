# Two Sum II - Input Array Is Sorted — LeetCode #167 (Medium)
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
#
# Given a 1-indexed list of integers `numbers` sorted in non-decreasing order, find two
# numbers that add up to `target`. Return their indices as [index1, index2] (1-indexed,
# index1 < index2). Exactly one solution exists. You must use only O(1) extra space.
#
# Pattern: two pointers (opposite ends) on a sorted array

def twoSum(numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers)-1
        if len(numbers) == 2:
            if numbers[0]+numbers[1] == target:
                return [1,2]
        while left < right :
            sum_ = numbers[left]+numbers[right]
            if sum_ == target:
                return [left + 1, right + 1]
            if sum_ > target:
                right -= 1
            if sum_ < target:
                left += 1
        return [-1, -1]
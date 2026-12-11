# 3Sum — LeetCode #15 (Medium)
# https://leetcode.com/problems/3sum/
#
# Given an integer list nums, return all the triplets [nums[i], nums[j], nums[k]] such that
# i, j, k are different indices and nums[i] + nums[j] + nums[k] == 0.
# The answer must not contain duplicate triplets.
#
# Pattern: sort + fix one number + two pointers on the rest
def threeSum(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    result = list()
    if set(nums) == {0}:
        return [[0,0,0]]
    for m in range(len(nums)):
        if m > 0 and nums[m]==nums[m-1]:
            continue
        left = m + 1
        right = len(nums) - 1
        target = (-1)*nums[m]
        while left < right:
            sum_ = nums[left] + nums[right]
            if sum_ == target:
                ans = [nums[m],nums[left],nums[right]]
                #move both , since even if repeated numbers are not recorded , because , see if i keep left, i will need same ryt, same triplet will have to be added again so no use
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left -1]:
                    left += 1
                result.append(ans)
            elif sum_ < target :
                left += 1
            else:
                right -= 1
            
    return result
    


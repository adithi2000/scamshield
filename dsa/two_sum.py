# Two Sum — LeetCode #1 (Easy)
# https://leetcode.com/problems/two-sum/
#
# Given nums and target, return the indices of the two numbers that add up to target.
# Exactly one solution exists; the same element can't be used twice.
#
# Pattern: hashmap — "have I seen the complement before, and where?"

def two_sum_brute(nums,target): # complexity O(n^2)
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i] + nums[j] == target:
                return (i,j)

def two_sum(nums, target): # compexity O(n)
    sum_pos = {}
    #complement technique
    for i in range(len(nums)):
        x = sum_pos.get(target-nums[i])
        if x is None:
            sum_pos[nums[i]]=i
            continue
        return (x,i)
    return (-1,-1)

if __name__ == "__main__":
    print(two_sum([2,7,11,15],9))
    print(two_sum_brute([2,7,11,15],9))
    print(two_sum_brute([3,3],6))
    
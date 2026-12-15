# https://leetcode.com/problems/longest-consecutive-sequence/

# Line 12: The nested loop structure results in O(n^2) time complexity as it rescans the set for every element. -> add break statwement
# skip aseesement if n-1 is in list , we will count all at once there
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        set_nums = set(nums)
        set_len = len(set_nums)
        best = 0
        for n in set_nums:
            if n - 1 in set_nums:
                continue
            len_ = 1
            for i in range(1,set_len):
                if n+i in set_nums:
                    len_ += 1
                else:
                    break
            best = max(best,len_)
        return best


        


        
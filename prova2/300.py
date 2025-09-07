'''
300. Longest Increasing Subsequence (Medium)

Given an integer array nums, return the length of the longest strictly increasing subsequence.
'''

class Solution(object):
    def LISindex(self, nums, index, memo):
        if memo[index]:
            return memo[index]
        max_size = 1
        for i in range(index+1, len(nums)):
            if nums[i] > nums[index]:
                size = 1 + self.LISindex(nums, i, memo)
                max_size = max(max_size, size)
        memo[index] = max_size
        return max_size

    def lengthOfLIS(self, nums):
        max_size = 0
        memo = [0]*len(nums)
        for i in range(len(nums)):
            size = self.LISindex(nums, i, memo)
            max_size = max(max_size, size)
        return max_size

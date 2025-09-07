'''
53. Maximum Subarray (Medium)

Given an integer array nums, find the subarray with the largest sum, and return its sum.
'''

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr = 0
        best = nums[0]
        for num in nums:
            curr += num
            best = max(best, curr)
            curr = max(curr, 0)
        return best

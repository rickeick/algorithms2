'''
213. House Robber II (Medium)

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are arranged in a circle. That means the first house is the neighbor of the last one. Meanwhile, adjacent houses have a security system connected, and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.
'''

class Solution(object):
    def find(self, nums):
        if len(nums) == 1:
            return nums[-1]
        nums[-2] = max(nums[-2], nums[-1])
        for i in range(len(nums)-3, -1, -1):
            nums[i] = max(nums[i]+nums[i+2], nums[i+1])
        return nums[0]
    
    def rob(self, nums):
        if len(nums) == 1:
            return nums[-1]
        a = self.find(nums[1:])
        b = self.find(nums[:-1])
        return max(a,b)

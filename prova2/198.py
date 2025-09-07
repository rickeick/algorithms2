'''
198. House Robber (Medium)

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.
'''

class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        memo = dict()
        def bt(index):
            if index in memo:
                return memo[index]
            elif index == n-1:
                memo[index] = nums[index]
            elif index == n-2:
                memo[index] = max(nums[index], nums[index+1])
            else:
                memo[index] = max(nums[index]+bt(index+2), bt(index+1))
            return memo[index]
        return bt(0)

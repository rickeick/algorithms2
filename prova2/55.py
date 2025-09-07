'''
55. Jump Game (Medium)

You are given an integer array nums. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position.

Return true if you can reach the last index, or false otherwise.
'''

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        max_idx = nums[0]
        for i in range(n):
            if i > max_idx:
                return False
            if max_idx >= n-1:
                return True
            max_idx = max(i+nums[i], max_idx)

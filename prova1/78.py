'''
78. Subsets (Medium)

Given an integer array nums of unique elements, return all possible subsets (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order.
'''

class Solution:
    def subsets(self, nums):
        output = []
        def bf(partial, index):
            if index == len(nums):
                output.append(partial[:])
            else:
                bf(partial, index+1)
                bf(partial+[nums[index]], index+1)
        bf(partial=[], index=0)
        return output

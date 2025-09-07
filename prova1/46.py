'''
46. Permutations (Medium)

Given an array nums of distinct integers, return all the possible permutations. You can return the answer in any order.
'''

class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        output = []
        def bt(partial: list):
            if len(partial) == len(nums):
                output.append(partial[:])
            else:
                for num in nums:
                    if num in partial: continue
                    partial.append(num)
                    bt(partial)
                    partial.pop()
        bt(partial=[])
        return output

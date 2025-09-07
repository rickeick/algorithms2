'''
75. Sort Colors (Medium)

Given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.
'''

class Solution(object):
    def sortColors(self, nums):
        l = 0
        r = len(nums)-1
        for c in range(2):
            while l < r:
                if nums[l] == c: l += 1
                elif nums[r] != c: r -= 1
                else: nums[l], nums[r] = nums[r], nums[l]
            r = len(nums)-1

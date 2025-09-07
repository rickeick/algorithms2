'''
2040. Kth Smallest Product of Two Sorted Arrays (Hard)

Given two sorted 0-indexed integer arrays nums1 and nums2 as well as an integer k, return the kth (1-based) smallest product of nums1[i] * nums2[j] where 0 <= i < nums1.length and 0 <= j < nums2.length.
'''
from bisect import bisect_left, bisect_right

class Solution:
    def kthSmallestProduct(self, nums1: list[int], nums2: list[int], k: int) -> int:
        def count_leq(x):
            count = 0
            for num in nums1:
                if num > 0: count += bisect_right(nums2, x//num)
                elif num < 0: count += len(nums2) - bisect_left(nums2, -(-x//num))
                elif x >= 0: count += len(nums2)
            return count
        values = [nums1[i]*nums2[j] for i in [-1, 0] for j in [-1, 0]]
        low, high = min(values), max(values)
        while low < high:
            mid = (low+high) // 2
            if count_leq(mid) < k:
                low = mid + 1
            else:
                high = mid
        return low

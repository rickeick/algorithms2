'''
264. Ugly Number II (Medium)

An ugly number is a positive integer whose prime factors are limited to 2, 3, and 5.

Given an integer n, return the nth ugly number.
'''
import heapq

class Solution:
    def nthUglyNumber(self, n: int) -> int:
        cur = 0
        prev = 0
        count = 0
        heap = [1]
        while count < n:
            cur = heapq.heappop(heap)
            if prev == cur: continue
            heapq.heappush(heap, cur*2)
            heapq.heappush(heap, cur*3)
            heapq.heappush(heap, cur*5)
            prev = cur
            count += 1
        return cur

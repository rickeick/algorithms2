'''
70. Climbing Stairs (Easy)

You are climbing a staircase. It takes n steps to reach the top.

Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?
'''

class Solution:
    def climbStairs(self, n: int) -> int:
        memo = [0, 1]
        for _ in range(n):
            memo.append(memo[-1] + memo[-2])
        return memo[-1]

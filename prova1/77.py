'''
77. Combinations (Medium)
Given two integers n and k, return all possible combinations of k numbers chosen from the range [1, n].

You may return the answer in any order.
'''

class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        output = []
        def bt(partial: list):
            if len(partial) == k:
                output.append(partial[:])
            else:
                init = 1 if not partial else partial[-1] + 1
                last = n - (k - len(partial)) + 1
                for num in range(init, last+1):
                    partial.append(num)
                    bt(partial)
                    partial.pop()
        bt(partial=[])
        return output

'''
2500. Delete Greatest Value in Each Row (Easy)

You are given an m x n matrix grid consisting of positive integers.

Perform the following operation until grid becomes empty:

- Delete the element with the greatest value from each row. If multiple such elements exist, delete any of them.
- n Add the maximum of deleted elements to the answer.

Note that the number of columns decreases by one after each operation.

Return the answer after performing the operations described above.
'''
import heapq

class Solution:
    def deleteGreatestValue(self, grid: list[list[int]]) -> int:
        count = 0
        m = len(grid)
        n = len(grid[0])
        for _ in range(n):
            greatest = []
            for i in range(m):
                line = [(-grid[i][j], j) for j in range(n)]
                heapq.heapify(line)
                maior, pos = line[0]
                greatest.append(-maior)
                grid[i].pop(pos)
            heapq.heapify(greatest)
            count += greatest[0]
        return count

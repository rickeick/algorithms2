'''
72. Edit Distance (Medium)

Given two strings word1 and word2, return the minimum number of operations required to convert word1 to word2.

You have the following three operations permitted on a word:
- Insert a character
- Delete a character
- Replace a character
'''

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = dict()
        def dp(i, j):
            if (i,j) in memo:
                return memo[(i,j)]
            if i < 0: return j + 1
            if j < 0: return i + 1
            if word1[i] == word2[j]:
                output = dp(i-1, j-1)
            else:
                output = 1 + min(dp(i-1,j), dp(i,j-1), dp(i-1,j-1))
            memo[(i,j)] = output
            return output
        return dp(len(word1)-1, len(word2)-1)

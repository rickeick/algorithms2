'''
1143. Longest Common Subsequence (Medium)

Given two strings text1 and text2, return the length of their longest common subsequence. If there is no common subsequence, return 0.

A subsequence of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.

- For example, "ace" is a subsequence of "abcde".

A common subsequence of two strings is a subsequence that is common to both strings.
'''

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        l1, l2 = len(text1), len(text2)
        def lcs(idx1: int, idx2: int) -> int:
            if idx1 == l1 or idx2 == l2:
                return 0
            key = (idx1, idx2)
            if key in memo:
                return memo[key]
            if text1[idx1] == text2[idx2]:
                memo[key] = 1 + lcs(idx1+1, idx2+1)
            else:
                memo[key] = max(lcs(idx1+1, idx2), lcs(idx1, idx2+1))
            return memo[key]
        return lcs(0, 0)

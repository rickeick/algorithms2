'''
684. Redundant Connection (Medium)

In this problem, a tree is an undirected graph that is connected and has no cycles.

You are given a graph that started as a tree with n nodes labeled from 1 to n, with one additional edge added. The added edge has two different vertices chosen from 1 to n, and was not an edge that already existed. The graph is represented as an array edges of length n where edges[i] = [ai, bi] indicates that there is an edge between nodes ai and bi in the graph.

Return an edge that can be removed so that the resulting graph is a tree of n nodes. If there are multiple answers, return the answer that occurs last in the input.
'''
from graph import DS

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        sets = DS(n+1)
        redundant_edge = None
        for u, v in edges:
            if sets.set(u) == sets.set(v):
                redundant_edge = [u, v]
            else:
                sets.union(u, v)
        return redundant_edge

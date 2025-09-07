'''
997. Find the Town Judge (Easy)

In a town, there are n people labeled from 1 to n. There is a rumor that one of these people is secretly the town judge.

If the town judge exists, then:
1. The town judge trusts nobody.
2. Everybody (except for the town judge) trusts the town judge.
3. There is exactly one person that satisfies properties 1 and 2.

You are given an array trust where trust[i] = [ai, bi] representing that the person labeled ai trusts the person labeled bi. If a trust relationship does not exist in trust array, then such a trust relationship does not exist.

Return the label of the town judge if the town judge exists and can be identified, or return -1 otherwise.
'''
from graph import Graph

class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        if n == 1 and not trust:
            return 1
        g = Graph(n+1)
        for a, b in trust:
            g.add_edge(a, b, 1)
        indegree = [0] * (n+1)
        outdegree = [0] * (n+1)
        for u in range(1, n+1):
            for v, _ in g.adj[u]:
                outdegree[u] += 1
                indegree[v] += 1
        for person in range(1, n+1):
            if outdegree[person] == 0 and indegree[person] == n-1:
                return person
        return -1

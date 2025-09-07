'''
743. Network Delay Time (Medium)

You are given a network of n nodes, labeled from 1 to n. You are also given times, a list of travel times as directed edges times[i] = (ui, vi, wi), where ui is the source node, vi is the target node, and wi is the time it takes for a signal to travel from source to target.

We will send a signal from a given node k. Return the minimum time it takes for all the n nodes to receive the signal. If it is impossible for all the n nodes to receive the signal, return -1.
'''
import heapq

class Graph:
    def __init__(self, V):
        self.V, self.E = V, 0
        self.adj = [[] for _ in range(V)]

    def add_edge(self, u, v, w=1):
        self.adj[u].append((v,w))
        self.E += 1

    def Dijkstra(self, source: int):
        distances = [float("inf")] * self.V
        visited = [False] * self.V
        parents = [None] * self.V
        distances[source] = 0
        heap = [(0, source)]
        while heap:
            cost, u = heapq.heappop(heap)
            if visited[u]: continue
            visited[u] = True
            for neighbor, weight in self.adj[u]:
                if cost + weight < distances[neighbor]:
                    parents[neighbor] = u
                    distances[neighbor] = cost + weight
                    heapq.heappush(heap, (distances[neighbor], neighbor))
        return distances, parents

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        g = Graph(n+1)
        for u, v, w in times:
            g.add_edge(u, v, w)
        distances, _ = g.Dijkstra(k)
        max_dist = max(distances[1:])
        return -1 if max_dist == float("inf") else int(max_dist)

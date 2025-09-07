import heapq

class DS: # DisjointSets
    def __init__(self, size):
        self.ds = list(range(size))

    def set(self, e):
        if self.ds[e] != e:
            self.ds[e] = self.set(self.ds[e])
        return self.ds[e]

    def union(self, e1, e2):
        self.ds[self.set(e1)] = self.set(e2)


class Graph:
    def __init__(self, V):
        self.V, self.E = V, 0
        self.adj = [[] for _ in range(V)]

    def add_edge(self, u, v, w=1):
        self.adj[u].append((v,w))
        self.E += 1

    def DFS(self, node, visited=None):
        if not visited: visited = set()
        if node not in visited:
            visited.add(node)
            for neigh,_ in self.adj[node]:
                self.DFS(neigh, visited)

    def Dijkstra(self, source):
        d = [float("inf")] * self.V
        min_heap = [(0, source)]
        d[source] = 0
        while min_heap:
            cost, working_node = heapq.heappop(min_heap)
            if cost > d[working_node]: continue
            for neigh, weight in self.adj[working_node]:
                if d[working_node] + weight < d[neigh]:
                    d[neigh] = d[working_node] + weight
                    heapq.heappush(min_heap, (d[neigh], neigh))
        return d

    def Kruskal(self):
        edges = []
        mst_sum = 0
        colors = DS(self.V)
        for u in range(self.V):
            for v, w in self.adj[u]:
                edges.append((w, u, v))
        edges.sort()
        for w, u, v in edges:
            if colors.set(u) != colors.set(v):
                colors.union(u, v)
                mst_sum += w
        return mst_sum
    
    def Prim(self, start):
        if self.V <= 1: return 0
        visited = [False] * self.V
        visited[start] = True
        visited_count = 1
        total_cost = 0
        heap = []
        for v, w in self.adj[start]:
            heapq.heappush(heap, (w, v))
        while visited_count < self.V:
            w, v = heapq.heappop(heap)
            if visited[v]:
                continue
            visited[v] = True
            visited_count += 1
            total_cost += w
            for nv, nw in self.adj[v]:
                if not visited[nv]:
                    heapq.heappush(heap, (nw, nv))
        return total_cost

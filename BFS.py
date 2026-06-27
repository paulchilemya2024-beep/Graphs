# BFS explores level by level and is Used in:
# Shortest path in unweighted graphs
# Course Schedule (Kahn’s Algorithm)
from collections import deque, defaultdict

class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = defaultdict(list)
    def add_edge(self, u, v, directed=False):
        self.adj[u].append(v)
        if not directed:
            self.adj[v].append(u)


def bfs(start, graph):
    q = deque([start])
    visited = set([start])
    order = [start]

    while q:
        node = q.popleft()

        for neighbour in graph.adj[node]:
            if neighbour not in visited:
                order.append(neighbour)
                visited.add(neighbour)
                q.append(neighbour)
    return order


g = Graph(5)
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
g.add_edge(2, 4)

visited = set()
print(bfs(0, g))




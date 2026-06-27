# Recursive
# DFS = go deep first
# DFS explores as far as possible before backtracking.
from typing import List 
from collections import  deque, defaultdict

class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = defaultdict(list)
    def add_edge(self, u, v, directed=False):
        self.adj[u].append(v)
        if not directed:
            self.adj[v].append(u)

def dfsrecursive(graph, node, visited,order):
    
    if node in visited:
        return 
    visited.add(node)
    order.append(node)

    for x in graph.adj[node]:
        dfsrecursive(graph, x, visited,order)
   


# Iterative
def dfsIterative(graph,start):
    stack = [start]
    visited =set()
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)

        for x in graph.adj[node]:
            stack.append(x)

    return visited

g = Graph(5)
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
g.add_edge(2, 4)

visited = set()
order =[]
dfsrecursive(g, 0, visited,order)
print("DFS Recursive:", order)
# print("DFS Iterative:", dfsIterative(g, 0))





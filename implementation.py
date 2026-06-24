from collections import defaultdict

# Undirected graph

def build_undirected_graph(edges):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return graph


edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
graph = build_undirected_graph(edges)

# print(graph[0])
# print(graph)

# Directed graph
# Directed: edges have direction (A → B)

def buildDirectedGraph(edges):
    graph = defaultdict(list)

    for u,v in edges:
        graph[u].append(v)
    return graph

print(buildDirectedGraph(edges))

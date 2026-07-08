# Dijkstra's Algorithm
# Implement Dijkstra's shortest path algorithm.

# Given a weighted, directed graph, and a starting vertex, return the shortest distance 
# from the starting vertex to every vertex in the graph.

# Input:
# n - the number of vertices in the graph, where (2 <= n <= 100). Each vertex is labeled from
# 0 to n - 1.
# edges - a list of tuples, each representing a directed edge in the form (u, v, w),
# where u is the source vertex, v is the destination vertex, and w is the weight of the edge,
# where (1 <= w <= 10).
# src - the source vertex from which to start the algorithm, where (0 <= src < n).



import heapq
from typing import List, Dict

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int]:
        adj = {i:[] for i in range(n)}
        for u,v,w in edges:
            adj[u].append([v,w])

        distance = {i:float('inf') for i in range(n)}
        distance[src] = 0
        visited = set()

        minHeap =[[0,src]]

        while minHeap:
            w1,n1 = heapq.heappop(minHeap)
            if n1 in visited:
                continue
            distance[n1] = w1
            visited.add(n1)

            for n2, w2 in adj[n1]:
                if n2 not in visited:
                    heapq.heappush(minHeap,[w1+w2,n2])
        for i in range(n):
            if distance[i] == float('inf'):
                distance[i] = -1
       

        return distance





n1=4
edges1=[
    [0,1,2],
    [0,2,5],
    [1,2,1],
    [1,3,3],
    [2,3,1]
]   
src1 = 0    
  
     
    
    
n2 = 6
edges2= [
    [0,1,4],
    [0,2,2],
    [2,1,1],
    [1,3,5],
    [2,3,8],
    [3,4,2],
    [4,5,3]
]
src2=0

print(Solution().shortestPath(n1,edges1,src1))
print(Solution().shortestPath(n2,edges2,src2))


# BIG O NOTATION
# TIME COMPLEXITY
# 𝑂(𝐸log⁡𝑉+𝑉log⁡𝑉)=𝑂((𝑉+𝐸)log⁡𝑉)
# SPACE COMPLEXITY
# 𝑂(𝑉+𝐸)





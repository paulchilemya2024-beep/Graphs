# LeetCode 133: Clone Graph
# You are given a reference to a node in a connected, undirected graph.
# Each node has:
# val → integer
# neighbors → list of adjacent nodes
# Your job:
# Return a deep copy of the entire graph — meaning every node and every edge must
#  be duplicated, with no shared references.

class Node:
    def __init__(self, value=0,neighbours= None):
        self.value = value
        self.neighbours = neighbours if neighbours is not None else []

class Solution:
    def cloneGraph(self, node:Node) ->Node:
        oldToNew = {}

        def dfs(node):
            if node in oldToNew:
                return oldToNew[node]
            copy =Node(node.value)
            oldToNew[node] = copy

            for nei in node.neighbours:
                copy.neighbours.append(dfs(nei))
            return copy
        return dfs(node) if node else None
    
# Iterative Solution avoids :
# *recursion depth limits
# *Good for very large graphs

# BFS Solution (Iterative)

from collections import deque

class SolutionBFS:
    def cloneGraph(self, node:Node)->Node:
        if not node:
            return None
        
        q = deque([node])
        oldToNew = {node:Node(node.value)}

        while q:
            current = q.popleft()
            for nei in current.neighbours:
                if nei not in oldToNew:
                    oldToNew[nei] =Node(nei.value)
                    q.append(nei)
                oldToNew[current].neighbours.append(oldToNew[nei])
        return oldToNew[node]
        
# Let:
# 𝑉 = number of nodes
# 𝐸= number of edges

# Time Complexity: O(V + E)
# Space Complexity: O(V)



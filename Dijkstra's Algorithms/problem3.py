# LeetCode 743 — Network Delay Time.
# You’re given a directed weighted graph.
# You must compute how long it takes for a signal to reach every node, starting from node k.
# You have:
# times: list of edges → [u, v, w]  
# meaning: from node u to node v takes w time
# n: number of nodes k: starting node\
from collections import defaultdict
import heapq
from typing import List
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        edges = defaultdict(list)
        for u,v,w in times:
            edges[u].append((v,w))
            
        minHeap = [(0,k)]
        visit = set()
        t=0

        while minHeap:
            w1,n1 = heapq.heappop(minHeap)
            if n1 in visit:
                return
            visit.add(n1)
            t = max(t,w1)
            for n2,w2 in edges[n1]:
                if n2 not in visit:
                    heapq.heappush(minHeap,(w1+w2,n2))
        return t if len(visit) ==n else -1
            
times = [[1,2,1]]
n = 2
k = 1
print(Solution().networkDelayTime(times,n,k))


# Time Complexity: O(E log n)
# This is the standard complexity for Dijkstra with a min‑heap.
# Space Complexity: O(n + E)
# Because you store:
# adjacency list → O(E)
# distance dictionary → O(n)
# You are given a 0-indexed 2D matrix grid of size n x n, where (r, c) represents:
# A cell containing a thief if grid[r][c] = 1
# An empty cell if grid[r][c] = 0
# You are initially positioned at cell (0, 0). In one move, you can move to any
# adjacent cell in the grid, including cells containing thieves.
# The safeness factor of a path on the grid is defined as the minimum manhattan
# distance from any cell in the path to any thief in the grid.
# Return the maximum safeness factor of all paths leading to cell (n - 1, n - 1).
# An adjacent cell of cell (r, c), is one of the cells (r, c + 1), (r, c - 1), (r + 1, c)
# and (r - 1, c) if it exists.
# The Manhattan distance between two cells (a, b) and (x, y) is equal to
# |a - x| + |b - y|, where |val| denotes the absolute value of val.

import heapq
from collections import deque
from typing import List


class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        N = len(grid)

        def in_bounds(r,c):
            return min(r,c) >=0 and max(r,c) <N

        def precompute():
            q = deque()
            min_dist = {}
            for r in range(N):
                for c in range(N):
                    if grid[r][c]:
                        q.append([r,c,0])
                        min_dist[(r,c)] = 0
            while q:
                r,c,dist = q.popleft()
                neighbor = [[r+1,c],[r-1,c],[r,c+1],[r,c-1]]

                for r2, c2 in neighbor:
                    if in_bounds(r2,c2) and  (r2,c2) not in min_dist:
                        min_dist[(r2,c2)] = dist +1
                        q.append([r2,c2,dist+1])
            return min_dist

        min_dist = precompute() 
        maxHeap = [(-min_dist[(0,0)],0,0)]
        visit = set()
        visit.add((0,0))
        while maxHeap:
            dist, r, c = heapq.heappop(maxHeap)
            dist = -dist
            if (r,c) == (N-1,N-1):
                return dist
            neighbor = [[r+1,c],[r-1,c],[r,c+1],[r,c-1]]

            for r2,c2 in neighbor:
                if in_bounds(r2,c2) and (r2,c2) not in visit:
                    visit.add((r2,c2))
                    dist2 = min(dist, min_dist[(r2,c2)])
                    heapq.heappush(maxHeap,(-dist2,r2,c2))

                    
                                
            
grid =[[1,0,0],[0,0,0],[0,0,1]]
grid2 = [[0,0,1,0,0],[0,0,0,0,0],[1,0,0,1,1],[0,0,0,0,1],[0,1,1,0,0]]
grid3 = [[0,0,1],[0,0,0],[0,0,0]]
solution = Solution()
print(solution.maximumSafenessFactor(grid))
print(solution.maximumSafenessFactor(grid2))
print(solution.maximumSafenessFactor(grid3))

 
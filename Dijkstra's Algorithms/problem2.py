# You are given an n x n integer matrix grid where each value grid[i][j]
# represents the elevation at that point (i, j).
# It starts raining, and water gradually rises over time. At time t, the water level
# is t, meaning any cell with elevation less than equal to t is submerged or reachable.
# You can swim from a square to another 4-directionally adjacent square if and only 
# if the elevation of both squares individually are at most t. You can swim infinite
#  distances in zero time. Of course, you must stay within the boundaries of the grid 
#  during your swim.
# Return the minimum time until you can reach the bottom right square (n - 1, n - 1) if
# you start at the top left square (0, 0).
import heapq
from typing import List
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        N = len(grid)
        visit = set()
        minHeap = [[grid[0][0],0,0]]
        directions =[[0,1],[0,-1],[1,0],[-1,0]]
        visit.add((0,0))
        while minHeap:
            t, r, c = heapq.heappop(minHeap)
           
            if r == N-1 and c==N-1:
                return t

            for dr, dc in directions:
                neiBR, neiBC = r+dr, c+dc 
                if (neiBR>=N or neiBC>=N or (neiBR,neiBC) in visit or neiBR<0 or neiBC<0 ):
                    continue
                visit.add((neiBR,neiBC))
                heapq.heappush(minHeap, [max(t, grid[neiBR][neiBC]),neiBR, neiBC])

test =[
  [0, 2, 1],
  [1, 3, 2],
  [4, 6, 5]
]

print(Solution().swimInWater(test))

grid = [
  [7,8,9],
  [6,5,4],
  [3,2,1]
]
# Expected: 7

print(Solution().swimInWater(grid))








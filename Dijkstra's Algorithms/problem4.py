# You are a hiker preparing for an upcoming hike. You are given heights, a 2D array of 
# size rows x columns, where heights[row][col] represents the height of cell (row, col).
# You are situated in the top-left cell, (0, 0), and you hope to travel to the bottom-right 
# cell, (rows-1, columns-1) (i.e., 0-indexed). You can move up, down, left, or right, and you
# wish to find a route that requires the minimum effort.
# A route's effort is the maximum absolute difference in heights between two
# consecutive cells of the route.
# Return the minimum effort required to travel from the top-left cell to the 
# bottom-right cell.
from typing import List
from collections import deque
import heapq
class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])

        minHeap = [(0,0,0)]  #cost, row, col
        visit = set()
        directions = [(0,1),(1,0),(-1,0),(0,-1)] # for adjacent cells/positions

        while minHeap:
            effort, r, c = heapq.heappop(minHeap)

            if (r,c) in visit:
                continue
            visit.add((r,c))

            if r ==rows-1 and c ==cols-1:
                return effort
            
            for dr, dc in directions:
                nr = dr+r
                nc = dc+c

                if (
                    0<=nr<rows and 0<=nc<cols
                    and (nr, nc) not in visit):

                    edge =  abs(heights[r][c]-heights[nr][nc])

                    heapq.heappush(minHeap,(max(effort,edge),nr,nc))
                    
heights = [[1,2,2],[3,8,2],[5,3,5]]
print(Solution().minimumEffortPath(heights))  # Output: 2




        
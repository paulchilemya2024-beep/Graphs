# LeetCode 200: Number of Islands

# The grid is a map of land ('1') and water ('0').
# You count how many connected land masses exist, where connected means up, down, left, right.
from typing import List
from collections import deque

# BFS SOLUTION

class Solution:
    def numOfIslands(self, grid:List[List[str]])->int:

        if not grid:
           return 0

        rows, columns = len(grid), len(grid[0])

        visit = set()

        islands = 0

        def bfs(r, c):
            visit.add((r,c))
            q = deque()
            q.append((r,c))
            while q:

                row, column = q.popleft()
                movements = [[1,0],[-1,0],[0,1],[0,-1]]

                for r, c in movements:
                    ro = r+row
                    co = c + column

                    if (ro in range(rows) and
                        co in range(columns) and grid[ro][co]
                        =="1" and (ro,co) not in visit):
                        q.append((ro,co))
                        visit.add((ro,co))



        for r in range(rows):
            for c in range(columns):
                if grid[r][c] =="1" and (r,c) not in visit:
                    bfs(r,c)
                    islands += 1
        return islands
            
SAMPLE =[
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
SOLUTION1 = Solution().numOfIslands(SAMPLE)
print(F"The solution to the binary search option is: {SOLUTION1}")

# Time: 
# 𝑂(𝑚⋅𝑛)
#  — every cell visited once.
# Space:
# DFS recursion: 𝑂(𝑚⋅𝑛) worst case
# BFS queue: same worst case

# DEPTH FOR SEARCH SOLUTION

class Solution2:
    def IslandsCount(self, grid:List[List[str]]):
        if not grid:
            return 0
        
        rows, columns = len(grid), len(grid[0])

        count = 0

        def dfs(r, c):
            if r<0 or r>=rows or c<0 or c>=columns or grid[r][c]=="0":
                return
            grid[r][c]="0" #mark as visited
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

        for r in range(rows):
            for c in range(columns):
                if grid[r][c] =="1":
                    count +=1
                    dfs(r,c)
        return count
    
SOLUTION2 = Solution2().IslandsCount(SAMPLE)
print(f"The solution for the recursive dfs is: {SOLUTION2}")





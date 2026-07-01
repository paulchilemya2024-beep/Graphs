# LeetCode 417 — Pacific Atlantic Water Flow
# You’re given a grid of heights. Water can flow from a cell to its neighbors
# only if the neighbor’s height is lower or equal.
# You must find all cells from which water can reach BOTH the Pacific
# Ocean and the Atlantic Ocean.
# The grid touches:
# Pacific Ocean on the top row and left column
# Atlantic Ocean on the bottom row and right column

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights:
            return []
        pacific,atlantic = set(), set()
        rows, columns = len(heights), len(heights[0])

        def dfs(r,c,visit,prev):
            if r<0 or c<0 or r>=rows or c>=columns or heights[r][c] <prev or (r,c) in visit:
                return
            visit.add((r,c))
            dfs(r+1,c,visit,heights[r][c])
            dfs(r-1,c,visit,heights[r][c])
            dfs(r,c+1,visit,heights[r][c])
            dfs(r,c-1,visit,heights[r][c])
        
        for c in range(columns):
            dfs(0, c,pacific, heights[0][c])
            dfs(rows-1, c, atlantic, heights[rows-1][c])
        for r in range(rows):
            dfs(r,0,pacific,heights[r][0])
            dfs(r,columns-1,atlantic,heights[r][columns-1])
        result =[]
        for r in range(rows):
            for c in range(columns):
                if (r,c) in pacific and (r,c) in atlantic:
                    result.append([r,c])
        return result
# OTHER VERSION OF SOLUTION
    
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights:
            return []
        pacific, atlantic = set(), set()
        rows, cols = len(heights), len(heights[0])

        def dfs(r, c, visit):
            visit.add((r,c))
            directions = [(0,1),(0,-1),(1,0),(-1,0)]

            for dr,dc in directions:
                nr, nc = dr +r, dc + c
                if (0 <=nr<rows and 0<=nc< cols and (nr,nc) not in visit and heights[nr][nc] >=heights[r][c]):
                    dfs(nr,nc,visit)
                
        for c in range(cols):
            dfs(0,c,pacific)
        for r in range(rows):
            dfs(r,0,pacific)
        
        for c in range(cols):
            dfs(rows-1,c,atlantic)
        for r in range(rows):
            dfs(r, cols-1,atlantic)
        result = list(pacific & atlantic)
        return result



# Time Complexity and Space Complexity  O(m · n)
# Where m = number of rows
# n = number of columns
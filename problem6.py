# # LeetCode 286 — Walls and Gates  
# You are given a 2D grid with three types of values:
# -1  → wall (cannot pass)
#  0  → gate
# INF → empty room (represented as 2^31 - 1)
# Fill each empty room with the distance to its nearest gate.
# If a room cannot reach any gate, leave it as INF.

from collections import deque
from typing import List

class Solution:
    def wallsAndGates(self, rooms:List[List[int]])-> List[List[int]]:
        ROWS,COLS = len(rooms),len(rooms[0])
        visited = set()
        q = deque()

        def addRoom(r,c):
            if r<0 or r==ROWS or c==COLS or c<0 or (r,c) in visited or rooms[r][c] ==-1:
               return
            visited.add((r,c))
            q.append([r,c])
                


        for r in range(ROWS):
            for c in range(COLS):
                if rooms[r][c] ==0:
                    visited.add((r,c))
                    q.append([r,c])
        
        distance = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                rooms[r][c] =distance
                addRoom(r+1,c)
                addRoom(r-1,c)
                addRoom(r,c+1)
                addRoom(r,c-1)
            distance+=1
        return rooms

# TIME COMPLEXITY
# O(mn)
# SPACE COMPLEXITY
# O(mn)

grid = [
        [2147483647, -1, 0, 2147483647],
        [2147483647, 2147483647, 2147483647, -1],
        [2147483647, -1, 2147483647, -1],
        [0, -1, 2147483647, 2147483647]
    ]

print(Solution().wallsAndGates(grid))
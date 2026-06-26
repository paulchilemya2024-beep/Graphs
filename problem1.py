#  LeetCode 207 — Course Schedule
# You must determine if you can finish all courses by checking if the directed
# graph has a cycle.
# If there’s a cycle → impossible.
# If no cycle → possible.

# This is a Directed Acyclic Graph (DAG) problem.
from typing import List
class Solution:
    def canFinish(self, NumberOfCourses:int, prerequisites:List[List[int]]) ->bool:
        #Map each course to prerequisite 
        preMap = {i:[] for i in range(NumberOfCourses)}
        #Build an Adjacency List
        for course, pre in prerequisites:
            preMap[course].append(pre)
        visitedNode =[0]*NumberOfCourses
        # 0= unvisited 1=visiting 2=visited

        def dfs(node):
            if visitedNode[node] == 1:
                return False
            if visitedNode[node] ==2:
                return True
            visitedNode[node]=1

            for child in preMap[node]:
                if not dfs(child):
                    return False
            
            visitedNode[node]=2
            return True
        for course in range(NumberOfCourses):
            if not dfs(course):
                return False
        return True
    
numberofcourse=2
pre=[[1,0],[0,1]]
solution = Solution().canFinish(numberofcourse, pre)
print(solution)

Number = 4
pre = [[1,0],[2,1],[3,2]]

solution2= Solution().canFinish(Number, pre)
print(solution2)

# Time: O(V + E)

# Space: O(V + E) (graph + recursion stack)


        
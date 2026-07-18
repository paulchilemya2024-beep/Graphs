# LeetCode 210 — Course Schedule II.

# In Course Schedule I (LC207), you only needed to answer:
# “Can I finish all courses?”
# In Course Schedule II, you must return the actual order in which you can finish them.
# If no valid order exists (cycle) → return [].
# This is a topological sort problem.
from typing import List

class Solution:
    def findOrder(self, numberOfCourses:int, prerequisites:List[List[int]]) -> List[int]:
        preReq = {c:[] for c in range(numberOfCourses)}

        for course, pre in prerequisites:
            preReq[course].append(pre)
        
        result = []
        visit, cycle = set(), set()

        def dfs(course):
            if course in cycle:
                # This means we revisited a node that is still being explored 
                return False
            if course in visit:
                # Already processed earlier → no need to redo work.
                return True
            cycle.add(course)
            for pre in preReq[course]:
                if dfs(pre) == False:
                    return False
            cycle.remove(course)
            visit.add(course)
            result.append(course)
            return True
        for c in range(numberOfCourses):
            if dfs(c) == False:
                return []
        return result    
            

solution1 = Solution().findOrder(4, [[1,0],[2,0],[3,1],[3,2]])
print(solution1)

solution2 = Solution().findOrder(2, [[0,1],[1,0]])
print(solution2)

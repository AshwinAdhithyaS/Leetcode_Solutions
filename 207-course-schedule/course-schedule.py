class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        pmp={x:[] for x in range(numCourses)}
        for crs,pre in prerequisites:
            pmp[crs].append(pre)
        def dfs(crs):
            if crs in visit:
                return False
            if pmp[crs]==[]:
                return True
            visit.add(crs)
            for pre in pmp[crs]:
                if not dfs(pre):
                    return False
            visit.remove(crs)
            pmp[crs]=[]
            return True

        visit=set()
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True

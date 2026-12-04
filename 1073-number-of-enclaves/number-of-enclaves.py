class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        row,col=len(grid),len(grid[0])
        def dfs(r,c):
            if (r<0 or c<0 or r==row or c==col or not grid[r][c] or (r,c) in visit):
                return 0
            visit.add((r,c))
            res=1
            dir=[[1,0],[-1,0],[0,1],[0,-1]]
            for dr,dc in dir:
                res+=dfs(r+dr,c+dc)
            return res
        land=0
        border=0
        visit=set()
        for r in range(row):
            for c in range(col):
                land+=grid[r][c]
                if (grid[r][c]  and (r,c) not in visit and (c in [0,col-1] or r in [0,row-1])):
                    border+=dfs(r,c)
        return land-border
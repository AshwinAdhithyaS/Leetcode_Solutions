class Solution:
    def minSideJumps(self, obstacles: list[int]) -> int:
        inf=float('inf')
        dp=[1,0,1]
        for i in range(1,len(obstacles)):
            ob=obstacles[i]
            if ob:
                dp[ob-1]=inf
            best=min(dp)
            for l in range(3):
                if l!=ob-1:
                    dp[l]=min(dp[l],best+1)
        return min(dp)
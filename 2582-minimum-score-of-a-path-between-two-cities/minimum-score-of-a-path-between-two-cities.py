class Solution:
    def minScore(self, n: int, roads: list[list[int]]) -> int:
        adj=defaultdict(list)
        for src,dst,dis in roads:
            adj[src].append((dst,dis))
            adj[dst].append((src,dis))
        def dfs(i):
            if i in visit:
                return
            visit.add(i)
            nonlocal res
            for nei, dis in adj[i]:
                res=min(res,dis)
                dfs(nei)
        res=float('inf')
        visit=set()
        dfs(1)
        return res
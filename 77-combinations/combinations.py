class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        sol=[]
        def combin(st,path):
            if len(path)==k:
                sol.append(path[:])
                return 
            for i in range(st,n+1):
                path.append(i)
                combin(i+1,path)
                path.pop()
        combin(1,[])
        return sol
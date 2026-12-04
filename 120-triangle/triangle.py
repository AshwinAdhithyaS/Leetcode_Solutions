class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        best=triangle[0][:]
        for row in range(1,len(triangle)):
            new=[]
            for col in range(len(triangle[row])):
                if col==0:
                    rea=best[0]
                elif col==len(triangle[row])-1:
                    rea=best[col-1]
                else:
                    rea=min(best[col-1],best[col])
                new.append(rea+triangle[row][col])
            best=new
        return min(best)
        
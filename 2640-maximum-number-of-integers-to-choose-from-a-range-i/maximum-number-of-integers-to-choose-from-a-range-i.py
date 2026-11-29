class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        arr=[False]*10001
        for i in banned:
            arr[i]=True

        c=0
        summ=0
        for x in range(1,n+1):
            if not arr[x]:
                if (summ+x)<=maxSum:
                    summ+=x
                    c+=1
                else:
                    break
        return c
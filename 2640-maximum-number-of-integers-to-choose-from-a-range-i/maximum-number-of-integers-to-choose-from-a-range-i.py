class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        count=0
        summ=0
        for i in range(1,n+1):
            if i not in banned:
                if (summ+i) > maxSum:
                    break
                summ+=i
                count+=1
        if summ <= maxSum:
            return count
        return 0
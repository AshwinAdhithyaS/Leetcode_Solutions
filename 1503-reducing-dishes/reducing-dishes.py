class Solution:
    def maxSatisfaction(self, satisfaction: list[int]) -> int:
        prod=[]
        satisfaction.sort(reverse=True)
        summ=0
        for k,i in enumerate(satisfaction):
            summ+=i
            prod.append(i)
            if summ < 0:
                summ-=1
                prod=prod[:-1]
                break
        n=len(prod)
        summ=0
        for i in prod:
            summ+=i*n
            n-=1
        return summ
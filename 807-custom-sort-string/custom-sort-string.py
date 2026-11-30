class Solution:
    def customSortString(self, order: str, s: str) -> str:
        res=''
        for i in s:
            if i in order:
                res+='-'
            else:
                res+=i
        counts=Counter(s)
        for i in order:
            while counts[i]>=1:
                res=res.replace('-',i,1)
                counts[i]-=1
        return res
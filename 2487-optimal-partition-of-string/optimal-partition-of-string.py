class Solution:
    def partitionString(self, s: str) -> int:
        count=0
        con=set()
        n=len(s)
        for i in range(n):
            if s[i] in con:
                count+=1
                con.clear()
            con.add(s[i])
        return count+1
class Solution:
    def replaceDigits(self, s: str) -> str:
        lis=[]
        for i in range(len(s)):
            if i%2!=0:
                char=chr(ord(s[i-1])+int(s[i]))
                lis.append(char)
            else:
                lis.append(s[i])
        return ''.join(lis)
            
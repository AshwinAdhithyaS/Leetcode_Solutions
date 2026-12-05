class Solution:
    def resultingString(self, s: str) -> str:
        def checker(a,b):
            d=(ord(a)-ord(b))%26
            return d==1 or d==25
        stack=[]
        for i in range(len(s)):
            if stack:
                top=stack.pop()
                if not checker(top,s[i]):
                    stack.append(top)
                    stack.append(s[i])
            else:
                stack.append(s[i])
        return ''.join(stack)
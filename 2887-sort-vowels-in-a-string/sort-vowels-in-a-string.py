class Solution:
    def sortVowels(self, s: str) -> str:
        stri=''
        vow=''
        for i in s:
            if i.lower() in 'aeiou':
                vow+=i
                stri+='-'
            else:
                stri+=i
        sol=''
        vow=sorted(vow)
        for k in stri:
            if k =='-':
                sol+=vow[0]
                vow.pop(0)
            else:
                sol+=k
        return sol
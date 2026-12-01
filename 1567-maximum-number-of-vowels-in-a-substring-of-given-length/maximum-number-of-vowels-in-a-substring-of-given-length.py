class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        coun=0
        vowels='aeiou'
        for i in range(k):
            if s[i] in vowels:
                coun+=1
        ma=coun
        for j in range(k,len(s)):
            if s[j] in vowels:
                coun+=1
            if s[j-k] in vowels:
                coun-=1
            ma=max(ma,coun)
        return ma
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        fir=0
        las=(n-1)
        les=float('inf')
        while fir <= las:
            if s[fir]==s[las]:
                les=min(les,fir)
            fir+=1
            las-=1
        if les==float('inf'):
            return -1
        return les


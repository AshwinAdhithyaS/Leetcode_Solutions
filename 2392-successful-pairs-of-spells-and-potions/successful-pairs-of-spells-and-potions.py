class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        sol=[]
        n=len(potions)
        for s in spells:
            l,r=0,n-1
            idx=n
            while l <= r:
                mid=(l+r)//2
                if potions[mid]*s >= success:
                    r=mid-1
                    idx=mid
                else:
                    l=mid+1
            sol.append(n-idx)
        return sol
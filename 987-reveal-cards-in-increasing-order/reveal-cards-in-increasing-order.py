class Solution:
    def deckRevealedIncreasing(self, deck: list[int]) -> list[int]:
        mini=sorted(deck,reverse=True)
        sol=[]
        n=len(deck)
        indi=[x for x in range(n)]
        while indi:
            sol.append(indi.pop(0))
            if indi:
                indi.append(indi.pop(0))
        res=[0]*n
        for i in sol:
            res[i]=mini.pop()
        return res
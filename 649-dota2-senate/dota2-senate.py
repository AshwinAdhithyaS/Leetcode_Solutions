class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        radi,dire=[],[]
        n=len(senate)
        for i,ch in enumerate(senate):
            if ch=='R':
                radi.append(i)
            else:
                dire.append(i)
        while radi and dire:
            r=radi.pop(0)
            d=dire.pop(0)
            if r < d:
                radi.append(r+n)
            else:
                dire.append(d+n)
        return "Radiant" if radi else "Dire"

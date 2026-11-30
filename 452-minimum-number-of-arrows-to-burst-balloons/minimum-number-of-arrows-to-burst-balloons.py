class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x:x[0])
        arrow=1
        end=points[0][1]
        for bal in points[1:]:
            if bal[0] > end:
                arrow+=1
                end=bal[1]
            else:
                end=min(end,bal[1])
        return arrow
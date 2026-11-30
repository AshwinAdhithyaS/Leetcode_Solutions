class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        lis1=set()
        lis2=set()
        for i in nums1:
            if i not in nums2:
                lis1.add(i)

        for j in nums2:
            if j not in nums1:
                lis2.add(j)
        return [list(lis1),list(lis2)]
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        res=0
        prev=0
        tot=sum(nums)
        best=float('inf')
        for i,x in enumerate(nums):
            prev+=x
            left=prev//(i+1)
            right=(tot-prev)//(n-i-1) if i < n-1 else 0
            diff=abs(left-right)
            if diff < best:
                best=diff
                res=i
        return res
class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            nums[i]=abs(nums[i])
        nums=sorted(nums)
        n=len(nums)
        summ=0
        mid=(0+n)//2
        for i in range(mid):
            summ-=nums[i]**2
        for j in range(mid,n):
            summ+=nums[j]**2
        return summ
class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        res,count=0,0
        for num in nums:
            if num==0:
                count+=1
                res+=count
            else:
                count=0
        return res
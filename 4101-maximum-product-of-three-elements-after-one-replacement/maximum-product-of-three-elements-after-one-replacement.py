class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        dup_nums=[abs(x) for x in nums]
        prod=1
        dup_nums.sort()
        prod*=dup_nums[-1]
        prod*=dup_nums[-2]
        return max(prod*(-10**5),prod*(10**5))
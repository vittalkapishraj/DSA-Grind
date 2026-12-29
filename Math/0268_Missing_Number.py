class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        sum=n*(n+1)//2
        sumn=0
        for i in range(n):
            sumn+=nums[i]
        return sum-sumn

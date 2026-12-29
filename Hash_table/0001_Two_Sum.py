class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
     n = len(nums)
     for i in range(n):
         y= target-nums[i]
         for j in range(i+1,n):
          if y==nums[j]:
           return [i,j]

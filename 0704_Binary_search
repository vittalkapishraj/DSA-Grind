class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n=len(nums)
        h=n-1
        l=0
        while l<=h:
            mid=(l+h)//2
            if target>nums[mid]:
                l=mid+1
            elif target<nums[mid]:
                h=mid-1
            else:
                return mid
        return -1    

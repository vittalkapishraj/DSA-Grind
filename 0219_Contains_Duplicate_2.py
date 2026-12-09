class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        combo={}
        for index,num in enumerate(nums):
            if num in combo and index-combo[num]<=k:
                return True
            combo[num]=index
        return False

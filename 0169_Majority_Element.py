from collections import Counter
import statistics
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        valmax=max(Counter(nums).values())
        if valmax>len(nums)/2:
            return statistics.mode(nums)
        

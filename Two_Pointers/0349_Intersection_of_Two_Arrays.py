class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1s=set(nums1)
        nums2s=set(nums2)
        return list(nums1s.intersection(nums2s))

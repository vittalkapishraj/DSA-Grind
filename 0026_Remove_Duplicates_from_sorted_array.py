class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k=len(nums)
        nums[:]=set(nums)
        nums[:]=sorted(list(nums))
        l=k-len(nums)
        for i in range(l):
            nums.append(0)
        return k-l

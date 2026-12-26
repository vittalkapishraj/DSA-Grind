class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n1=len(nums1)
        n2=len(nums2)
        stack=[10**5]
        map={}
        for i in range(n2):
            while stack[-1]<nums2[i]:
                map[stack[-1]]=nums2[i]
                stack.pop()
            stack.append(nums2[i])
        for num in stack:
            map[num]=-1
        for i in range(n1):
            nums1[i]=map[nums1[i]]
        return nums1

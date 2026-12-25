class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        n=len(nums)
        h_map={}
        m_sum,c_sum=0,0
        for i in range(n):
            h_map[nums[i]]=h_map.get(nums[i],0)+1
            c_sum+=nums[i]
            if i>=k:
                h_map[nums[i-k]]-=1
                c_sum-=nums[i-k]
                if h_map[nums[i-k]]==0:
                    del h_map[nums[i-k]]
            if i>=k-1 and len(h_map)==k:
                if c_sum>m_sum:
                    m_sum=c_sum
        return m_sum

class Solution: 
    def singleNumber(self, nums: list[int]) -> int:
        hash_map={}
        for i in nums:
            hash_map[i]=hash_map.get(i,0)+1
        return next(k for k,v in hash_map.items() if v==1)

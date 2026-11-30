class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l=sorted(s.lower())
        k=sorted(t.lower())
        return l==k

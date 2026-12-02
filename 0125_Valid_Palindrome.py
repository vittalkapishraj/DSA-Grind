class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        for char in s:
            if not (96<ord(char)<123 or 47<ord(char)<58):
                s=s.replace(char,"")
        return s==s[::-1]

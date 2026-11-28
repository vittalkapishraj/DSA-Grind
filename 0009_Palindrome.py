class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        z=0
        k=x
        while x!=0:
         y=x%10 
         x=x//10
         z=z*10+y
        if z==k:
            return True
        else:
            return False
        

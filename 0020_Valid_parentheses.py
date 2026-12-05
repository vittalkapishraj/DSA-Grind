class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        match={")":"(","}":"{","]":"["}
        for char in s:
            if char in match:
                l=stack.pop() if stack else '#'
                if match[char]!=l:
                    return False
            else:
                stack.append(char)
        return len(stack)==0

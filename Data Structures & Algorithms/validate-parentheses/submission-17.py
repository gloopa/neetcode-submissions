class Solution:
    def isValid(self, s: str) -> bool:

        hashmap = {")": "(", "]": "[", "}": "{"} 

        stack = [] 


        for char in s:
            if char in hashmap:
                if not stack or stack[-1] != hashmap[char]:
                    return False 
                stack.pop(-1)
            else:
                    
                stack.append(char)
        
        return True if not stack else False


class Solution:
    def isValid(self, s: str) -> bool:
        """
        
        input: string of various opening and closing brackets 

        output: True/False 

        constraints: 
            1. Every opening bracket is closed by same type 
            2. correct order 
            3. every closing bracket has a corresponding opening bracket 

        
        
        algorithm: 

            1. hashmap: closing -> opening 
            2. stack that collects all opening brackets 
            3. one we get to a closing bracket, pop off the stack and do hashmap lookup 
            4. if equal, continue and popoff stack, else, return false 
        
            Time: O(n), Space: O(n) 
        
        
        """

        valid = {")": "(", "}": "{", "]": "["}
        stack = [] 

        for char in s:
            if char in valid and stack:
                if stack[-1] == valid[char]:
                    stack.pop(-1) 
                else:
                    return False 
            else:
                stack.append(char)

        return True if not stack else False
























        
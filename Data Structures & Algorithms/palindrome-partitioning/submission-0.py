class Solution:
    def partition(self, s: str) -> List[List[str]]:

        res = []

        path = []
        
        def palindrome(string):
            return string == string[::-1]
        
        def dfs(start):

            if start == len(s):
                res.append(path.copy())
                return 
            
            for i in range(start, len(s)):
                if palindrome(s[start:i+1]):
                    path.append(s[start:i+1])
                    dfs(i+1) 
                    path.pop() 
            
            
            



        
        dfs(0)
        return res







class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        res = [] 
        path = []
        
        hashmap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }

        if not digits:
            return []

        def dfs(start):

            if len(path) == len(digits):
                res.append("".join(path.copy()))
                return 


            for i in range(start, len(digits)):
                chars = hashmap[digits[i]]
                for j in range(len(chars)):
                    path.append(chars[j])
                    dfs(i+1)
                    path.pop() 
        
        dfs(0)
        return res



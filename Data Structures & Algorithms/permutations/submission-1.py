class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = [] 

        path = [] 

        seen = set() 


        def dfs(start):
            if len(path) == len(nums):
                res.append(path.copy())
                return 
            
            for i in range(len(nums)):
                if nums[i] in path:
                    continue
                path.append(nums[i])
                dfs(i+1)
                path.pop() 
           
        
        dfs(0)
        return res


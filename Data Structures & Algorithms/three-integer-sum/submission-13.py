class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Goal: return all triplets in nums that add up to 0 

        constraints: 
            1. No duplicate triplets 
        
        input: unsorted list of integers 

        output: list of list containing triplets  


        example: 
            Input: nums = [-1,0,1,2,-1,-4]

                sort = [-4, -1, -1, 0, 1, 2] 
                             i      l   r
                
                sum =  -3 < 0, so move j forward  

                sum = -2 + 2 = 0 == 0, so add it to list 

        """
    

        nums.sort() 

        ans = [] 

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue 
            
            left = i + 1 
            right = len(nums) - 1 

            while left < right:
                value = nums[i] + nums[left] + nums[right] 
                if value == 0:
                    ans.append([nums[i], nums[left], nums[right]])
                    left += 1 
                    right -= 1 

                    while left < right and nums[left] == nums[left-1]:
                        left+=1 
                    while left < right and nums[right] == nums[right + 1]:
                        right-=1 
                
                elif value < 0:
                    left += 1  
                
                else:
                    right -= 1 
        
        
        return ans









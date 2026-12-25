class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        input: list of integers (sorted), target integer 

        output: two indices in which their values sum up to target 

        constraints: 
            1. 1-indexed(so add 1 to the index)


        brute force:
            two for loops,  keep checking if current number sums up to target. 
            Time: O(n^2), Space: O(1) 

        
        Optimized:
            two pointers on each side
                if sum of both == target:
                    return both indices + 1 
                
                if its greater than target:
                    move right pointer down 
                
                if its less than target:
                    move left pointer up 
            
            time complexity: O(n), Space: O(1) 

        """ 


        left, right = 0, len(numbers) - 1 

        while left < right:
            if numbers[left] + numbers[right] == target:
                return [left+1, right+1]
            elif numbers[left] + numbers[right] > target:
                right -= 1 
            else:
                left += 1 
        
        
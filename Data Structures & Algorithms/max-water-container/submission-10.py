class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        """

        input = integer array where array[i] = height of ith bar 

        output: largest amount of water a container can store 


        Thoughts:
            - water stored = min(height1,height2) * width1 - width2 

            - if left height < right height, then move left up, else move right up and keep tracking max water stored 

            - time = O(N), space = O(1)


        walkthrough:
            Input: heights = [1,7,2,5,4,7,3,6]

            1) left = 0, right = 7. water stored = 7 * min(1, 6) = 7*1 = 7  
            2) left = 1, right =  7. water stored = 6 * min(7,6) = 6*6 = 36 


        """

        water_stored = 0 

        left, right = 0, len(heights) - 1 

        while left < right:
            curr = min(heights[left], heights[right]) * (right - left) 
            water_stored = max(water_stored, curr) 
            
            if heights[left] < heights[right]:
                left+=1 
            else:
                right-=1 
        
        return water_stored
            
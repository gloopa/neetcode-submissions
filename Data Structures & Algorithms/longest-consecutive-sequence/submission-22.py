class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        """
        input: list of integers 

        output: legnth of longest consecutive sequence (int)


        example: 

            nums = [2,20,4,10,3,4,5]

            set = (2, 20, 4, 10, 3, 5) 
            
            1. 2 is valid (count = 1), now check if count + 2 is in nums (yes, 3, so count = 2) ... longestlength = 4  
            2. 20 is valid (count = 1), now check if 1 + 20 is in num (NO), max(4, 1) = 4 
            3. ... 

            4. return 4 

            1. [2, 3, 4, 5] 
            2. [3, 4, 5]
            3. [4, 5]
            4. [10, 20]
        

        algorithm:

            set to get rid of duplicates 

            iterate through list:
                if that value is valid starter(num - 1 does not exist):
                    increment count + 1 

                    while num + 2, 3, 4, ... in our input, then we keep counting the length 

                    end 

                    current longest = max(currentlongest, count)
            
            return currentlongest 

            Time: O(n), Space: O(n) 

        """


        nondup = set(nums) 
        longest = 0
        for num in nondup:
            if num - 1 not in nondup: #valid starter 
                count = 1 
                while count + num in nondup:
                    count += 1 
                
                longest = max(longest, count) 
        
        return longest
























class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        Input: array of integers (not sorted), and a target integer 

        Desired Output: list of size 2 containing indices of two numbers that SUM to target (ascending order)

        Brute:  O(N^2), O(1)

            Loop through the array, and for each number, iterate in another for loop and keep comparing the sum of both. Eventually, one pair will sum up to target -> return i, j in a list.  


        Optimized: 

            Hashmap to store number -> index. Iterate through the array, if target - current num is in hashmap, then return the hashmap value and the current index. else store the number to the hashmap by its index.  


        """ 

        seen = {} 

        for i, num in enumerate(nums):
            if target - num in seen:
                return [seen[target - num], i]
            
            seen[num] = i 
        
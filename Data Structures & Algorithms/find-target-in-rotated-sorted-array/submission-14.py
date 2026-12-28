class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """

        input: array originally sorted that was rotated 

        output: index of target value, or -1 



        Algorithm:
            Binary search 

             mid value == target:
                return 
            
            if mid value > right:
                if target <= right value 
                    left = mid  + 1 
                else
                    right = mid - 1 
            
            else:
                if target <= right 



        """


        left = 0
        right = len(nums) - 1 

        while left <= right:
            mid = (left+right)//2 
            if nums[mid] == target:
                return mid 
            
            elif nums[mid] > nums[right]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1 

            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1 
                else:
                    right = mid - 1


        return -1

















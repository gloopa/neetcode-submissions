class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
            input: list of integers 

            output: list of integers where list[i] = product of all elements in input array except i 

            example: 

                nums = [1,2,4,6]

                output = [48,24,12,8]

            
            algorithm:

                leftprod = 1
                rightprod = 1
                ans = []
                nums = [1,2,4,6]

                leftprod = [1, 1, 2, 8]

                rightprod = [48, 24, 6, 1]

                output = [48, 24, 12, 8]


                for loop through nums:
                    ans[i] = leftprod 
                    leftprod = leftprod * num 
                
                for loop through nums inverse:
                    ans[i] *= rightprod 
                    rightprod = rightprod * num 
                
                return ans 
            
            time complexity: O(N), Space: O(N)


        """


        leftprod, rightprod = 1, 1 

        ans = [0] * len(nums) 

        for i, num in enumerate(nums):
            ans[i] = leftprod
            leftprod *= num 
        
        for i in reversed(range(len(nums))):
            ans[i] *= rightprod 
            rightprod *= nums[i]

        return ans

























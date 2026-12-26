class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        """

        Input: string 

        Output: length of longest contiguous sequence of chars  

        Constraints: 
            1. No duplicates  
            2. Has to be contiguous (next to eachother)
        
        Example:
            Input: s = "zxyzxyz"

            zyx is valid (3)
            xyz is valid(3)
            ... 
            return 3 
        

        Brute Force:
            iterate through string, and for each char, invoke another for loop and check whether they are valid, if yes, then continue and increment counter, else stop and move on to next element in outer for loop. 

            Time: O(n^2), Space: O(n)  

        Optimized:
            sliding window, with a hash set to check for uniqueness. while iterating we detect a duplicate, then remove the left side value from the set and move left forward. keep recording the size of the window and add it to max (so we get the largest size to return)

            Window:
                while not valid (right value in set):
                    remove left value from set 
                    left += 1 
                
                longest = max(longest, right -left + 1)
            
            time: O(n), Space: O(m)

        """

        left = 0 
        ans = 0 
        seen = set() 

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            seen.add(s[right])
            ans = max(ans, right - left + 1)
        
        return ans
            



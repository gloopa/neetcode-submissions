class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        """
        Input: two strings, s and t  

        Desired Output: return TRUE if they are anagrams, else return FALSE

        EXAMPLE: 

        Edge Cases: 
            1. different lengths -> can't be anagrams -> FALSE 
        
        Solutions: 

            Brute Force:  sorting both strings lexographically and checking if they are equal O(n log n) time 

            Optimized: track the frequency of each character in both strings via position list, and add if its in S, and subtract if its in T. in the end if it's anagrams then all values would be 0 since they cancel each other out, if not then it's not.

            Time: O(N) , Space: O(1)  
        
        """

        freq = [0] * 26 

        if len(s) != len(t):
            return False 

        for i, char in enumerate(s):
            freq[ord(char) - ord('a')] += 1 
            freq[ord(t[i]) - ord('a')] -= 1 
        
        
        for num in freq:
            if num != 0:
                return False 
        
        return True 




























class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        """

            input: string of only uppercase chars, and k = # of replacements  


            output: length of longest substring in S that contains ONLY 1 distinct char 


            example:

                Input: s = "XYYX", k = 2
        """
        

        left = 0 
        ans = 0
        freqs = defaultdict(int)

        large = 0

        for right in range(len(s)):
            freqs[s[right]] += 1 
            large = max(large, freqs[s[right]])

            while (right - left + 1) - large > k:
                freqs[s[left]] -= 1
                if freqs[s[left]] == 0:
                    del freqs[s[left]] 
                left += 1 
            
            ans = max(ans, right - left + 1)
        
        return ans


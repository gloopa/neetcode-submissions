class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        input: two strings, s and t of various sizes 

        output: string from s that includes every char in t 

        constraints:
            1. Duplicates are allowed 
        

        example:
            Input: s = "OUZODYXAZV", t = "XYZ" 

            Output = "YXAZ" -> includes all characters from t 
        
        """
        hashmap = defaultdict(int)

        storage = defaultdict(list)

        freqT = Counter(t)
        left = 0
        ans = float('inf')
        best = ()
        check = set(t)
        have = 0 
        for right in range(len(s)):
            if s[right] in freqT:
                hashmap[s[right]] += 1 
                if hashmap[s[right]] == freqT[s[right]]:
                    have += 1 


            while have == len(freqT):
                if right - left + 1 < ans:
                    ans = right - left + 1 
                    best = (left, right)

                if s[left] in hashmap:
                    if hashmap[s[left]] == freqT[s[left]]:
                        have -= 1 
                    hashmap[s[left]] -= 1 
                
                left += 1 
            
        if best:
            start, end = best
            return s[start:end+1]
        else:
            return ""

    """
    s = "aab", t = "ab" 

    hashmap = {a: 2}



    """
       




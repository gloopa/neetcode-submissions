class Solution:
    def minWindow(self, s: str, t: str) -> str:

        freqT = Counter(t)

        hashmap = defaultdict(int) 

        left = 0  
        have = 0
        minlen = float('inf') 
        ans = ()


        for right in range(len(s)):
            if s[right] in freqT:
                hashmap[s[right]] += 1 
                if hashmap[s[right]] == freqT[s[right]]: 
                    have += 1 
            
            while have == len(freqT): 
                if right - left + 1 < minlen:
                    minlen = right - left + 1 
                    ans = (left, right) 
                
                if s[left] in hashmap:
                    if hashmap[s[left]] == freqT[s[left]]:
                        have -= 1 
                    hashmap[s[left]] -= 1  
                
                left += 1 
        
        if ans:
            start, end = ans 
            return s[start:end+1]
        else:
            return ""















       

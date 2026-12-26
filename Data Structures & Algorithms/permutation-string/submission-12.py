class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        left = 0 

        check = Counter(s1)

        freq = defaultdict(int)


        for right in range(len(s2)):
            freq[s2[right]] += 1 
            if right - left + 1 > len(s1):
                freq[s2[left]] -= 1 
                if freq[s2[left]] == 0:
                    del freq[s2[left]] 
                left += 1 
            
            if right - left + 1 == len(s1) and freq == check:
                return True 
        
        return False
                
                
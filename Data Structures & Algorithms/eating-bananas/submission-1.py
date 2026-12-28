class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        input:  1. list of integers where list[i] is the # of bananas in ith pile
                2.  h = # of hours you have to eat all the bananas 
            
        
        output: k = min # of bananas you can eat in h hours 



        [1, 2, 3, 4] 

        speed = bananas/hours 

    
        """

        def hours(n):
            return sum(math.ceil(pile/n) for pile in piles)

        left = 1
        right = max(piles) 
        res = max(piles)


        while left <= right:
            k = (right + left)//2 
            if hours(k) <= h:
                res = k 
                right = k - 1
            else:
                left = k + 1 
        
        return res





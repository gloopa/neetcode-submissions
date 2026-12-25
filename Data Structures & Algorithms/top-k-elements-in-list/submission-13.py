class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        """
        input: list of integers, and k

        constraint: only need k most frequent elements 

        desired output: list of k most frequent elements from the input array 

        brute force:

            take frequency of all values (hashmap), and then sort by value in descending order and return the first 2 keys. 
                Time: O(n logn), Space: O(n) 

        Optimized: 

            minheap + hashmap 
        

        Example: 
            Input: nums = [1,2,2,3,3,3], k = 2

            1. minheap = [], hashmap = [] 
            2. minheap = [] hashmap = [1: 1, 2:2, 3:3]
            3. iterate through each key and value in hashmap.items
                a: add to minheap
                b: if the length of the minheap is GREATER THAN k
                    - evict/minheap pop 
                
            minheap = [(2, 2), (3, 3)] 

            return the second element (which is the actual value) and add it to a list and return that 

            Time: O(n logk), Space: O(n)   
        
        """

        freqs = {}

        for num in nums:
            if num in freqs:
                freqs[num] += 1
            else:
                freqs[num] = 1 
        

        minheap = [] 

        for num, fr in freqs.items():
            heapq.heappush(minheap, (fr, num))
            
            if len(minheap) > k:
                heapq.heappop(minheap)
        

        return [num for fr, num in minheap]
























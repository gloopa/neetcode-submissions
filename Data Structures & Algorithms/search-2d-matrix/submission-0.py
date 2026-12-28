class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        

        def findrow():
            last_col = [row[-1] for row in matrix]

            look = -1 

            left = 0 
            right = len(last_col) - 1 

            while left <= right:
                index = (right + left) // 2 
                if last_col[index] >= target:
                    if matrix[index][0] <= target:
                        return index
                    else:
                        right = index - 1 

                else:
                    left = index + 1 

            return -1 
        
        row = findrow() 

        possible = matrix[row] 


        left = 0 
        right = len(possible) - 1


        while left <= right:
            mid = (left + right) // 2 
            if possible[mid] == target:
                return True
            elif possible[mid] < target:
                left = mid + 1 
            else:
                right = mid - 1 
        
        return False

        



                

        
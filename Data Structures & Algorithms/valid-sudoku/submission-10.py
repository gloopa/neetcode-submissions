class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        """
        input: 2d list containing integers 
            "." = space  
        
        output: Boolean (True = row & col & box don't contain duplicates, else False)


        algorithm:

            use a hashset to track and detect duplicates. 

            iterate through each value in input list
            if the value is not a space: 
                if the value was in the set (either row/col/box)
                    then immediatly return False 
                else
                    add the value to set (row, col, and box)
            
            canonical id for each:
                row: (row, r(the actual value), value) 
                col: (col, c(the actual value), value) 
                box: (box, (r//3, c//3), value) 

        """


        seen = set() 

        for r in range(9):
            for c in range(9):
                value = board[r][c]
                if value != '.':
                    if ("row", r, value) in seen or ("col", c, value) in seen or ("box", (r//3, c//3), value) in seen:
                        return False 
                    seen.add(("row", r, value))
                    seen.add(("col", c, value))
                    seen.add(("box", (r//3, c//3), value)) 
        
        return True
























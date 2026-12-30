class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        visited = set() 

        rows = len(image)
        cols = len(image[0])

        startingcolor = image[sr][sc]
        dirs = [(1,0), (0,1), (-1,0), ((0,-1))]

        def dfs(r, c):
            if min(r,c) < 0 or r >= rows or c>= cols or image[r][c] == color or image[r][c] != startingcolor:
                return 

            image[r][c] = color 

            for dr, dc in dirs:
                nr = dr + r 
                nc = dc + c 
                dfs(nr,nc)  
        

        dfs(sr,sc)
        return image



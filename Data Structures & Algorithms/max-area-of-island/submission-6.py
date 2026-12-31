class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        visited = set() 

        maxarea = 0 

        row, col = len(grid), len(grid[0])

        dirs = [(1,0), (-1,0), (0,1), (0,-1)]

        def dfs(r,c):
            if min(r,c) < 0 or r>=row or c>=col or grid[r][c] == 0 or (r,c) in visited:
                return 0 
            
            area = 1 
            visited.add((r,c))
            for dr, dc in dirs:
                nr = dr + r
                nc = dc + c 
                area += dfs(nr,nc)
            
            return area 
            
      
      
            
        
        

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1 and (r,c) not in visited:
                    maxarea = max(maxarea, dfs(r,c))
        
        return maxarea
        
   



            
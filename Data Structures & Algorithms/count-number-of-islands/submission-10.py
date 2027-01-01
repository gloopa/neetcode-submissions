class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows, cols = len(grid), len(grid[0])
        count = 0
    
        
        visited = set() 

        def bfs(r, c):

            visited.add((r,c)) 
            queue = deque([(r,c)]) 

            dirs = [(1, 0), (0,1), (-1,0), (0,-1)]
            while queue:

                r, c = queue.popleft() 

                for dr, dc in dirs:
                    nr = dr + r
                    nc = dc + c 
                    if min(nr,nc) < 0 or nc>=cols or nr>=rows or (nr,nc) in visited or grid[nr][nc] == "0":
                        continue 
                    visited.add((nr,nc)) 
                    queue.append((nr,nc)) 
        

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    count += 1 
                    bfs(r,c) 
        
        return count


                



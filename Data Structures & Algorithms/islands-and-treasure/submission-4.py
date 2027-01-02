class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        distance = 1

        rows, cols = len(grid), len(grid[0])

        dirs = [(1,0), (0,1), (-1,0), (0,-1)]
        queue = deque()
        visited = set()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    visited.add((r,c))
                    queue.append((r,c))


        while queue:

            for _ in range(len(queue)):
                r, c = queue.popleft() 

                for dr, dc in dirs:
                    nr = dr + r 
                    nc = dc + c 
                    if min(nr,nc) < 0 or nc>=cols or nr>=rows or grid[nr][nc] == -1 or (nr,nc) in visited:
                        continue 
                    grid[nr][nc] = distance 
                    visited.add((nr,nc)) 
                    queue.append((nr,nc)) 

            distance += 1 

          

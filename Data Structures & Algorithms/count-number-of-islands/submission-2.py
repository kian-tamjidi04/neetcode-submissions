class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        def dfs(grid, row, col):
            stack = [(row, col)]
            grid[row][col] = "0"
            while stack:
                currRow, currCol = stack.pop()

                for r, c in DIRS:
                    nextRow, nextCol = r + currRow, c + currCol
                    if 0 <= nextRow < len(grid) and 0 <= nextCol < len(grid[row]) and grid[nextRow][nextCol] == "1":
                        stack.append((nextRow, nextCol))
                        grid[nextRow][nextCol] = "0"
            
            return grid
        
        islands = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == "1":
                    grid = dfs(grid, row, col)
                    islands += 1

        return islands
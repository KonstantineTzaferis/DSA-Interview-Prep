class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        islands = 0 
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def bfs(matrix, r, c): 
            nonlocal islands
            if min(r, c) < 0 or r == ROWS - 1 or c == COLS - 1 or matrix[r][c] == "0" or (r, c) in visited: 
                return 

            if matrix[r][c] == "1": 
                islands += 1
                   
            visited.add((r, c))

            bfs(matrix, r+1, c)
            bfs(matrix, r-1, c)
            bfs(matrix, r, c+1)
            bfs(matrix, r, c-1)

        
        bfs(grid, 0, 0)
        return islands

s = Solution()
print(s.numIslands([["1","1","1","1","0"],["0","1","0","1","0"],["1","1","0","0","0"],["0","0","0","0","0"]]))
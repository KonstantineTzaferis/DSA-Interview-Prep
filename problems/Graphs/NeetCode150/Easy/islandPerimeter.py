class Solution:
	def landPerimeter(self, grid: list[list[int]], sr: int, sc: int) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		visited = set()
		perimeter = 0
		starting = grid[sr][sc]

		def dfs(r, c):
			nonlocal perimeter
			if starting == 0:
				return

			if min(r, c) < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0:
				perimeter += 1
				return

			if (r, c) in visited:
				return

			visited.add((r, c))

			dfs(r - 1, c)
			dfs(r + 1, c)
			dfs(r, c - 1)
			dfs(r, c + 1)

		dfs(sr, sc)
		return perimeter

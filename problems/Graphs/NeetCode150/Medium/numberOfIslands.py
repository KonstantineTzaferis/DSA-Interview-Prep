class Solution:
	def numIslands(self, grid: list[list[int]]) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		num_islands = 0
		visited = set()

		def dfs(r, c):
			if min(r, c) < 0 or r >= ROWS or c >= COLS or (r, c) in visited or grid[r][c] == 0:
				return

			visited.add((r, c))
			dfs(r + 1, c)
			dfs(r - 1, c)
			dfs(r, c + 1)
			dfs(r, c - 1)

		for i in range(ROWS):
			for j in range(COLS):
				if grid[i][j] == 1 and (i, j) not in visited:
					num_islands += 1
					dfs(i, j)

		return num_islands

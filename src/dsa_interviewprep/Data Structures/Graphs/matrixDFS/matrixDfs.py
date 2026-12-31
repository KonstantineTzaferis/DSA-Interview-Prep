class Solution:
	def countPaths(self, grid: list[list[int]]) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		visit = set()
		paths = 0

		def dfs(r, c):
			nonlocal paths

			if r == ROWS - 1 and c == COLS - 1 and grid[r][c] != 1:
				paths += 1
				return

			if min(r, c) < 0 or r == ROWS or c == COLS or grid[r][c] == 1 or (r, c) in visit:
				return

			visit.add((r, c))

			dfs(r, c + 1)
			dfs(r, c - 1)
			dfs(r + 1, c)
			dfs(r - 1, c)

			visit.remove((r, c))

		dfs(0, 0)
		return paths

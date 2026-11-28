class Solution:
	def countReachable(self, grid: list[list[int]], sr: int, sc: int) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		visited = set()

		def dfs(r, c):
			if min(r, c) < 0 or r >= ROWS or c >= COLS or (r, c) in visited or grid[r][c] == 0:
				return

			visited.add((r, c))

			dfs(r - 1, c)
			dfs(r + 1, c)
			dfs(r, c - 1)
			dfs(r, c + 1)

		dfs(sr, sc)
		return len(visited)

class Solution:
	def countPaths(self, grid: list[list[int]]) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		visit = set()

		def dfs(r, c):
			if r == ROWS - 1 and c == COLS - 1 and grid[r][c] != 1:
				return 1

			if min(r, c) < 0 or r == ROWS or c == COLS or grid[r][c] == 1 or (r, c) in visit:
				return 0

			visit.add((r, c))

			countPaths = 0
			countPaths += dfs(r, c - 1)
			countPaths += dfs(r, c + 1)
			countPaths += dfs(r + 1, c)
			countPaths += dfs(r - 1, c)

			visit.remove((r, c))

			return countPaths

		return dfs(0, 0)


s = Solution()
print(s.countPaths(grid=[[0, 0, 0], [0, 1, 0], [0, 0, 0]]))
print(s.countPaths(grid=[[0, 0, 0, 0], [1, 1, 0, 0], [0, 0, 0, 1], [0, 1, 0, 0]]))

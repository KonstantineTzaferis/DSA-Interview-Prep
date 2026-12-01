class Solution:
	def maxArea(self, grid: list[list[int]]) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		max_area = 0
		iter_area = 0
		visited = set()

		def dfs(r, c):
			nonlocal iter_area
			if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r, c) in visited or grid[r][c] == 0:
				return

			# The cell is equal to 1
			visited.add((r, c))
			iter_area += 1

			dfs(r + 1, c)
			dfs(r - 1, c)
			dfs(r, c + 1)
			dfs(r, c - 1)

		for i in range(ROWS):
			for j in range(COLS):
				if grid[i][j] == 1 and (i, j) not in visited:
					dfs(i, j)
					if iter_area > max_area:
						max_area = iter_area
					iter_area = 0

		return max_area


s = Solution()
print(s.maxArea([[1, 1, 0, 1], [0, 1, 0, 1], [0, 0, 0, 0], [1, 1, 1, 0]]))

class Solution:
	def islandPerimeter(self, grid: list[list[int]]) -> int:
		for row in range(len(grid)):
			for column in range(len(grid[row])):
				if grid[row][column] == 1:
					starting_r, starting_col = row, column
					break

		ROWS = len(grid)
		COLS = len(grid[0])
		perimeter = 0
		visited = set()

		def dfs(r, c):
			nonlocal perimeter

			if min(r, c) < 0 or r >= ROWS or c >= COLS or grid[r][c] == "0":
				perimeter += 1
				return

			if (r, c) in visited:
				return

			visited.add((r, c))

			dfs(r - 1, c)
			dfs(r + 1, c)
			dfs(r, c - 1)
			dfs(r, c + 1)

		dfs(starting_r, starting_col)
		return perimeter

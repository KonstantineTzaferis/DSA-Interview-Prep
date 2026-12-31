from collections import deque


class Solution:
	def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		queue = deque()
		visited = set()
		queue.append((0, 0))
		visited.add((0, 0))
		length = 1

		while queue:
			if grid[0][0] != 0:
				break

			for _ in range(len(queue)):
				r, c = queue.popleft()
				if r == ROWS - 1 and c == COLS - 1:
					return length
					# Ensure 8 directional path traversal
				neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0], [1, 1], [-1, -1], [-1, 1], [1, -1]]
				for dr, dc in neighbors:
					if (
						min(r + dr, c + dc) < 0
						or r + dr == ROWS
						or c + dc == COLS
						or grid[r + dr][c + dc] == 1
						or (r + dr, c + dc) in visited
					):
						continue
					queue.append((r + dr, c + dc))
					visited.add((r + dr, c + dc))

			length += 1

		return -1

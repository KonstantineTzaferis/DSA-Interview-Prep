from collections import deque


class Solution:
	def shortestPath(self, grid: list[list[int]]) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		queue = deque()
		queue.append((0, 0))
		visit = set()
		visit.add((0, 0))
		distance = 0

		while queue:
			for _ in range(len(queue)):
				r, c = queue.popleft()

				if r == ROWS - 1 and c == COLS - 1:
					return distance

				neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
				for row, col in neighbors:
					if (
						min(r + row, c + col) < 0
						or r + row == ROWS
						or c + col == COLS
						or (r + row, c + col) in visit
						or grid[r + row][c + col] == 1
					):
						continue
					queue.append((r + row, c + col))
					visit.add((r + row, c + col))

			distance += 1

		return distance

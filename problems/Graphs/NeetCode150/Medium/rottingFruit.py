from collections import deque


class Solution:
	def orangesRotting(self, grid: list[list[int]]) -> int:
		ROWS, COLS = len(grid), len(grid[0])
		visited = set()
		queue = deque()
		fresh_fruits = set()
		starting = set()
		minutes = 0

		for r in range(ROWS):
			for c in range(COLS):
				if grid[r][c] == 2:
					starting.add((r, c))
					visited.add((r, c))
					queue.append((r, c))
				if grid[r][c] == 1:
					fresh_fruits.add((r, c))

			if not fresh_fruits:
				return 0
			if not starting:
				return -1

		while queue and fresh_fruits:
			for _ in range(len(queue)):
				r, c = queue.popleft()

				neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
				for dr, dc in neighbors:
					if (
						min(r + dr, c + dc) < 0
						or r + dr == ROWS
						or c + dc == COLS
						or grid[r + dr][c + dc] == 0
						or (r + dr, c + dc) in visited
					):
						continue

					if grid[r + dr][c + dc] == 1:
						fresh_fruits.remove((r + dr, c + dc))

					queue.append((r + dr, c + dc))
					visited.add((r + dr, c + dc))

			minutes += 1

		if fresh_fruits:
			return -1

		return minutes

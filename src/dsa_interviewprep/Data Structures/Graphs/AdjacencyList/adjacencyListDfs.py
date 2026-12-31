class Solution:
	def adjListDfs(self, node, target, adjList: dict, visit: set):
		if node == target:
			return 1
		if node in visit:
			return 0

		count = 0
		visit.add(node)
		for neighbor in adjList[node]:
			count += self.adjListDfs(neighbor, target, adjList, visit)
		visit.remove(node)

		return count

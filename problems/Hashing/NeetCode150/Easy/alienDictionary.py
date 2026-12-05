class Solution:
	def isAlienSorted(self, words: list[str], order: str) -> bool:
		order_dict: dict[str, int] = {}
		for i in range(len(order)):
			order_dict[order[i]] = i

		for i in range(len(words) - 1):
			j = i + 1
			curr, next = words[i], words[j]
			iter_length = min(len(curr), len(next))
			c, n = "", ""
			for k in range(iter_length):
				if order_dict[curr[k]] > order_dict[next[k]]:
					return False
				elif order_dict[curr[k]] < order_dict[next[k]]:
					break
				else:
					c += curr[k]
					n += next[k]

			if c == n and len(n) == iter_length and len(curr) > len(next):
				return False

		return True

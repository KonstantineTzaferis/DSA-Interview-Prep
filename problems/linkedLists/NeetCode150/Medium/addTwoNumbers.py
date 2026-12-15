from typing import Optional


class Node:
	def __init__(self, val: int) -> None:
		self.val = val
		self.next: Optional[Node] = None


class Solution:
	def addTwnoNumbers(self, l1: Node, l2: Node) -> Node:
		curr_l1 = l1
		curr_l2 = l2
		l_output = Node(0)
		curr_output = l_output
		previous: Optional[Node] = None
		carry = 0
		while curr_l1 or curr_l2:
			if not curr_l1:
				curr_l1 = Node(0)
			if not curr_l2:
				curr_l2 = Node(0)
			digit = curr_l1.val + curr_l2.val + carry
			# Resetting the carry to 0
			carry = 0
			if digit < 10:
				curr_output.val = digit
			else:
				curr_output.val = digit % 10
				carry = digit // 10

			curr_l1 = curr_l1.next
			curr_l2 = curr_l2.next
			curr_output.next = Node(0)
			previous = curr_output
			curr_output = curr_output.next

		if carry > 0:
			curr_output.val = carry
		else:
			previous.next = None

		return l_output

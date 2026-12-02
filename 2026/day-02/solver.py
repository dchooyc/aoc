import sys
sys.path += ["..", "../.."]

from lib.utils import get_lines

class Solver:
	def __init__(self, input):
		self.lines = get_lines(input)
		self.wp = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


	def p1(self):
		program  = self.lines[0]
		prev = "r"
		res = 0

		for char in program:
			a = self.wp[prev]
			b = self.wp[char]

			if b <= a:
				res += b + 6 - a
			else:
				res += b - a

			prev = char

		return res


	def p2(self):
		program = self.lines[0]
		tally = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
		order = "rvbgyo"

		for char in program:
			tally[char] += 1

		res = 0
		prev = "r"

		for char in order:
			if tally[char] > 0:
				a = self.wp[prev]
				b = self.wp[char]

				if b <= a:
					res += b + 6 - a
				else:
					res += b - a

				tally[char] -= 1

				if tally[char] > 0:
					res += tally[char] * 6

				prev = char

		return res


res = Solver("input.txt")
print(res.p1())
print(res.p2())

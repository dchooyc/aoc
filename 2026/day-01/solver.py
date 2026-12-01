import sys
sys.path += ["..", "../.."]

from lib.utils import get_lines

class Solver:
	def __init__(self, input):
		self.lines = get_lines(input)
		self.tally = self.get_tally()
		self.val_and_count = self.get_vc()


	def get_tally(self):
		tally = {}

		for line in self.lines:
			val = int(line)

			if val in tally:
				tally[val] += 1
			else:
				tally[val] = 1

		return tally


	def get_vc(self):
		val_and_count = []

		for val in self.tally:
			val_and_count.append([val, self.tally[val]])
		val_and_count.sort(key = lambda x : x[1], reverse = True)

		return val_and_count


	def p1(self):
		res = 1

		for i in range(3):
			res *= self.val_and_count[i][0]

		return res


	def p2(self):
		n = len(self.val_and_count)
		res = 1

		for i in range(n - 1, n - 4, -1):
			res *= self.val_and_count[i][0]

		return res


res = Solver("input.txt")
print(res.p1())
print(res.p2())

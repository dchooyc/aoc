import sys
sys.path += ["..", "../.."]

from lib.utils import get_lines

class Solver:
	def __init__(self, input):
		self.lines = get_lines(input)

res = Solver("input.txt")
print(res.lines)

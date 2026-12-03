import sys
sys.path += ["..", "../.."]

from lib.utils import get_lines

class Solver:
	def __init__(self, input):
		self.lines = get_lines(input)
		self.trees = self.get_trees()


	def get_trees(self):
		trees = []

		for line in self.lines:
			tree_row = []
			for i in range(len(line)):
				char = line[i]
				if char == "#":
					tree_row.append(i)
			trees.append(tree_row)

		return trees


	def p1(self):
		res = 0

		for r in range(len(self.trees)):
			tree_row = self.trees[r]
			for i in range(len(tree_row)):
				x = tree_row[i]
				for j in range(i + 1, len(tree_row)):
					y = tree_row[j]
					if self.has_square(x, y, r):
						res += 1
			
		return res


	def p2(self):
		res = self.p1()

		for i in range(len(self.trees)):
			for j in self.trees[i]:
				corners = self.find_corners(i, j)

				for corner in corners:
					if self.has_rotated_square([i, j], corner):
						res += 1

		return res


	def find_corners(self, i, j):
		corners = []

		for x in range(i + 1, len(self.trees)):
			tree_row = self.trees[x]
			for y in tree_row:
				if y < j:
					corners.append([x, y])

		return corners


	def has_rotated_square(self, x, y):
		xr, xc = x[0], x[1]
		yr, yc = y[0], y[1]
		col_diff = xc - yc
		row_diff = yr - xr
		ar, ac = yr + col_diff, yc + row_diff
		br, bc = xr + col_diff, xc + row_diff
		return self.is_valid(ar, ac) and self.is_valid(br, bc)


	def is_valid(self, i, j):
		m = len(self.lines)
		n = len(self.lines[0])
		a = i >= 0 and i < m
		b = j >= 0 and j < n
		return a and b and self.lines[i][j] == "#"


	def has_square(self, x, y, r):
		diff = y - x
		t_row = r + diff

		if t_row >= len(self.lines):
			return False

		a = self.lines[t_row][x] == "#"
		b = self.lines[t_row][y] == "#"

		return a and b


res = Solver("input.txt")
print(res.p1())
print(res.p2())

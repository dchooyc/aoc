import sys
sys.path += ["..", "../.."]

from lib.utils import get_lines

class Solver:
	def __init__(self, input):
		self.lines = get_lines(input)
		self.functions = self.gen_functions()


	def p1(self):
		vals = {}
		self.dfs(0, 3, vals)
		return sum(vals)


	def p2(self):
		vals = {0: True}
		level = [0]

		while len(level) > 0:
			l = len(level)

			for val in level:
				for function in self.functions:
					cur = function(val)
					if cur < 10_000 and cur not in vals:
						vals[cur] = True
						level.append(cur)

			level = level[l:]

		return sum(vals)


	def dfs(self, cur, levels, vals):
		vals[cur] = True

		if levels == 0:
			return

		for function in self.functions:
			self.dfs(function(cur), levels - 1, vals)


	def gen_functions(self):
		raw_vals = self.lines[0].split(" ")
		res = []

		for r in raw_vals:
			val = r[1:len(r)-1]

			if len(val) == 1:
				res.append(self.make_appends(int(val[0])))
			elif val == "bksp":
				res.append(self.make_bksp())
			elif val == "oct":
				res.append(self.make_oct())
			elif len(val) == 2:
				if val[0] == "*":
					res.append(self.make_multi(int(val[1])))
				else:
					res.append(self.make_divis(int(val[1])))
			elif val[1:3] == "->":
				a, b = int(val[0]), int(val[len(val)-1])
				res.append(self.make_replace(a, b))
		
		return res


	def make_appends(self, a):
		def appends(x):
			return (x * 10) + a
		return appends


	def make_bksp(self):
		def bksp(x):
			return x // 10
		return bksp


	def make_oct(self):
		def oct(x):
			return int(format(x, "o"))
		return oct


	def make_multi(self, m):
		def multi(x):
			return x * m
		return multi


	def make_divis(self, d):
		def divis(x):
			return x // d
		return divis


	def make_replace(self, a, b):
		def replace(x):
			s = list(str(x))

			for i in range(len(s)):
				char = s[i]
				if int(char) == a:
					s[i] = str(b)

			return int("".join(s))

		return replace


res = Solver("input.txt")
print(res.p1())
print(res.p2())

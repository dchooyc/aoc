import sys
sys.path += ["..", "../.."]

from lib.utils import get_lines

class Solver:
	def __init__(self, input):
		self.lines = get_lines(input)


	def p2(self):
		return self.new_instruct("".join(self.lines))


	def p1(self):
		res = 0

		for i in range(len(self.lines)):
			ins = self.instruct(self.lines[i])
			res += ins

		return res
	

	def new_instruct(self, line):
		for i in range(1, len(line)):
			if self.length_works(i, line):
				return i
		return len(line)


	def length_works(self, l, line):
		sample = list(line[:l])

		for i in range(l, len(line)):
			if line[i] != "?":
				s = i % len(sample)
				if sample[s] == "?":
					sample[s] = line[i]
				else:
					if sample[s] != line[i]:
						return False

		return True
	

	def instruct(self, line):
		tally = {}

		for char in line:
			if char != "?":
				tally[char] = True

		if len(tally) < 2:
			return 1

		chars = [key for key in tally]

		for i in range(len(tally), len(line)):
			variations = self.gen_vars(chars, i)
			for v in variations:
				if self.works(v, line):
					return i

		return len(line)


	def works(self, variation, line):
		for i in range(len(line)):
			if line[i] != "?" and line[i] != variation[i % len(variation)]:
				return False

		return True


	def gen_vars(self, chars, length):
		res = []
		self.gen_vars_dfs("", chars, res, length)
		return res


	def gen_vars_dfs(self, cur, chars, res, length):
		if len(cur) == length:
			res.append(cur)
			return

		for char in chars:
			self.gen_vars_dfs(cur + char, chars, res, length)


res = Solver("input.txt")
print(res.p1())
print(res.p2())

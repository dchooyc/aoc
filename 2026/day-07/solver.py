from dataclasses import dataclass
import sys

sys.path += ["..", "../.."]

from lib.utils import get_lines

@dataclass
class From:
		x: int
		y: int
		other_point: str


class Solver:
	def __init__(self, input):
		self.lines = get_lines(input)
		self.coords = {}
		self.between = {}
		self.froms: dict[str, From] = {}
		self.distribute()


	def p1(self):
		coord = self.coords["SHOVEL"]
		a, b = str(coord[0]), str(coord[1])
		return a + "," + b


	def distribute(self):
		for line in self.lines:
			parts = line.split(" ")

			if parts[2] == "at":
				point = parts[0]
				coord = parts[3].split(",")
				self.coords[point] = [int(coord[0]), int(coord[1])]
			elif parts[2] == "between":
				point = parts[0]
				self.between[point] = [parts[3], parts[5]]
			else:
				point = parts[0]
				coord = parts[2].split(",")
				other_point = parts[4]
				self.froms[point] = From(int(coord[0]), int(coord[1]), other_point)
		self.full_progress()


	def full_progress(self):
		progress = True
		while progress:
			rem_between = []

			for p in self.between:
				points = self.between[p]
				x, y = points[0], points[1]
				if x in self.coords and y in self.coords:
					a, b = self.coords[x], self.coords[y]
					self.coords[p] = [a[0] + ((b[0] - a[0]) // 2), a[1] + ((b[1] - a[1]) // 2)]
					rem_between.append(p)

			rem_from = []

			for p in self.froms:
				f = self.froms[p]
				op = f.other_point
				if op in self.coords:
					coord = self.coords[op]
					self.coords[p] = [coord[0] + f.x, coord[1] + f.y]
					rem_from.append(p)

			if len(rem_between) == 0 and len(rem_from) == 0:
				progress = False

			for b in rem_between:
				del self.between[b]

			for f in rem_from:
				del self.froms[f]


res = Solver("input.txt")
print(res.p1())

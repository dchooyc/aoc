import sys
sys.path += ["..", "../.."]

from lib.utils import get_lines

class Solver:
	def __init__(self, input):
		self.lines = get_lines(input)
		self.ntn = self.create_node_to_neighbours()
		self.corners = self.find_corners()
		self.id1 = [47, 30]
		self.id2 = [29, 59]
		self.id3 = [56, 35]


	def p2(self):
		for corner in self.corners:
			neighbours = self.ntn[corner]
			n1, n2 = neighbours[0], neighbours[1]
			g1 = self.generate_grid(corner, n1, n2)
			g2 = self.generate_grid(corner, n2, n1)

			if self.verify(g1):
				d1 = self.id1[0] - g1["1"][0]
				d2 = self.id1[1] - g1["1"][1]
				return ",".join([str(g1["2026"][0] + d1), str(g1["2026"][1] + d2)])

			if self.verify(g2):
				d1 = self.id1[0] - g2["1"][0]
				d2 = self.id1[1] - g2["1"][1]
				return ",".join([str(g2["2026"][0] + d1), str(g2["2026"][1] + d2)])


	def verify(self, grid):
		points = [self.id1, self.id2, self.id3]
		d1, d2 = -1, -1

		for i in range(len(points)):
			g = grid[str(i + 1)]
			p1 = points[i][0] - g[0]
			p2 = points[i][1] - g[1]

			if i == 0:
				d1 = p1
				d2 = p2
				continue

			if p1 != d1 or p2 != d2:
				return False

			return True


	def generate_grid(self, top_right_corner, to_down, to_right):
		grid = {
			top_right_corner: [0, 0],
			to_down: [1, 0],
			to_right: [0, 1]
		}

		def unseen_neighbours(node):
			res = []

			for neighbour in self.ntn[node]:
				if neighbour not in grid:
					res.append(neighbour)

			return res

		level = [to_down, to_right]

		while len(level) > 0:
			l = len(level)

			for i in range(l):
				cur = level[i]
				g = grid[cur]
				r, c = g[0], g[1]
				un = unseen_neighbours(cur)

				if i == 0 and len(un) == 2:
					a, b = un[0], un[1]

					if len(self.ntn[a]) > len(self.ntn[b]):
						a, b = b, a
					
					grid[a] = [r + 1, c]
					grid[b] = [r, c + 1]
					level.append(a)
					level.append(b)
					continue

				if len(un) == 1:
					grid[un[0]] = [r, c + 1]
					level.append(un[0])

			level = level[l:]

		return grid

	
	def p1(self):
		level = [c for c in self.corners]
		seen = {c:True for c in level}

		while len(level) > 0:
			l = len(level)

			if l == 1:
				break

			for i in range(l):
				cur = level[i]
				for neighbour in self.ntn[cur]:
					if neighbour not in seen:
						seen[neighbour] = True
						level.append(neighbour)

			level = level[l:]

		return level[0]


	def find_corners(self):
		corners = []

		for node in self.ntn:
			if len(self.ntn[node]) == 2:
				corners.append(node)

		return corners


	def create_node_to_neighbours(self):
		node_to_neighbours = {}

		def add(a, b):
			if a in node_to_neighbours:
				node_to_neighbours[a].append(b)
			else:
				node_to_neighbours[a] = [b]

		for line in self.lines:
			parts = line.split("-")
			node, others = parts[0], parts[1].split(",")

			for other in others:
				add(node, other)
				add(other, node)

		return node_to_neighbours

res = Solver("input.txt")
print(res.p1())
print(res.p2())

package main

import (
	"aoc/lib/utils"
	"fmt"
	"strconv"
	"strings"
)

func main() {
	input := utils.ConvFile("input.txt")
	ntn := getNTN(input)
	corners := getCorners(ntn)
	p1 := p1(ntn, corners)
	p2 := p2(ntn, corners)
	fmt.Println(p1)
	fmt.Println(p2)
}

func p2(ntn map[int][]int, corners []int) string {
	points := [][2]int{{47, 30}, {29, 59}, {56, 35}}
	var coords [2]int

	for _, corner := range corners {
		n1, n2 := ntn[corner][0], ntn[corner][1]
		g1 := getGrid(corner, n1, n2, ntn)
		g2 := getGrid(corner, n2, n1, ntn)

		for _, g := range []map[int][2]int{g1, g2} {
			if verify(g, points) {
				d1, d2 := diff(g[1], points[0])
				coords = [2]int{g[2026][0] + d1, g[2026][1] + d2}
				break
			}
		}
	}

	return strconv.Itoa(coords[0]) + "," + strconv.Itoa(coords[1])
}

func diff(a, b [2]int) (int, int) {
	return b[0] - a[0], b[1] - a[1]
}

func verify(grid map[int][2]int, points [][2]int) bool {
	d1, d2 := diff(grid[1], points[0])

	for i := 1; i < len(points); i++ {
		cur1, cur2 := diff(grid[i+1], points[i])

		if cur1 != d1 || cur2 != d2 {
			return false
		}
	}

	return true
}

func getGrid(corner, bottom, right int, ntn map[int][]int) map[int][2]int {
	grid := map[int][2]int{
		corner: [2]int{0, 0},
		bottom: [2]int{1, 0},
		right:  [2]int{0, 1},
	}

	unseenNeighbours := func(node int) []int {
		res := []int{}

		for _, neighbour := range ntn[node] {
			if _, ok := grid[neighbour]; !ok {
				res = append(res, neighbour)
			}
		}

		return res
	}

	level := []int{bottom, right}

	for len(level) > 0 {
		l := len(level)

		for i := 0; i < l; i++ {
			cur := level[i]
			un := unseenNeighbours(cur)
			g := grid[cur]
			r, c := g[0], g[1]

			if i == 0 && len(un) == 2 {
				a, b := un[0], un[1]

				if len(ntn[a]) > len(ntn[b]) {
					a, b = b, a
				}

				grid[a] = [2]int{r + 1, c}
				grid[b] = [2]int{r, c + 1}
				level = append(level, a)
				level = append(level, b)
				continue
			}

			if len(un) == 1 {
				neighbour := un[0]
				grid[neighbour] = [2]int{r, c + 1}
				level = append(level, neighbour)
			}
		}

		level = level[l:]
	}

	return grid
}

func p1(ntn map[int][]int, corners []int) int {
	level := []int{}
	seen := make(map[int]bool)

	for _, corner := range corners {
		level = append(level, corner)
		seen[corner] = true
	}

	for len(level) > 0 {
		l := len(level)

		if l == 1 {
			break
		}

		for i := 0; i < l; i++ {
			node := level[i]

			for _, neighbour := range ntn[node] {
				if !seen[neighbour] {
					seen[neighbour] = true
					level = append(level, neighbour)
				}
			}
		}

		level = level[l:]
	}

	return level[0]
}

func getCorners(ntn map[int][]int) []int {
	corners := []int{}

	for node, neighbours := range ntn {
		if len(neighbours) == 2 {
			corners = append(corners, node)
		}
	}

	return corners
}

func getNTN(input []string) map[int][]int {
	ntn := make(map[int][]int)

	for _, line := range input {
		parts := strings.Split(line, "-")
		node, _ := strconv.Atoi(parts[0])
		neighbours := strings.Split(parts[1], ",")

		for _, neighbour := range neighbours {
			val, _ := strconv.Atoi(neighbour)
			ntn[node] = append(ntn[node], val)
			ntn[val] = append(ntn[val], node)
		}
	}

	return ntn
}

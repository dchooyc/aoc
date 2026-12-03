package main

import (
	"aoc/lib/utils"
	"fmt"
)

func main() {
	input := utils.ConvFile("input.txt")
	forest := getForest(input)
	p1 := p1(forest, input)
	p2 := p1 + allRotated(forest, input)
	fmt.Println(p1)
	fmt.Println(p2)
}

func allRotated(forest [][]int, input []string) int {
	res := 0

	for r, trees := range forest {
		for _, c := range trees {
			for _, corner := range getCorners(r, c, forest) {
				if hasRotated([2]int{r, c}, corner, input) {
					res++
				}
			}
		}
	}

	return res
}

func hasRotated(x, y [2]int, input []string) bool {
	xr, xc := x[0], x[1]
	yr, yc := y[0], y[1]
	cDiff := xc - yc
	rDiff := yr - xr
	ar, ac := xr+cDiff, xc+rDiff
	br, bc := yr+cDiff, yc+rDiff
	a := isValid(ar, ac, input)
	b := isValid(br, bc, input)
	return a && b
}

func isValid(i, j int, input []string) bool {
	m, n := len(input), len(input[0])
	a := i >= 0 && i < m
	b := j >= 0 && j < n
	return a && b && input[i][j] == '#'
}

func getCorners(r, c int, forest [][]int) [][2]int {
	corners := [][2]int{}

	for i := r + 1; i < len(forest); i++ {
		trees := forest[i]
		for _, j := range trees {
			if j < c {
				corners = append(corners, [2]int{i, j})
			} else {
				break
			}
		}
	}

	return corners
}

func getForest(input []string) [][]int {
	n := len(input)
	forest := make([][]int, n)

	for i := 0; i < n; i++ {
		line := input[i]
		trees := []int{}

		for j := 0; j < len(line); j++ {
			if line[j] == '#' {
				trees = append(trees, j)
			}
		}

		forest[i] = trees
	}

	return forest
}

func p1(forest [][]int, input []string) int {
	res := 0

	for r, trees := range forest {
		for i := 0; i < len(trees); i++ {
			x := trees[i]
			for j := i + 1; j < len(trees); j++ {
				y := trees[j]
				if hasSquare(x, y, r, input) {
					res++
				}
			}
		}
	}

	return res
}

func hasSquare(x, y, r int, input []string) bool {
	diff := y - x
	tRow := r + diff

	if tRow >= len(input) {
		return false
	}

	a := input[tRow][x] == '#'
	b := input[tRow][y] == '#'

	return a && b
}

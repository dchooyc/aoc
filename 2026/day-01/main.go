package main

import (
	"aoc/lib/utils"
	"fmt"
	"sort"
	"strconv"
)

func main() {
	input := utils.ConvFile("input.txt")
	tally := getTally(input)
	valAndCnt := vc(tally)
	n := len(valAndCnt)
	p1 := mulid(valAndCnt[n-3:])
	p2 := mulid(valAndCnt[:3])

	fmt.Println(p1)
	fmt.Println(p2)
}

func mulid(vc [][2]int) int {
	res := 1

	for _, v := range vc {
		res *= v[0]
	}

	return res
}

func getTally(input []string) map[int]int {
	tally := make(map[int]int)

	for _, line := range input {
		val, _ := strconv.Atoi(line)
		tally[val]++
	}

	return tally
}

func vc(tally map[int]int) [][2]int {
	vc := make([][2]int, len(tally))
	i := 0

	for val, cnt := range tally {
		vc[i] = [2]int{val, cnt}
		i++
	}

	sort.Slice(vc, func(i, j int) bool {
		return vc[i][1] < vc[j][1]
	})

	return vc
}

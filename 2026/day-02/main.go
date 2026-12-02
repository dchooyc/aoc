package main

import (
	"aoc/lib/utils"
	"fmt"
)

func main() {
	input := utils.ConvFile("input.txt")
	program := input[0]
	wp := map[byte]int{'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
	p1 := p1(program, wp)
	p2 := p2(program, wp)

	fmt.Println(p1)
	fmt.Println(p2)
}

func p2(program string, wp map[byte]int) int {
	tally := make(map[byte]int)
	order := []byte("rvbgyo")

	for i := 0; i < len(program); i++ {
		tally[program[i]]++
	}

	res := 0
	var prev byte = 'r'

	for _, cur := range order {
		if tally[cur] > 0 {
			res += distance(prev, cur, wp)
			res += (tally[cur] - 1) * 6
			prev = cur
		}
	}

	return res
}

func p1(program string, wp map[byte]int) int {
	res := 0
	var prev byte = 'r'

	for i := 0; i < len(program); i++ {
		cur := program[i]
		res += distance(prev, cur, wp)
		prev = cur
	}

	return res
}

func distance(prev, cur byte, wp map[byte]int) int {
	a, b := wp[prev], wp[cur]
	res := b - a

	if b <= a {
		res += 6
	}

	return res
}

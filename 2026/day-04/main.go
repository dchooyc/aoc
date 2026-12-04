package main

import (
	"aoc/lib/utils"
	"fmt"
	"strings"
)

func main() {
	input := utils.ConvFile("input.txt")
	p1 := p1(input)
	p2 := instruct(strings.Join(input, ""))
	fmt.Println(p1)
	fmt.Println(p2)
}

func p1(input []string) int {
	res := 0

	for _, line := range input {
		res += instruct(line)
	}

	return res
}

func instruct(line string) int {
	for i := 1; i < len(line); i++ {
		if length_works(i, line) {
			return i
		}
	}
	return len(line)
}

func length_works(l int, line string) bool {
	sample := []byte(line[:l])

	for i := l; i < len(line); i++ {
		cur := line[i]

		if cur != '?' {
			s := i % l

			if sample[s] == '?' {
				sample[s] = cur
			} else {
				if sample[s] != cur {
					return false
				}
			}
		}
	}

	return true
}

package main

import (
	"aoc/lib/utils"
	"fmt"
	"strconv"
	"strings"
)

func main() {
	input := utils.ConvFile("input.txt")
	functions := makeFunctions(input[0])
	p1 := p1(functions)
	p2 := p2(functions)
	fmt.Println(p1)
	fmt.Println(p2)
}

func p2(functions []func(int) int) int64 {
	var res int64
	seen := make(map[int]bool)
	seen[0] = true
	level := []int{0}

	for len(level) > 0 {
		l := len(level)

		for i := 0; i < l; i++ {
			for _, f := range functions {
				cur := f(level[i])

				if cur < 10000 && !seen[cur] {
					seen[cur] = true
					res += int64(cur)
					level = append(level, cur)
				}
			}
		}

		level = level[l:]
	}

	return res
}

func p1(functions []func(int) int) int {
	res := 0
	seen := make(map[int]bool)
	dfs(0, 3, &res, seen, functions)
	return res
}

func dfs(x, l int, res *int, seen map[int]bool, functions []func(int) int) {
	if !seen[x] {
		seen[x] = true
		*res += x
	}

	if l > 0 {
		for _, f := range functions {
			dfs(f(x), l-1, res, seen, functions)
		}
	}
}

func makeFunctions(line string) []func(int) int {
	raw := strings.Split(line, " ")
	res := []func(int) int{}

	for _, r := range raw {
		val := r[1 : len(r)-1]

		if len(val) == 1 {
			num := int(val[0] - '0')
			res = append(res, func(x int) int {
				return (x * 10) + num
			})
		} else if len(val) == 2 {
			num := int(val[1] - '0')

			if val[0] == '*' {
				res = append(res, func(x int) int {
					return x * num
				})
			} else {
				res = append(res, func(x int) int {
					return x / num
				})
			}
		} else if val == "bksp" {
			res = append(res, func(x int) int {
				return x / 10
			})
		} else if val == "oct" {
			res = append(res, func(x int) int {
				s := fmt.Sprintf("%o", x)
				oct, _ := strconv.Atoi(s)
				return oct
			})
		} else {
			a := val[0]
			b := val[len(val)-1]
			res = append(res, func(x int) int {
				chars := []byte(strconv.Itoa(x))

				for i, char := range chars {
					if char == a {
						chars[i] = b
					}
				}

				num, _ := strconv.Atoi(string(chars))

				return num
			})
		}
	}

	return res
}

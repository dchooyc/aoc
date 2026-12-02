#!/bin/bash
# This double checks that the python and go solutions give the same answers
# Run it inside a puzzle folder, each solution prints part 1 then part 2

green="\e[1;32m"
red="\e[1;31m"
yellow="\e[1;33m"
bold="\e[1m"
reset="\e[0m"

if [ ! -f solver.py ] || [ ! -f main.go ]; then
	echo "No solver.py and main.go here, run this inside a puzzle folder."
	exit 1
fi

# Run both solutions
py=$(python3 solver.py) || exit 1
go=$(go run .) || exit 1

# Longest answer, so the two lines line up
width=$(head -qn 2 <(echo "$py") <(echo "$go") | wc -L)
width=$((width + 2))

status=0

for part in 1 2; do
	a=$(sed -n "${part}p" <<< "$py")
	b=$(sed -n "${part}p" <<< "$go")

	if [ -z "$a" ] || [ -z "$b" ]; then
		op="??"
		mark="${yellow}no answer${reset}"
		status=1
	elif [ "$a" = "$b" ]; then
		op="=="
		mark="${green}✓${reset}"
	else
		op="!="
		mark="${red}✗${reset}"
		status=1
	fi

	printf "py ${bold}%-${width}s${reset} $op go ${bold}%-${width}s${reset} $mark\n" "($a)" "($b)"
done

exit $status

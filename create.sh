#!/bin/bash
# This creates the folder for the next unlocked puzzle with the template

set -e
cd "$(dirname "$0")"

# Current time and year
now=$(date +%s)
year=$(date -d "@$now" +%Y)

# Make year folder
mkdir -p "$year"

# Puzzles unlock one per day at midnight EST (UTC-5), from December 1st
start=$(date -d "$year-12-01 00:00 EST" +%s)

if [ "$now" -lt "$start" ]; then
	echo "The puzzles for this year are not ready yet!"
	exit
fi

# Latest unlocked day
latest=$(( (now - start) / 86400 + 1 ))

# Next day without a folder
for (( day = 1; ; day++ )); do
	puzzle=$(printf "%s/day-%02d" "$year" "$day")
	[ -d "$puzzle" ] || break
done

if [ "$day" -gt "$latest" ]; then
	echo "No new puzzles."
	exit
fi

# Check the puzzle page exists
url="https://adventofcode.com/$year/day/$day"
status=$(curl -sS -o /dev/null -w "%{http_code}" "$url")

if [ "$status" = 404 ]; then
	echo "No more puzzles for this year."
	exit
fi

if [ "$status" != 200 ]; then
	echo "Could not check $url (HTTP $status)"
	exit 1
fi

# Make folder and copy template files
mkdir "$puzzle"
cp template/* "$puzzle"

# Add puzzle heading and link
printf "# %d Day %d\n\n[Puzzle](%s)\n" "$year" "$day" "$url" >> "$puzzle/puzzle.md"

echo "The new puzzle folder $puzzle has been created!"

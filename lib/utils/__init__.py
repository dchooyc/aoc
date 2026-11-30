def get_lines(target):
	lines = []

	with open(target) as file:
		lines = file.readlines()

	stripped_lines = [line.strip() for line in lines]

	return stripped_lines

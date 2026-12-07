def part1() -> int:
	total = 0
	with open("sample.txt") as f:
		rows = f.read().strip().split('\n')
	for row in rows:
		total += find_shortest_seq(row)
	return total

def part2() -> int:
	row = ""
	with open("input.txt") as f:
		row = f.read().replace('\n', "")
	print(row)
	return find_shortest_seq(row)

def find_shortest_seq(row: str) -> int:
	for length in range(1, len(row) + 1):
		# Characters at the same position in the pattern must have the same color.
		# A "?" can be any color.
		fits = True
		for start in range(length):
			colors = set()
			for i in range(start, len(row), length):
				if row[i] != "?":
					colors.add(row[i])
			if len(colors) > 1:
				fits = False
				break
		if fits:
			return length
	raise ValueError(f"no sequence found for row: {row}")


if __name__ == "__main__":
	print(part1())
	print(part2())

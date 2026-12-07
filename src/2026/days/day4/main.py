OPTIONS = ["r", "o", "y", "b", "g", "v"]

def part1() -> int:
	total = 0
	with open("sample.txt") as f:
		rows = f.read().strip().split('\n')
	for row in rows:
		total += find_shortest_seq(row)
	return total

def find_shortest_seq(row: str) -> int:
	rows = generate_permutations(row)

	for i in range(1, len(row) + 1):
		seqs = generate_permutations(row[:i])

		for seq in seqs:
			candidate = seq * ((len(row) // len(seq) + 2))
			if any(row in candidate for row in rows):
				return len(seq)
	raise ValueError(f"no sequence found for row: {row}")

def generate_permutations(s: str) -> list[str]:
	permutations = [s]
	i = 0
	while s.find("?", i) != -1:
		idx = s.find("?", i)
		permutations = [p[:idx] + option + p[idx + 1:] for p in permutations for option in OPTIONS]
		i = idx + 1
	return permutations

if __name__ == "__main__":
	print(part1())

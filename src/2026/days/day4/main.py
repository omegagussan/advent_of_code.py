OPTIONS = ["r", "o", "y", "b", "g", "v", "?"]

def part1() -> int:
	total = 0
	with open("input.txt") as f:
		rows = f.read().strip().split('\n')
	for row in rows:
		c = find_shortest_seq(row)
		print(c)
		total += c
	return total

def find_shortest_seq(row: str) -> int:
	print(f"row: {row}")
	i = 0
	rows = [row]
	while row.find("?", i) != -1:
		idx = row.find("?", i)
		rows = [s[:idx] + option + s[idx + 1:] for s in rows for option in OPTIONS]
		i = idx + 1
	print(f"rows: {rows}")



	for i in range(1, len(row)):
		seq = row[:i]
		seqs = [seq]

		i = 0
		while seq.find("?", i) != -1:
			idx = seq.find("?", i)
			seqs = [s[:idx] + option + s[idx + 1:] for s in seqs for option in OPTIONS]
			i = idx + 1
		print(f"seqs: {seqs}")

		for seq in seqs:
			candidate = seq * ((len(row) // len(seq) + 2))
			print(f"candidate: {candidate}")
			print(f"seq + row[len(seq):]: {seq + row[len(seq):]}")
			if any(row in candidate for row in rows):
				print(f"found: {seq}")
				return len(seq)
	raise ValueError(f"no sequence found for row: {row}")

if __name__ == "__main__":
	print(part1())

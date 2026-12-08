import re

def parseData() -> tuple[str, int, int]:
	with open("input.txt") as f:
		row = f.read().strip().split("\n")
	seed = re.search(r"Seed: (\w+)", row[0]).group(1)
	start = int(re.search(r"Password start: (\d+)", row[1]).group(1))
	length = int(re.search(r"Password length: (\d+)", row[2]).group(1))
	return seed, start, length

def part1():
	seed, start, length = parseData()
	source = seed
	cnt = 0
	while len(source) < start + length:
		tmp = source[cnt: 2*cnt+1]
		print(f"cnt: {cnt}, tmp: {tmp}, source: {source}")
		source += tmp[::-1]
		cnt += 1
	return source[start-1:start+length-1]


if __name__ == "__main__":
	print(part1())


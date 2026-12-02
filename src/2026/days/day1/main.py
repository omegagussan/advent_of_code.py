from collections import Counter
from functools import reduce


def part(largest=True):
	with open("input.txt") as f:
		rows = f.read().strip().split('\n')
	cnt = Counter(rows)
	srtd = sorted(cnt.items(), key=lambda x: x[1], reverse=largest)
	return reduce((lambda x, y: x * y), [int(x[0]) for x in srtd[:3]])

if __name__ == "__main__":
	print(part())
	print(part(False))

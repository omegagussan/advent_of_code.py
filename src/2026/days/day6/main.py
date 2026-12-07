from collections import defaultdict


def part1():
	with open("input.txt") as f:
		rows = f.read().strip().split("\n")
	conns = defaultdict(list)
	for row in rows:
		parts = row.split("-")
		for i in parts[1].split(","):
			conns[parts[0]].append(i)
			conns[i].append(parts[0])
	corners = [k for k in conns.keys() if len(conns[k]) == 2]
	assert len(corners) == 4
	next = [set(conns[k]) for k in corners]
	#from each corner it should be the same number of steps to the central point.
	while not has_common_next(conns, next)[0]:
		for i in range(len(next)):
			curr = next[i]
			next[i] = {n for c in curr for n in conns[c]}
	return has_common_next(conns, next)[1]

def has_common_next(conns: dict[str, list[str]], heads: list[set[str]]) -> (bool, str):
	#check if any of the heads have a common next node
	nexts = [{n for node in head for n in conns[node]} for head in heads]
	common = set.intersection(*nexts)
	return len(common) > 0, min(common, default="")


if __name__ == "__main__":
	print(part1())

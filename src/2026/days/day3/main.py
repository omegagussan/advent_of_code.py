from collections import Counter
from functools import reduce


def part1():
	with open("input.txt") as f:
		rows = f.read().strip().split('\n')
	grid = [list(row) for row in rows]
	count = count_squares(grid)
	return count

# for each starting point from left top right, we look n steps down for
# a perfect square (sides same length)
def count_squares(grid: list[list[str]]) -> int:
    count = 0
    for j in range(len(grid[0])):
        for i in range(len(grid)):
            for size in range(1, min(len(grid) - i, len(grid[0]) - j)):
                if grid[i][j] == grid[i + size][j] == grid[i][j + size] == grid[i + size][j + size] == "#":
                    count += 1


    return count


if __name__ == "__main__":
	print(part1())
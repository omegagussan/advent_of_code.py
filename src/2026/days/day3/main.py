from collections import Counter
from functools import reduce


def part1():
	with open("input.txt") as f:
		rows = f.read().strip().split('\n')
	grid = [list(row) for row in rows]
	count = count_squares(grid)
	return count

def part2():
    with open("input.txt") as f:
        rows = f.read().strip().split('\n')
    grid = [list(row) for row in rows]
    count = count_squares_rotate(grid)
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

def count_squares_rotate(grid: list[list[str]]) -> int:
    count = 0
    for j in range(len(grid[0])):
        for i in range(len(grid)):
            for size in range(1, min(len(grid) - i, len(grid[0]) - j)):
                # drop = how far the top corner sits from the left edge of the bounding box
                for drop in range(size):
                    if grid[i][j + drop] == grid[i + drop][j + size] == grid[i + size][j + size - drop] == grid[i + size - drop][j] == "#":
                        count += 1


    return count

if __name__ == "__main__":
	print(part1())
	print(part2()) #14630 high
	grid = "\n".join(["#######"] * 7)
	ans = count_squares_rotate([list(row) for row in grid.strip().split('\n')])
	print(ans)
	assert ans == 196
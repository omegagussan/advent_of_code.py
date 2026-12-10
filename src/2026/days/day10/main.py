# each region consists of paths (.), crystals (#), robots (@), and shelters (S)
from collections import deque


def part1():
	product = 1
	with open("input.txt") as f:
		labs = f.read().strip().split('\n\n')

	for lab in labs:
		grid = parse(lab)
		region_moves = shortest_moves(grid)
		print(region_moves)
		product *= region_moves

	return product


def parse(string: str) -> list[list[str]]:
	return [list(line) for line in string.splitlines()]


def shortest_moves(grid: list[list[str]]) -> int:
	robots = {(y, x) for y, row in enumerate(grid) for x, value in enumerate(row) if value == '@'}
	shelters = {(y, x) for y, row in enumerate(grid) for x, value in enumerate(row) if value == 'S'}
	open_cells = {
		(y, x)
		for y, row in enumerate(grid)
		for x, value in enumerate(row)
		if value in '.S@'
	}

	neighbors_cache = {}
	def neighbors(position):
		if position not in neighbors_cache:
			y, x = position
			neighbors_cache[position] = tuple(
				new_position
				for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))
				if (new_position := (y + dy, x + dx)) in open_cells
			)
		return neighbors_cache[position]

	# Regions are made of separate robot areas. Solve each area separately.
	remaining = open_cells.copy()
	components = []
	while remaining:
		start = next(iter(remaining))
		component = {start}
		queue = deque([start])
		remaining.remove(start)

		while queue:
			for neighbor in neighbors(queue.popleft()):
				if neighbor in remaining:
					remaining.remove(neighbor)
					component.add(neighbor)
					queue.append(neighbor)

		component_robots = tuple(sorted(robots & component))
		component_shelters = shelters & component
		if component_robots:
			components.append((component_robots, component_shelters, component))

	total = 0
	for component_robots, component_shelters, component in components:
		start = tuple(sorted(component_robots))
		queue = deque([(start, 0)])
		seen = {start}
		component_moves = -1

		while queue:
			positions, moves = queue.popleft()
			if len(positions) == len(component_shelters) and set(positions) <= component_shelters:
				component_moves = moves
				break

			for robot_index, position in enumerate(positions):
				for new_position in neighbors(position):
					if new_position not in component or new_position in positions:
						continue

					next_positions = list(positions)
					next_positions[robot_index] = new_position
					next_positions = tuple(sorted(next_positions))

					if next_positions not in seen:
						seen.add(next_positions)
						queue.append((next_positions, moves + 1))

		if component_moves == -1:
			return -1
		total += component_moves

	return total


if __name__ == "__main__":
	print(part1())

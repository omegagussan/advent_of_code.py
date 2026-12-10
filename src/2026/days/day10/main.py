# each region consists of paths (.), crystals (#), robots (@), and shelters (S)
from collections import deque
import heapq


DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def parse(string: str) -> list[list[str]]:
	return [list(line) for line in string.splitlines()]


def find_positions(grid: list[list[str]], value: str) -> set[tuple[int, int]]:
	return {
		(y, x)
		for y, row in enumerate(grid)
		for x, cell in enumerate(row)
		if cell == value
	}


def find_open_cells(grid: list[list[str]]) -> set[tuple[int, int]]:
	return {
		(y, x)
		for y, row in enumerate(grid)
		for x, cell in enumerate(row)
		if cell in '.S@'
	}


def is_shelter_state(positions: tuple[tuple[int, int], ...], shelters: set[tuple[int, int]]) -> bool:
	return len(positions) == len(shelters) and set(positions) <= shelters


def bfs(start: tuple[tuple[int, int], ...], neighbors, is_goal) -> int:
	queue = deque([(start, 0)])
	seen = {start}

	while queue:
		positions, moves = queue.popleft()
		if is_goal(positions):
			return moves

		for next_positions in neighbors(positions):
			if next_positions not in seen:
				seen.add(next_positions)
				queue.append((next_positions, moves + 1))

	return -1


def astar(start: tuple[tuple[int, int], ...], neighbors, is_goal, heuristic) -> int:
	frontier = [(heuristic(start), 0, start)]
	seen = {start: 0}

	while frontier:
		_, moves, positions = heapq.heappop(frontier)
		if moves != seen[positions]:
			continue

		if is_goal(positions):
			return moves

		for next_positions in neighbors(positions):
			next_moves = moves + 1
			if next_moves < seen.get(next_positions, 1 << 30):
				seen[next_positions] = next_moves
				heapq.heappush(
					frontier,
					(next_moves + heuristic(next_positions), next_moves, next_positions),
				)

	return -1


def connected_components(open_cells: set[tuple[int, int]], neighbors) -> list[set[tuple[int, int]]]:
	remaining = open_cells.copy()
	components = []

	while remaining:
		start = next(iter(remaining))
		component = {start}
		remaining.remove(start)
		queue = deque([start])

		while queue:
			position = queue.popleft()
			for neighbor in neighbors(position):
				if neighbor in remaining:
					remaining.remove(neighbor)
					component.add(neighbor)
					queue.append(neighbor)

		components.append(component)

	return components


def shortest_moves(grid: list[list[str]]) -> int:
	robots = find_positions(grid, '@')
	shelters = find_positions(grid, 'S')
	open_cells = find_open_cells(grid)
	neighbors_cache = {}

	def neighbors(position: tuple[int, int]) -> tuple[tuple[int, int], ...]:
		if position not in neighbors_cache:
			y, x = position
			neighbors_cache[position] = tuple(
				neighbor
				for dy, dx in DIRECTIONS
				if (neighbor := (y + dy, x + dx)) in open_cells
			)
		return neighbors_cache[position]

	total = 0
	for component in connected_components(open_cells, neighbors):
		component_robots = tuple(sorted(robots & component))
		if not component_robots:
			continue

		component_shelters = shelters & component

		def move_one_robot(positions: tuple[tuple[int, int], ...]):
			for robot_index, position in enumerate(positions):
				for new_position in neighbors(position):
					if new_position not in component or new_position in positions:
						continue

					next_positions = list(positions)
					next_positions[robot_index] = new_position
					yield tuple(sorted(next_positions))

		component_moves = bfs(
			component_robots,
			move_one_robot,
			lambda positions: is_shelter_state(positions, component_shelters),
		)
		if component_moves == -1:
			return -1
		total += component_moves

	return total


def distances_to_shelters(grid: list[list[str]], shelters: set[tuple[int, int]]) -> dict[tuple[int, int], int]:
	distances = {position: 0 for position in shelters}
	queue = deque(shelters)

	while queue:
		position = queue.popleft()
		y, x = position
		for dy, dx in DIRECTIONS:
			neighbor = (y + dy, x + dx)
			if 0 <= neighbor[0] < len(grid) and 0 <= neighbor[1] < len(grid[0]):
				if grid[neighbor[0]][neighbor[1]] != '#' and neighbor not in distances:
					distances[neighbor] = distances[position] + 1
					queue.append(neighbor)

	return distances


def shortest_broadcast_moves(grid: list[list[str]]) -> int:
	robots = find_positions(grid, '@')
	shelters = find_positions(grid, 'S')
	distances = distances_to_shelters(grid, shelters)
	transition_cache = {}

	def broadcast(positions: tuple[tuple[int, int], ...]):
		for dy, dx in DIRECTIONS:
			key = (positions, dy, dx)
			if key not in transition_cache:
				occupied = set(positions)
				next_positions = []

				for y, x in positions:
					new_position = (y + dy, x + dx)
					if 0 <= new_position[0] < len(grid) and 0 <= new_position[1] < len(grid[0]):
						if grid[new_position[0]][new_position[1]] != '#' and new_position not in occupied:
							next_positions.append(new_position)
							continue
					next_positions.append((y, x))

				result = tuple(sorted(next_positions))
				if len(set(result)) != len(result):
					result = None
				transition_cache[key] = result

			if transition_cache[key] is not None:
				yield transition_cache[key]

	fallback_distance = len(grid) * len(grid[0])
	def heuristic(positions: tuple[tuple[int, int], ...]) -> int:
		return max((distances.get(position, fallback_distance) for position in positions), default=0)

	start = tuple(sorted(robots))
	return astar(
		start,
		broadcast,
		lambda positions: is_shelter_state(positions, shelters),
		heuristic,
	)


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


def part2():
	product = 1
	with open("input.txt") as f:
		labs = f.read().strip().split('\n\n')

	for lab in labs:
		grid = parse(lab)
		region_moves = shortest_broadcast_moves(grid)
		print(region_moves)
		product *= region_moves

	return product


if __name__ == "__main__":
	print("Part 1:", part1())
	print("Part 2:", part2())

def part1():
	with open("input.txt") as f:
		rows = f.read().strip().split("\n")
	# typed dict with variable as key, value is tuple of (value, position, dependencies)
	variables = dict()
	for row in rows:
		extract(variables, row)

	print(variables)
	while variables["SHOVEL"][0] is None:
		for variable, (value, position, dependencies) in variables.items():
			#print(f"Checking variable '{variable}' with value '{value}' and dependencies {dependencies}")
			if value is None and all(
				dep in variables and variables[dep][0] is not None for dep in dependencies
			):
				if position == "between":
					pos1 = variables[dependencies[0]][0]
					pos2 = variables[dependencies[1]][0]
					# Assuming positions are in the format "X,Y"
					x1, y1 = map(int, pos1.split(","))
					x2, y2 = map(int, pos2.split(","))
					# Calculate the midpoint
					mid_x = (x1 + x2) // 2
					mid_y = (y1 + y2) // 2
					resolved_position = f"{mid_x},{mid_y}"
					variables[variable] = (resolved_position, position, dependencies)
				else:
					# calculate the position based on the dependencies
					dep_position = variables[dependencies[0]][0]
					# Assuming positions are in the format "X,Y"
					x_coords = int(dep_position.split(",")[0])
					y_coords = int(dep_position.split(",")[1])
					x_diff = position.split(",")[0]
					y_diff = position.split(",")[1]
					resolved_position = f"{x_coords+int(x_diff)},{y_coords+int(y_diff)}"
					variables[variable] = (resolved_position, position, dependencies)
		#nuber of variables with values
		print(sum(1 for item in variables.items() if item[1][0] is not None))
	return variables["SHOVEL"][0]


def extract(variables, row):
	if "is at" in row and not "from" in row:
		variable = row.split("is at")[0].strip()
		position = row.split("is at")[1].strip()
		variables[variable] = (position, None, [])
	elif "is between" in row:
		variable = row.split("is between")[0].strip()
		positions = row.split("is between")[1].strip().split("and")
		variables[variable] = (None, "between", [pos.strip() for pos in positions])
	elif "from" in row:
		print(row)
		variable = row.split("is")[0].strip()
		position = row.split("is")[1].strip().split("from")[0].strip()
		dependencies = row.split("from")[1].strip().split("and")
		variables[variable] = (None, position, [dep.strip() for dep in dependencies])
	else:
		raise ValueError(f"Unrecognized row format: {row}")


if __name__ == "__main__":
	print(part1())

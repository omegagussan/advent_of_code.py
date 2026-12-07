from dataclasses import dataclass, field


@dataclass
class Variable:
	value: str | None
	position: str | None
	dependencies: list[str] = field(default_factory=list)


def part1():
	with open("input.txt") as f:
		rows = f.read().strip().split("\n")
	variables: dict[str, Variable] = dict()
	for row in rows:
		extract(variables, row)

	print(variables)
	while variables["SHOVEL"].value is None:
		for name, variable in variables.items():
			#print(f"Checking variable '{name}' with value '{variable.value}' and dependencies {variable.dependencies}")
			if variable.value is None and all(
				dep in variables and variables[dep].value is not None
				for dep in variable.dependencies
			):
				if variable.position == "between":
					pos1 = variables[variable.dependencies[0]].value
					pos2 = variables[variable.dependencies[1]].value
					# Assuming positions are in the format "X,Y"
					x1, y1 = map(int, pos1.split(","))
					x2, y2 = map(int, pos2.split(","))
					# Calculate the midpoint
					mid_x = (x1 + x2) // 2
					mid_y = (y1 + y2) // 2
					variable.value = f"{mid_x},{mid_y}"
				else:
					# calculate the position based on the dependencies
					dep_position = variables[variable.dependencies[0]].value
					# Assuming positions are in the format "X,Y"
					x_coords = int(dep_position.split(",")[0])
					y_coords = int(dep_position.split(",")[1])
					x_diff = variable.position.split(",")[0]
					y_diff = variable.position.split(",")[1]
					variable.value = f"{x_coords+int(x_diff)},{y_coords+int(y_diff)}"
		#number of variables with values
		print(sum(1 for variable in variables.values() if variable.value is not None))
	return variables["SHOVEL"].value


def extract(variables: dict[str, Variable], row: str):
	if "is at" in row and not "from" in row:
		name = row.split("is at")[0].strip()
		position = row.split("is at")[1].strip()
		variables[name] = Variable(value=position, position=None)
	elif "is between" in row:
		name = row.split("is between")[0].strip()
		positions = row.split("is between")[1].strip().split("and")
		variables[name] = Variable(
			value=None,
			position="between",
			dependencies=[pos.strip() for pos in positions],
		)
	elif "from" in row:
		print(row)
		name = row.split("is")[0].strip()
		position = row.split("is")[1].strip().split("from")[0].strip()
		dependencies = row.split("from")[1].strip().split("and")
		variables[name] = Variable(
			value=None,
			position=position,
			dependencies=[dep.strip() for dep in dependencies],
		)
	else:
		raise ValueError(f"Unrecognized row format: {row}")


if __name__ == "__main__":
	print(part1())

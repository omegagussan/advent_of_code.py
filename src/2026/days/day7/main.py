from dataclasses import dataclass
from fractions import Fraction

# One unknown is one coordinate of one name. Axis 0 is x. Axis 1 is y.
# Example: ("SHOVEL", 0) is the x coordinate of SHOVEL.
Unknown = tuple[str, int]


@dataclass
class Equation:
	"""Linear equation: sum(factor * unknown) == total."""

	factors: dict[Unknown, Fraction]
	total: Fraction

	def __post_init__(self):
		self.factors = {unknown: Fraction(factor) for unknown, factor in self.factors.items()}
		self.total = Fraction(self.total)

	def scaled(self, scale: Fraction) -> "Equation":
		return Equation(
			{unknown: factor * scale for unknown, factor in self.factors.items()},
			self.total * scale,
		)

	def minus(self, other: "Equation", scale: Fraction) -> "Equation":
		"""Return self - scale * other."""
		factors = dict(self.factors)
		for unknown, factor in other.factors.items():
			remaining = factors.get(unknown, 0) - scale * factor
			if remaining == 0:
				factors.pop(unknown, None)
			else:
				factors[unknown] = remaining
		return Equation(factors, self.total - scale * other.total)


def part(target: str = "SHOVEL", filename: str = "input.txt"):
	with open(filename) as f:
		rows = f.read().strip().split("\n")
	equations = [equation for row in rows for equation in extract(row)]
	return locate(solve(equations), target)


def extract(row: str) -> list[Equation]:
	"""Turn one instruction into two equations. One is for x and one is for y."""
	row = row.strip()
	if " is between " in row:
		# "A is between B and C" means B + C = 2A. So 2A - B - C = 0.
		name, rest = row.split(" is between ")
		first, second = rest.split(" and ")
		return [
			Equation({(name, axis): 2, (first, axis): -1, (second, axis): -1}, 0)
			for axis in (0, 1)
		]
	if " from " in row:
		# "A is dx,dy from B" means A - B = d.
		name, rest = row.split(" is ")
		offset, source = rest.split(" from ")
		return [
			Equation({(name, axis): 1, (source, axis): -1}, int(distance))
			for axis, distance in enumerate(offset.split(","))
		]
	if " is at " in row:
		# "A is at x,y" means A = x and A = y.
		name, position = row.split(" is at ")
		return [
			Equation({(name, axis): 1}, int(coordinate))
			for axis, coordinate in enumerate(position.split(","))
		]
	raise ValueError(f"Unrecognized row format: {row}")


def solve(equations: list[Equation]) -> dict[Unknown, Equation]:
	"""Gaussian elimination. Return one reduced equation for each unknown that we can isolate.

	In a reduced equation, the pivot unknown has factor 1.
	No other pivot unknown appears in the same equation.
	"""
	pivots: dict[Unknown, Equation] = {}
	for equation in equations:
		# Step 1: replace the unknowns that we already isolated.
		# Pivot equations hold no other pivot unknown. So one pass is enough.
		for unknown in list(equation.factors):
			if unknown in pivots:
				equation = equation.minus(pivots[unknown], equation.factors[unknown])

		if not equation.factors:
			if equation.total != 0:
				raise ValueError("The instructions contradict each other")
			continue

		# Step 2: isolate one of the remaining unknowns.
		pivot = next(iter(equation.factors))
		equation = equation.scaled(1 / equation.factors[pivot])

		# Step 3: remove the new pivot unknown from all older equations.
		for unknown, older in list(pivots.items()):
			if pivot in older.factors:
				pivots[unknown] = older.minus(equation, older.factors[pivot])
		pivots[pivot] = equation
	return pivots


def locate(pivots: dict[Unknown, Equation], name: str) -> str:
	coordinates = []
	for axis in (0, 1):
		equation = pivots.get((name, axis))
		# The value is known only if the equation holds nothing but this unknown.
		if equation is None or len(equation.factors) > 1:
			raise ValueError(f"The instructions do not fix {name} to one position")
		coordinates.append(str(equation.total))
	return ",".join(coordinates)


if __name__ == "__main__":
	print(part("X", "sample2.txt"))  # expected: -5,-5
	print(part("SHOVEL"))
	print(part("X"))


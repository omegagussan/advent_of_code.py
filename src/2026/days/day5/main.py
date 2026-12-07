import re

def part1():
	with open("input.txt") as f:
		row = f.read().strip()
	value = 0
	print(row)
	#split on either "[" or "]" and remove empty strings
	buttons = row.split("] [")
	buttons = [x.replace("[", "").replace("]", "") for x in buttons]

	#find all outcomes of at most 3 button presses
	outcomes = {0}
	for _ in range(3):
		outcomes |= {apply(button, o) for button in buttons for o in outcomes}
	return sum(outcomes)

def part2():
	with open("input.txt") as f:
		row = f.read().strip()
	value = 0
	print(row)
	#split on either "[" or "]" and remove empty strings
	buttons = row.split("] [")
	buttons = [x.replace("[", "").replace("]", "") for x in buttons]

	#find all outcomes of many button presses - we keep track of outcomes
	outcomes = {0}
	old_outcomes = set()
	while outcomes != old_outcomes:
		# Make a copy. Then old_outcomes does not change when outcomes changes.
		old_outcomes = outcomes.copy()
		outcomes |= {apply(button, o) for button in buttons for o in outcomes}
		# display only fits 4 digets so lets filter outcomes
		outcomes = {o for o in outcomes if o < 10000}
	return sum(outcomes)

def apply(operation: str, value: int) -> int:
	if operation[0] == "*":
		return value * int(operation[1:])
	elif operation[0] == "/":
		return value // int(operation[1:])
	elif "->" in operation:
		fr, to = operation.split("->")
		print(f"Replacing {fr} with {to} in {value}")
		return int(str(value).replace(fr, to))
	elif operation == "oct":
		print(f"Converting {value} to octal")
		return int(oct(value)[2:])
	elif operation == "bksp":
		if value < 10:
			return 0
		return value // 10
	else:
		print(f"Appending {operation} to {value}")
		return value * 10 + int(operation)

if __name__ == "__main__":
	print(part1())
	print(part2())


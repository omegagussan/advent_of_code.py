PATTERN = "roygbv"


def travel(start="r", program=None):
    if program is None:
        with open("input.txt") as f:
            program = f.read().strip()

    t = 0

    for i in range(len(program)):
        tmp = 1
        while PATTERN[(t + tmp) % len(PATTERN)] != program[i]:
            tmp += 1
        #print(f"found {program[i]} at {t + tmp} adding {tmp}")
        t += tmp

    return t


if __name__ == "__main__":
    assert travel(program="obbvb") == 16
    assert travel(program="roygbv") == 11
    assert travel(program="vbgyor") == 30
    assert travel(program="vvvvvv") == 35
    print(travel())
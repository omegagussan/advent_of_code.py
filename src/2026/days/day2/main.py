from collections import Counter
from functools import reduce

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

def rearrange(program=None):
    if program is None:
        with open("input.txt") as f:
            program = f.read().strip()

    cnt = Counter(program)
    position = PATTERN.index("r")
    total = 0

    while sum(cnt.values()) > 0:
        def next_distance(color):
            if cnt[color] == 0:
                return -1

            target = PATTERN.index(color)
            distance = (target - position) % len(PATTERN)
            return distance or len(PATTERN)

        color = max(PATTERN, key=next_distance)

        distance = next_distance(color)
        cnt[color] -= 1
        position = PATTERN.index(color)
        total += distance

    return total

if __name__ == "__main__":
    assert travel(program="obbvb") == 16
    assert travel(program="roygbv") == 11
    assert travel(program="vbgyor") == 30
    assert travel(program="vvvvvv") == 35
    print(travel())
    print(rearrange()) #6241
    assert rearrange(program="vrvbvg") == 33
    assert rearrange(program="groovyyoyo") == 55
    assert rearrange(program="roygbvroygbvroygbv") == 103

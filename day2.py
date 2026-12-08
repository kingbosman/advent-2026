def calculateDistance(start: str, finish: str, counter: int, pointer: bool) -> int:
    input_list = ["r", "o", "y", "g", "b", "v"]
    if start not in input_list or finish not in input_list:
        raise ValueError(
            f"inputs should be in input list of {input_list} got {start} and {finish}"
        )
    if start == finish:
        if not pointer:
            return 6
        return counter + 1
    for v in input_list:
        if not pointer:
            if v == start:
                pointer = True
            continue
        counter += 1
        if finish == v:
            return counter
    return calculateDistance("r", finish, counter, True)


def calculateFullDistance(puzzle_input):
    total_distance = 0
    start = "r"
    for v in list(puzzle_input):
        added_distance = calculateDistance(start, v, 0, False)
        total_distance += added_distance
        start = v
    return total_distance


def calculateLongestRoute(input: str) -> int:
    dict = {
        "r": 0,
        "o": 0,
        "y": 0,
        "g": 0,
        "b": 0,
        "v": 0,
    }
    for v in list(input):
        dict[v] += 1
    optimal_route = (
        "r" * dict["r"]
        + "v" * dict["v"]
        + "b" * dict["b"]
        + "g" * dict["g"]
        + "y" * dict["y"]
        + "o" * dict["o"]
    )
    return calculateFullDistance(optimal_route)


file = open("./resources/day2/input.txt", "r")
puzzle_input = file.read().strip()
file.close()

# part One
# result = calculateFullDistance(puzzle_input)

# part Two
result = calculateLongestRoute(puzzle_input)

print(result)

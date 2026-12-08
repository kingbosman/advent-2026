def buildVertice(path: str) -> list:
    vertice = []
    with open(path, "r") as file:
        for i, line in enumerate(file):
            vertice.insert(i, [])
            splitted = [x for x in list(line) if x in ["#", "."]]
            for pos, char in enumerate(splitted):
                vertice[i].insert(pos, char)
    return vertice


def countSquares(vertice: list) -> int:
    current_count = 0
    for index, row in enumerate(vertice):
        for r0, c0 in enumerate(row):
            # Find left tree
            if c0 != "#":
                continue

            for r1, c1 in enumerate(row):
                if r0 >= r1 or c1 != "#":
                    continue
                diff = r1 - r0 + index

                # out of bound check
                if diff > len(vertice) - 1:
                    continue

                if vertice[diff][r0] == "#" and vertice[diff][r1] == "#":
                    current_count += 1
    return current_count


path = "./resources/day3/input.txt"
result = countSquares(buildVertice(path))
print(result)

def buildVertice(path):
    vertice = []
    with open(path, "r") as file:
        for line in file.read().strip().split("\n"):
            vertice.append(list(line))
    return vertice


def countSquares(vertice: list, rotated_squares: bool) -> int:
    current_count = 0
    for index, row in enumerate(vertice):
        for r0, c0 in enumerate(row):
            # Find left tree
            if c0 != "#":
                continue

            # find rotated layout
            if rotated_squares:
                current_count += rotatedSquares(vertice, index, r0)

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


# find right side then mirror both found anchor points to see if there is square
def rotatedSquares(vertice: list, current_i: int, current_r: int) -> int:
    count = 0
    for index, row in enumerate(vertice):
        for r, c in enumerate(row):
            if c != "#" or r == current_r or r < current_r or index <= current_i:
                continue

            down = r - current_r
            if index + down > len(vertice) - 1:
                continue

            left = index - current_i

            if current_r - left < 0 or r - left < 0:
                continue

            tree_one = vertice[current_i + down][current_r - left] == "#"
            tree_two = vertice[index + down][r - left] == "#"
            if tree_one and tree_two:
                count += 1

    return count


path = "./resources/day3/input.txt"
include_rotated = True  # set to false for part one
result = countSquares(buildVertice(path), include_rotated)
print(result)

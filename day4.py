from math import inf

first_calls = 0
brute_calls = 0
replay_calls = 0


def replayCheck(input: str, expected: str) -> bool:
    global replay_calls
    replay_calls += 1

    input_len = len(input)

    if input_len == 0:
        return False

    for i, char in enumerate(expected):
        if char != "?" and char != input[i % input_len]:
            return False

    return True


def firstSequence(input: str) -> tuple[str, str]:
    global first_calls
    first_calls += 1

    sequence = ""
    for index, character in enumerate(input):
        # if index % 100 == 0:
        #     print(f"Progress: {index}/{len(input)}")
        if character == "?":
            next_character = input[index + 1] if index <= len(input) else "?"
            prev_character = input[index - 1] if index > 0 else "?"
            current_full_sequence = sequence + input[index:]

            character = unknownFiller(
                current_full_sequence, prev_character, next_character, index
            )

        sequence += character
        if replayCheck(sequence, input):
            return sequence, input

    raise ValueError("not a valid input")


def unknownFiller(
    full_sequence: str, prev_char: str, next_char: str, index: int
) -> str:
    sequence_parts = [full_sequence[:index], full_sequence[index + 1 :]]

    for i, v in enumerate(sequence_parts[1]):
        computed_i = len(sequence_parts[0]) + 1 + i
        if prev_char == v and prev_char != "?":
            if computed_i >= len(full_sequence) - 1:
                continue
            if replayCheck(
                sequence_parts[0] + full_sequence[computed_i + 1], full_sequence
            ):
                return full_sequence[computed_i + 1]
        if next_char == v and next_char != "?":
            if replayCheck(
                sequence_parts[0] + full_sequence[computed_i - 1], full_sequence
            ):
                return full_sequence[computed_i - 1]
    return "?"


def bruteForceFiller(full_sequence: str) -> int:
    global brute_calls
    brute_calls += 1

    current_result = inf
    possible = ["r", "o", "y", "g", "b", "v"]

    sequence_parts = full_sequence.split("?", 1)
    if len(sequence_parts) < 2:
        return len(firstSequence(full_sequence)[0])

    for v in possible:
        if v not in full_sequence:
            continue
        if replayCheck(sequence_parts[0] + v, full_sequence):
            new_result = len(sequence_parts[0]) + 1
            current_result = (
                new_result if new_result < current_result else current_result
            )

        new_sequence = sequence_parts[0] + v + sequence_parts[1]
        if "?" in new_sequence and new_sequence.count("?") < full_sequence.count("?"):
            new_result = bruteForceFiller(new_sequence)
            current_result = (
                new_result if new_result < current_result else current_result
            )

        if "?" not in new_sequence:
            new_result = len(firstSequence(new_sequence)[0])
            current_result = (
                new_result if new_result < current_result else current_result
            )
    if current_result == inf:
        return 1
    return int(current_result)


def calculate(puzzle_input: str) -> int:
    print("starting...")
    repeating_sequence, full_input = firstSequence(puzzle_input)
    print("starting bruteforce...")
    if "?" not in repeating_sequence:
        return len(repeating_sequence)
    return bruteForceFiller(repeating_sequence + full_input[len(repeating_sequence) :])


def process(item):
    path = "./resources/day4/sample.txt"
    count = 0

    # part one
    with open(path, "r") as file:
        for line in file:
            count += calculate(line.strip())
    print(f"Part one: {count}")

    # part two
    # with open(path, "r") as file:
    #     actual_input = file.read().strip().replace("\n", "")
    # print(f"Part two: {calculate(actual_input)}")


if __name__ == "__main__":
    # profiler = cProfile.Profile()
    # profiler.enable()
    #
    process(None)
    print(f"first calls: {first_calls}")
    print(f"brute calls: {brute_calls}")
    print(f"replay calls: {replay_calls}")

    # profiler.disable()
    #
    # stats = pstats.Stats(profiler)
    # stats.sort_stats("cumtime")
    # stats.print_stats(20)
